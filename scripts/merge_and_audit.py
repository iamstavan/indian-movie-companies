#!/usr/bin/env python3
"""Merge all Wave 1 & Wave 2 batch JSON files and emit draft audit report."""

import glob
import json
import os
import re
from collections import Counter, defaultdict
from difflib import SequenceMatcher

BASE_DIR = "/home/antigravity/indian_movie_companies"
BATCH_DIR = os.path.join(BASE_DIR, "batches")
RAW_DIR = os.path.join(BASE_DIR, "raw")
OUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUT_DIR, exist_ok=True)

TIER_ORDER = {
    "1_pure_play_mainboard": 1,
    "2_pure_play_sme": 2,
    "3_listed_parent_conglomerate": 3,
    "4_listed_suspended_delisted_insolvent": 4,
    "5_unlisted_indian": 5,
    "6_foreign_listed_indian_subsidiary": 6,
}

STRIP_WORDS = re.compile(
    r"\b(private|pvt|limited|ltd|llp|inc|corp|corporation|company|co|india|"
    r"indian|films|film|movies|movie|pictures|picture|productions|production|"
    r"studios|studio|entertainment|entertainments|media|international|intl|"
    r"ventures|group|holdings|holding|technologies|technology|tech|digital|"
    r"motion|creations|creation|cinemas|cinema|music|audio|records|vfx|"
    r"animation|the|and|of|f/k/a|formerly|p)\b",
    re.IGNORECASE,
)


def norm_exact(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (name or "").lower())


def norm_fuzzy(name: str) -> str:
    s = re.sub(r"\([^)]*\)", " ", name or "")
    s = re.sub(r"[^a-zA-Z0-9\s]+", " ", s.lower())
    s = STRIP_WORDS.sub(" ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def record_richness(c: dict) -> tuple:
    is_listed = 1 if TIER_ORDER.get(c.get("listing_tier", ""), 9) <= 4 else 0
    has_ids = sum(1 for k in ("nse_symbol", "bse_code", "isin") if str(c.get(k, "")).strip())
    has_mcap = 1 if c.get("market_cap_inr_cr") is not None else 0
    src_cnt = len(c.get("source_urls", []))
    notes_len = len(str(c.get("notes", ""))) + len(str(c.get("business_summary", ""))) + len(str(c.get("notable_credits_or_scale", "")))
    return (is_listed, has_ids, has_mcap, src_cnt, notes_len)


def merge_pair(a: dict, b: dict) -> tuple[dict, dict]:
    """Return (winner, loser) preferring listed tier and richer metadata, while backfilling empty fields."""
    # Always prefer Listed (1-4) over Unlisted (5-6)
    ta = TIER_ORDER.get(a["listing_tier"], 9)
    tb = TIER_ORDER.get(b["listing_tier"], 9)
    if (ta <= 4) != (tb <= 4):
        winner, loser = (a, b) if ta <= 4 else (b, a)
    elif ta != tb and ta <= 4 and tb <= 4:
        # Both listed: prefer Tier 1 over Tier 2 (e.g. migrated V R Films) and otherwise richer
        if {ta, tb} == {1, 2}:
            winner, loser = (a, b) if ta == 1 else (b, a)
        else:
            winner, loser = (a, b) if record_richness(a) >= record_richness(b) else (b, a)
    else:
        winner, loser = (a, b) if record_richness(a) >= record_richness(b) else (b, a)

    merged = dict(winner)
    for k in ("brand_or_dba", "nse_symbol", "bse_code", "isin", "hq_city", "website"):
        if not str(merged.get(k, "")).strip() and str(loser.get(k, "")).strip():
            merged[k] = loser[k]
    if merged.get("market_cap_inr_cr") is None and loser.get("market_cap_inr_cr") is not None:
        merged["market_cap_inr_cr"] = loser["market_cap_inr_cr"]
        merged["market_cap_as_of"] = loser.get("market_cap_as_of", "")
    if not merged.get("exchanges") and loser.get("exchanges"):
        merged["exchanges"] = loser["exchanges"]
    for lk in ("secondary_verticals", "film_industries", "key_subsidiaries_or_brands", "source_urls"):
        seen = []
        for item in (merged.get(lk) or []) + (loser.get(lk) or []):
            s = str(item).strip()
            if s and s not in seen:
                seen.append(s)
        merged[lk] = seen
    if loser.get("notes") and loser["notes"] not in (merged.get("notes") or ""):
        merged["notes"] = (merged.get("notes", "").strip() + f" | [Merged from {loser.get('_source_batch','')}]: {loser['notes']}").strip(" |")
    return merged, loser


def main():
    batch_files = sorted(
        p for p in glob.glob(os.path.join(BATCH_DIR, "*.json"))
        if os.path.basename(p).startswith(("listed_", "unlisted_"))
    )
    print(f"Found {len(batch_files)} discovery batch files:")
    for bf in batch_files:
        print("  -", os.path.basename(bf))

    all_records = []
    all_excluded = []
    batch_counts = {}

    for bf in batch_files:
        bname = os.path.basename(bf)
        with open(bf, "r", encoding="utf-8") as f:
            d = json.load(f)
        comps = d.get("companies", [])
        excl = d.get("excluded_candidates", [])
        batch_counts[bname] = {"companies": len(comps), "excluded": len(excl), "worker": d.get("worker")}
        for c in comps:
            rec = dict(c)
            rec["_source_batch"] = bname
            all_records.append(rec)
        for e in excl:
            ex = dict(e) if isinstance(e, dict) else {"company_name": str(e), "reason": ""}
            ex["_source_batch"] = bname
            all_excluded.append(ex)

    # Deduplicate sequentially by exact normalized company_name, non-empty nse_symbol, non-empty bse_code
    merged_list: list[dict] = []
    by_name: dict[str, int] = {}
    by_nse: dict[str, int] = {}
    by_bse: dict[str, int] = {}
    dedupe_log = []

    for rec in all_records:
        ne = norm_exact(rec["company_name"])
        nse = str(rec.get("nse_symbol", "")).strip().upper()
        bse = str(rec.get("bse_code", "")).strip()

        hit_idx = None
        hit_key = None
        if nse and nse in by_nse:
            hit_idx = by_nse[nse]
            hit_key = f"nse_symbol={nse}"
        elif bse and bse in by_bse:
            hit_idx = by_bse[bse]
            hit_key = f"bse_code={bse}"
        elif ne in by_name:
            hit_idx = by_name[ne]
            hit_key = f"exact_name={ne}"

        if hit_idx is not None:
            existing = merged_list[hit_idx]
            winner, loser = merge_pair(existing, rec)
            merged_list[hit_idx] = winner
            dedupe_log.append({
                "match_key": hit_key,
                "kept": f"{winner['company_name']} ({winner['listing_tier']}, {winner.get('_source_batch')})",
                "dropped": f"{loser['company_name']} ({loser['listing_tier']}, {loser.get('_source_batch')})",
            })
            # Register any newly backfilled keys
            w_ne = norm_exact(winner["company_name"])
            w_nse = str(winner.get("nse_symbol", "")).strip().upper()
            w_bse = str(winner.get("bse_code", "")).strip()
            by_name[w_ne] = hit_idx
            if w_nse:
                by_nse[w_nse] = hit_idx
            if w_bse:
                by_bse[w_bse] = hit_idx
        else:
            idx = len(merged_list)
            merged_list.append(rec)
            by_name[ne] = idx
            if nse:
                by_nse[nse] = idx
            if bse:
                by_bse[bse] = idx

    # Also detect potential fuzzy duplicates (including brand_or_dba collisions!)
    fuzzy_pairs = []
    fuzzy_keys = []
    for i, c in enumerate(merged_list):
        fk = norm_fuzzy(c["company_name"])
        fuzzy_keys.append(fk)

    # Map normalized fuzzy key -> list of indices
    fk_buckets = defaultdict(list)
    for i, fk in enumerate(fuzzy_keys):
        if len(fk) >= 4:
            fk_buckets[fk].append(i)

    seen_pairs = set()
    for fk, idxs in fk_buckets.items():
        if len(idxs) > 1:
            for a_pos in range(len(idxs)):
                for b_pos in range(a_pos + 1, len(idxs)):
                    i, j = idxs[a_pos], idxs[b_pos]
                    seen_pairs.add((i, j))
                    fuzzy_pairs.append({
                        "type": "exact_stripped",
                        "score": 1.0,
                        "key": fk,
                        "a": f"{merged_list[i]['company_name']} [{merged_list[i]['listing_tier']}|{merged_list[i].get('_source_batch')}|{merged_list[i].get('hq_city','')}]",
                        "b": f"{merged_list[j]['company_name']} [{merged_list[j]['listing_tier']}|{merged_list[j].get('_source_batch')}|{merged_list[j].get('hq_city','')}]",
                    })

    # SequenceMatcher >= 0.87 for strings of length >= 6 (bucketed by first 2 chars to keep fast)
    prefix_buckets = defaultdict(list)
    for i, fk in enumerate(fuzzy_keys):
        if len(fk) >= 6:
            prefix_buckets[fk[:2]].append(i)
    for idxs in prefix_buckets.values():
        for a_pos in range(len(idxs)):
            for b_pos in range(a_pos + 1, len(idxs)):
                i, j = idxs[a_pos], idxs[b_pos]
                if (i, j) in seen_pairs or (j, i) in seen_pairs:
                    continue
                fa, fb = fuzzy_keys[i], fuzzy_keys[j]
                if abs(len(fa) - len(fb)) > 4:
                    continue
                ratio = SequenceMatcher(None, fa, fb).ratio()
                if ratio >= 0.87:
                    seen_pairs.add((i, j))
                    fuzzy_pairs.append({
                        "type": "sequence_match",
                        "score": round(ratio, 3),
                        "key": f"{fa} ~ {fb}",
                        "a": f"{merged_list[i]['company_name']} [{merged_list[i]['listing_tier']}|{merged_list[i].get('_source_batch')}|{merged_list[i].get('hq_city','')}]",
                        "b": f"{merged_list[j]['company_name']} [{merged_list[j]['listing_tier']}|{merged_list[j].get('_source_batch')}|{merged_list[j].get('hq_city','')}]",
                    })

    # Check listed records missing key fields
    missing_listed_fields = []
    for c in merged_list:
        if TIER_ORDER.get(c["listing_tier"], 9) <= 3:
            miss = []
            if not str(c.get("bse_code", "")).strip():
                miss.append("bse_code")
            if not str(c.get("isin", "")).strip():
                miss.append("isin")
            if c.get("market_cap_inr_cr") is None:
                miss.append("market_cap_inr_cr")
            if not str(c.get("exchanges", "")).strip() or not c.get("exchanges"):
                miss.append("exchanges")
            if miss:
                missing_listed_fields.append({
                    "company_name": c["company_name"],
                    "tier": c["listing_tier"],
                    "nse_symbol": c.get("nse_symbol", ""),
                    "bse_code": c.get("bse_code", ""),
                    "missing": miss,
                })

    # Reconcile all 122 Screener companies
    with open(os.path.join(RAW_DIR, "screener_media_entertainment.json"), "r", encoding="utf-8") as f:
        sc = json.load(f)

    inc_blobs = []
    for c in merged_list:
        blob = " ".join([
            c["company_name"],
            c.get("brand_or_dba", ""),
            c.get("nse_symbol", ""),
            c.get("bse_code", ""),
            " ".join(c.get("key_subsidiaries_or_brands", [])),
            " ".join(c.get("source_urls", [])),
        ]).lower()
        inc_blobs.append((c["company_name"], c["listing_tier"], blob))

    excl_blobs = []
    for e in all_excluded:
        blob = " ".join([
            str(e.get("company_name", "")),
            str(e.get("ticker_or_code", "")),
            str(e.get("reason", "")),
        ]).lower()
        excl_blobs.append((e.get("company_name", ""), e.get("_source_batch", ""), blob))

    screener_recon = {"included": [], "excluded": [], "unaccounted": []}
    for co in sc["unique_companies"]:
        slug = co["slug"].lower()
        cname = co["name"].lower()
        cats = ", ".join(co["category_codes"])
        # Match slug carefully (word boundary if short)
        slug_re = re.compile(rf"(?<![a-z0-9]){re.escape(slug)}(?![a-z0-9])", re.IGNORECASE)
        inc_hit = next((x for x in inc_blobs if slug_re.search(x[2]) or (len(cname) >= 6 and cname in x[2])), None)
        excl_hit = next((x for x in excl_blobs if slug_re.search(x[2]) or (len(cname) >= 6 and cname in x[2])), None)
        entry = {"name": co["name"], "slug": co["slug"], "cats": cats, "mcap": co["market_cap_inr_cr"]}
        if inc_hit:
            entry["matched"] = f"{inc_hit[0]} ({inc_hit[1]})"
            screener_recon["included"].append(entry)
        elif excl_hit:
            entry["matched"] = f"{excl_hit[0]} ({excl_hit[1]})"
            screener_recon["excluded"].append(entry)
        else:
            screener_recon["unaccounted"].append(entry)

    # Reconcile all 90 NSE keyword candidates
    import csv
    nse_recon = {"included": 0, "excluded": 0, "unaccounted": []}
    with open(os.path.join(RAW_DIR, "nse_keyword_candidates.csv"), "r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            sym = r["symbol"].strip()
            sym_re = re.compile(rf"(?<![a-z0-9]){re.escape(sym.lower())}(?![a-z0-9])", re.IGNORECASE)
            cn = r["company_name"].strip().lower()
            inc_hit = any(sym_re.search(x[2]) or (len(cn) >= 10 and cn in x[2]) for x in inc_blobs)
            excl_hit = any(sym_re.search(x[2]) or (len(cn) >= 10 and cn in x[2]) for x in excl_blobs)
            if inc_hit:
                nse_recon["included"] += 1
            elif excl_hit:
                nse_recon["excluded"] += 1
            else:
                nse_recon["unaccounted"].append(f"{sym} | {r['board']} | {r['company_name']}")

    # Tier & vertical counts
    tier_counts = Counter(c["listing_tier"] for c in merged_list)
    vert_counts = Counter(c["primary_vertical"] for c in merged_list)
    status_counts = Counter(c["trading_status"] for c in merged_list)

    # Save draft_merged.json
    draft_path = os.path.join(OUT_DIR, "draft_merged.json")
    # Sort draft listed first, then mcap desc, then name
    merged_list.sort(key=lambda c: (
        TIER_ORDER.get(c["listing_tier"], 9),
        -(c["market_cap_inr_cr"] if isinstance(c.get("market_cap_inr_cr"), (int, float)) else -1),
        c["company_name"].lower(),
    ))
    with open(draft_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "generated_at": "2026-12-25",
                "raw_record_count": len(all_records),
                "merged_record_count": len(merged_list),
                "exact_dedupes_merged": len(dedupe_log),
                "batch_counts": batch_counts,
                "companies": merged_list,
                "excluded_candidates": all_excluded,
            },
            f,
            indent=2,
            ensure_ascii=False,
        )

    # Save draft_audit_summary.md
    lines = [
        "# Draft Merge & Automated Audit Summary",
        "",
        f"- **Discovery batches merged**: {len(batch_files)}",
        f"- **Raw company records**: {len(all_records)}",
        f"- **Exact/Ticker duplicates merged**: {len(dedupe_log)}",
        f"- **Unique companies in `draft_merged.json`**: **{len(merged_list)}**",
        f"- **Excluded candidates logged**: {len(all_excluded)}",
        "",
        "## Batch Counts",
        "| Batch File | Worker | Companies | Excluded |",
        "|---|---|---:|---:|",
    ]
    for bname, bc in sorted(batch_counts.items()):
        lines.append(f"| `{bname}` | {bc['worker']} | {bc['companies']} | {bc['excluded']} |")

    lines += ["", "## Counts by Listing Tier", "| Tier | Count |", "|---|---:|"]
    for t in sorted(TIER_ORDER.keys(), key=lambda x: TIER_ORDER[x]):
        lines.append(f"| `{t}` | {tier_counts.get(t, 0)} |")

    lines += ["", "## Counts by Primary Vertical", "| Vertical | Count |", "|---|---:|"]
    for v, cnt in vert_counts.most_common():
        lines.append(f"| {v} | {cnt} |")

    lines += ["", "## Counts by Trading Status", "| Status | Count |", "|---|---:|"]
    for s, cnt in status_counts.most_common():
        lines.append(f"| {s} | {cnt} |")

    lines += ["", f"## Exact/Ticker Deduplications Applied ({len(dedupe_log)})"]
    for d in dedupe_log:
        lines.append(f"- `{d['match_key']}`: kept **{d['kept']}**, dropped {d['dropped']}")

    lines += ["", f"## Potential Fuzzy Duplicates for Wave 3 Review ({len(fuzzy_pairs)})"]
    for fp in sorted(fuzzy_pairs, key=lambda x: (-x["score"], x["key"]))[:150]:
        lines.append(f"- `[{fp['type']} {fp['score']}]` **{fp['key']}**: {fp['a']} **vs** {fp['b']}")

    lines += ["", f"## Listed (Tier 1–3) Missing Key Fields ({len(missing_listed_fields)})"]
    for m in missing_listed_fields:
        lines.append(f"- {m['company_name']} (`{m['tier']}`, NSE:`{m['nse_symbol']}`, BSE:`{m['bse_code']}`) missing: `{', '.join(m['missing'])}`")

    lines += [
        "",
        "## Screener.in Reconciliation (122 Unique Companies Across 5 Categories)",
        f"- Included: **{len(screener_recon['included'])}**",
        f"- Excluded: **{len(screener_recon['excluded'])}**",
        f"- Unaccounted: **{len(screener_recon['unaccounted'])}**",
    ]
    if screener_recon["unaccounted"]:
        lines += ["", "### Unaccounted Screener Companies (Action Required for `auditor-listed`!)"]
        for u in screener_recon["unaccounted"]:
            lines.append(f"- **{u['name']}** (`{u['slug']}`, cats: `{u['cats']}`, mcap: ₹{u['mcap']} Cr)")

    lines += [
        "",
        "## NSE Keyword Candidates Reconciliation (90 Rows)",
        f"- Included: **{nse_recon['included']}**",
        f"- Excluded: **{nse_recon['excluded']}**",
        f"- Unaccounted: **{len(nse_recon['unaccounted'])}**",
    ]
    if nse_recon["unaccounted"]:
        lines += ["", "### Unaccounted NSE Keyword Candidates (Action Required for `auditor-listed`!)"]
        for u in nse_recon["unaccounted"]:
            lines.append(f"- {u}")

    summary_path = os.path.join(OUT_DIR, "draft_audit_summary.md")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Wrote {draft_path} ({len(merged_list)} companies)")
    print(f"Wrote {summary_path}")
    print(f"Tiers: {dict(tier_counts)}")
    print(f"Exact dedupes: {len(dedupe_log)} | Fuzzy pairs: {len(fuzzy_pairs)}")
    print(f"Screener unaccounted: {len(screener_recon['unaccounted'])} | NSE kw unaccounted: {len(nse_recon['unaccounted'])}")
    print(f"Listed (Tier 1-3) missing key fields: {len(missing_listed_fields)}")


if __name__ == "__main__":
    main()
