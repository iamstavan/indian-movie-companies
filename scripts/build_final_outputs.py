#!/usr/bin/env python3
"""Apply Wave 3 audit corrections, validate, sort, and build all final outputs."""

import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, "/home/antigravity/indian_movie_companies/scripts")
import schema_validator as sv

BASE_DIR = "/home/antigravity/indian_movie_companies"
OUT_DIR = os.path.join(BASE_DIR, "output")
BATCH_DIR = os.path.join(BASE_DIR, "batches")
RAW_DIR = os.path.join(BASE_DIR, "raw")
os.makedirs(OUT_DIR, exist_ok=True)

TIER_ORDER = {
    "1_pure_play_mainboard": 1,
    "2_pure_play_sme": 2,
    "3_listed_parent_conglomerate": 3,
    "4_listed_suspended_delisted_insolvent": 4,
    "5_unlisted_indian": 5,
    "6_foreign_listed_indian_subsidiary": 6,
}

TIER_LABELS = {
    "1_pure_play_mainboard": "Tier 1 — Pure-Play Mainboard Listed (NSE/BSE)",
    "2_pure_play_sme": "Tier 2 — Pure-Play SME Listed (NSE Emerge / BSE SME)",
    "3_listed_parent_conglomerate": "Tier 3 — Listed Indian Parents & Conglomerates with Movie Divisions",
    "4_listed_suspended_delisted_insolvent": "Tier 4 — Suspended / Delisted / Insolvent / Merged Listed (Historical)",
    "5_unlisted_indian": "Tier 5 — Unlisted Indian Companies",
    "6_foreign_listed_indian_subsidiary": "Tier 6 — Foreign-Listed Studio Indian Subsidiaries",
}

CSV_COLUMNS = [
    "listing_tier",
    "company_name",
    "brand_or_dba",
    "exchanges",
    "nse_symbol",
    "bse_code",
    "isin",
    "market_cap_inr_cr",
    "market_cap_as_of",
    "trading_status",
    "primary_vertical",
    "secondary_verticals",
    "film_industries",
    "hq_city",
    "parent_or_group",
    "key_subsidiaries_or_brands",
    "business_summary",
    "notable_credits_or_scale",
    "website",
    "source_urls",
    "notes",
]

LIST_COLS = {"exchanges", "secondary_verticals", "film_industries", "key_subsidiaries_or_brands", "source_urls"}


def norm_exact(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (name or "").lower())


def clean_str(val) -> str:
    return re.sub(r"\s+", " ", str(val or "")).strip()


def md_esc(val: str) -> str:
    s = clean_str(val).replace("|", "\\|").replace("\n", " ")
    return s


def fmt_mcap(val) -> str:
    if val is None or val == "":
        return "—"
    if isinstance(val, (int, float)):
        if val >= 1000:
            return f"₹{val:,.0f}"
        if val >= 10:
            return f"₹{val:,.1f}"
        return f"₹{val:,.2f}"
    return str(val)


def find_idx(companies: list[dict], name: str, bse_code: str = "") -> int | None:
    target_n = norm_exact(name)
    for i, c in enumerate(companies):
        if norm_exact(c["company_name"]) == target_n:
            return i
    if bse_code:
        for i, c in enumerate(companies):
            if str(c.get("bse_code", "")).strip() == str(bse_code).strip():
                return i
    return None


def dedupe_list(items: list) -> list[str]:
    seen = set()
    out = []
    for item in items or []:
        s = clean_str(item)
        if s and s.lower() not in seen:
            seen.add(s.lower())
            out.append(s)
    return out


def validate_record(c: dict, label_prefix: str = "") -> list[str]:
    errs = []
    label = f"{label_prefix}{c.get('company_name', '<unnamed>')}"
    missing = [k for k in sv.REQUIRED_COMPANY_KEYS if k not in c]
    if missing:
        errs.append(f"[{label}] missing keys: {missing}")
        return errs
    if not clean_str(c["company_name"]):
        errs.append(f"[{label}] empty company_name")
    if c["listing_tier"] not in sv.ALLOWED_TIERS:
        errs.append(f"[{label}] invalid listing_tier: {c['listing_tier']}")
    if c["trading_status"] not in sv.ALLOWED_STATUSES:
        errs.append(f"[{label}] invalid trading_status: {c['trading_status']}")
    if c["primary_vertical"] not in sv.ALLOWED_VERTICALS:
        errs.append(f"[{label}] invalid primary_vertical: {c['primary_vertical']}")
    if not isinstance(c["source_urls"], list) or len([u for u in c["source_urls"] if clean_str(u)]) == 0:
        errs.append(f"[{label}] empty source_urls")
    if c["listing_tier"] in ("1_pure_play_mainboard", "2_pure_play_sme", "3_listed_parent_conglomerate"):
        if not clean_str(c.get("nse_symbol")) and not clean_str(c.get("bse_code")):
            errs.append(f"[{label}] listed tier missing both nse_symbol and bse_code")
        if not isinstance(c.get("exchanges"), list) or len(c["exchanges"]) == 0:
            errs.append(f"[{label}] listed tier missing exchanges")
    if sv.PACKAGING_RE.search(str(c["company_name"])) or sv.PACKAGING_RE.search(str(c.get("business_summary", ""))):
        errs.append(f"[{label}] packaging/plastic film false positive flagged")
    bse = clean_str(c.get("bse_code", ""))
    if bse and not re.match(r"^\d{6}$", bse):
        errs.append(f"[{label}] invalid bse_code: {bse}")
    isin = clean_str(c.get("isin", ""))
    if isin and not re.match(r"^[A-Z]{2}[A-Z0-9]{10}$", isin):
        errs.append(f"[{label}] invalid isin: {isin}")
    if not isinstance(c.get("film_industries"), list) or len(c["film_industries"]) == 0:
        errs.append(f"[{label}] empty film_industries")
    return errs


def write_csv(path: str, rows: list[dict]):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for c in rows:
            out_row = {}
            for col in CSV_COLUMNS:
                val = c.get(col)
                if col in LIST_COLS:
                    out_row[col] = "; ".join(str(x) for x in (val or []))
                elif val is None:
                    out_row[col] = ""
                else:
                    out_row[col] = val
            writer.writerow(out_row)


def primary_region_bucket(c: dict) -> str:
    inds = [x.strip() for x in (c.get("film_industries") or [])]
    if not inds:
        return "Other Regional"
    # Choose primary language bucket cleanly for Production/Distribution sub-tables
    if "Hindi" in inds or "Pan-India" in inds:
        # Check if predominantly South/Regional with Pan-India secondary tag
        non_pan = [x for x in inds if x not in ("Pan-India", "Global/Hollywood")]
        if non_pan and non_pan[0] in ("Telugu", "Tamil", "Malayalam", "Kannada", "Bengali", "Marathi", "Punjabi", "Gujarati", "Bhojpuri", "Odia", "Assamese"):
            return non_pan[0]
        if "Hindi" in inds:
            return "Hindi / Bollywood & Pan-India"
        return "Pan-India"
    first = inds[0]
    if first in ("Telugu", "Tamil", "Malayalam", "Kannada", "Bengali", "Marathi", "Punjabi", "Gujarati"):
        return first
    if first in ("Bhojpuri", "Odia", "Assamese"):
        return first
    return "Other Regional & Northeast Indian"


def listed_table_rows(rows: list[dict], include_status: bool = True) -> list[str]:
    if include_status:
        out = [
            "| # | Company (Brand) | Exchanges | NSE Symbol | BSE Code | ISIN | MCap (₹ Cr) | Vertical | Industries | Status | Summary & Notable Credits |",
            "|---:|---|---|---|---|---|---:|---|---|---|---|",
        ]
    else:
        out = [
            "| # | Company (Brand) | Exchanges | NSE Symbol | BSE Code | ISIN | Vertical | Industries | Status | Summary & Notable Credits |",
            "|---:|---|---|---|---|---|---|---|---|---|",
        ]
    for i, c in enumerate(rows, 1):
        name = md_esc(c["company_name"])
        brand = clean_str(c.get("brand_or_dba", ""))
        display = f"**{name}** ({md_esc(brand)})" if brand and brand.lower() != c["company_name"].lower() else f"**{name}**"
        if c.get("website"):
            display = f"[{display}]({c['website']})"
        exch = ", ".join(c.get("exchanges") or []) or "—"
        nse = f"`{c['nse_symbol']}`" if c.get("nse_symbol") else "—"
        bse = f"`{c['bse_code']}`" if c.get("bse_code") else "—"
        isin = f"`{c['isin']}`" if c.get("isin") else "—"
        vert = md_esc(c["primary_vertical"])
        inds = md_esc(", ".join(c.get("film_industries") or []))
        status = md_esc(c["trading_status"])
        summ = md_esc(c.get("business_summary", ""))
        cred = md_esc(c.get("notable_credits_or_scale", ""))
        desc = f"{summ} {cred}".strip()
        if len(desc) > 260:
            desc = desc[:257].rstrip() + "..."
        if include_status:
            out.append(f"| {i} | {display} | {exch} | {nse} | {bse} | {isin} | {fmt_mcap(c.get('market_cap_inr_cr'))} | {vert} | {inds} | {status} | {desc} |")
        else:
            out.append(f"| {i} | {display} | {exch} | {nse} | {bse} | {isin} | {vert} | {inds} | {status} | {desc} |")
    return out


def unlisted_table_rows(rows: list[dict], show_parent: bool = False) -> list[str]:
    if show_parent:
        out = [
            "| # | Company (Brand) | Vertical | Parent / Group & Ticker | Industries | HQ | Status | Summary & Notable Credits |",
            "|---:|---|---|---|---|---|---|---|",
        ]
    else:
        out = [
            "| # | Company (Brand) | Vertical | Industries | HQ | Status | Summary & Notable Credits |",
            "|---:|---|---|---|---|---|---|",
        ]
    for i, c in enumerate(rows, 1):
        name = md_esc(c["company_name"])
        brand = clean_str(c.get("brand_or_dba", ""))
        display = f"**{name}** ({md_esc(brand)})" if brand and brand.lower() != c["company_name"].lower() else f"**{name}**"
        if c.get("website"):
            display = f"[{display}]({c['website']})"
        vert = md_esc(c["primary_vertical"])
        inds = md_esc(", ".join(c.get("film_industries") or []))
        hq = md_esc(c.get("hq_city", "") or "—")
        status = md_esc(c["trading_status"])
        summ = md_esc(c.get("business_summary", ""))
        cred = md_esc(c.get("notable_credits_or_scale", ""))
        desc = f"{summ} {cred}".strip()
        if len(desc) > 220:
            desc = desc[:217].rstrip() + "..."
        if show_parent:
            parent = md_esc(c.get("parent_or_group", "") or "—")
            out.append(f"| {i} | {display} | {vert} | {parent} | {inds} | {hq} | {status} | {desc} |")
        else:
            out.append(f"| {i} | {display} | {vert} | {inds} | {hq} | {status} | {desc} |")
    return out


def main():
    with open(os.path.join(OUT_DIR, "draft_merged.json"), "r", encoding="utf-8") as f:
        draft = json.load(f)
    with open(os.path.join(BATCH_DIR, "audit_listed_corrections.json"), "r", encoding="utf-8") as f:
        audit_listed = json.load(f)
    with open(os.path.join(BATCH_DIR, "audit_unlisted_corrections.json"), "r", encoding="utf-8") as f:
        audit_unlisted = json.load(f)

    companies = [dict(c) for c in draft["companies"]]
    excluded_all = [dict(e) for e in draft.get("excluded_candidates", [])]

    audit_log = []

    # 1. Apply removals from both audits
    for src_name, audit in (("auditor-listed", audit_listed), ("auditor-unlisted", audit_unlisted)):
        for rem in audit.get("remove", []):
            rname = rem["company_name"]
            idx = find_idx(companies, rname)
            if idx is None:
                raise RuntimeError(f"[{src_name}] remove target not found: {rname}")
            dropped = companies.pop(idx)
            excluded_all.append({
                "company_name": dropped["company_name"],
                "ticker_or_code": dropped.get("bse_code") or dropped.get("nse_symbol") or "",
                "source": src_name,
                "reason": rem.get("reason", "Removed during Wave 3 audit"),
                "_source_batch": f"{src_name}_removal",
            })
            audit_log.append(f"REMOVE [{src_name}]: {dropped['company_name']} — {rem.get('reason','')}")

    # 2. Apply merge_duplicates from auditor-unlisted
    for md in audit_unlisted.get("merge_duplicates", []):
        kname = md["keep"]
        dname = md["drop"]
        k_idx = find_idx(companies, kname)
        d_idx = find_idx(companies, dname)
        if k_idx is None:
            raise RuntimeError(f"[auditor-unlisted] merge keep target not found: {kname}")
        if d_idx is None:
            raise RuntimeError(f"[auditor-unlisted] merge drop target not found: {dname}")
        keep = companies[k_idx]
        drop = companies[d_idx]
        for fk, fv in (md.get("backfill_fields") or {}).items():
            keep[fk] = fv
        for lk in ("secondary_verticals", "film_industries", "key_subsidiaries_or_brands", "source_urls"):
            keep[lk] = dedupe_list((keep.get(lk) or []) + (drop.get(lk) or []))
        if not clean_str(keep.get("website")) and clean_str(drop.get("website")):
            keep["website"] = drop["website"]
        if drop.get("notes") and drop["notes"] not in (keep.get("notes") or ""):
            keep["notes"] = (clean_str(keep.get("notes")) + f" | [Merged duplicate '{drop['company_name']}']: {clean_str(drop['notes'])}").strip(" |")
        # Remove drop safely by object identity
        companies.pop(d_idx)
        audit_log.append(f"MERGE [auditor-unlisted]: kept '{kname}' <- dropped '{dname}'")

    # 3. Apply updates from both audits
    for src_name, audit in (("auditor-listed", audit_listed), ("auditor-unlisted", audit_unlisted)):
        for upd in audit.get("update", []):
            mname = upd["match_company_name"]
            mbse = upd.get("match_bse_code", "")
            idx = find_idx(companies, mname, mbse)
            if idx is None:
                raise RuntimeError(f"[{src_name}] update target not found: {mname} (bse={mbse})")
            rec = companies[idx]
            for fk, fv in (upd.get("fields") or {}).items():
                if fk == "source_urls" and isinstance(fv, list):
                    rec[fk] = dedupe_list(fv)
                elif fk in ("secondary_verticals", "film_industries", "key_subsidiaries_or_brands", "exchanges") and isinstance(fv, list):
                    rec[fk] = dedupe_list(fv)
                else:
                    rec[fk] = fv
            audit_log.append(f"UPDATE [{src_name}]: {rec['company_name']} ({', '.join((upd.get('fields') or {}).keys())})")

    # 4. Apply promote_to_listed (if any)
    for promo in audit_listed.get("promote_to_listed", []):
        rname = promo.pop("replaces_company_name", "")
        if rname:
            idx = find_idx(companies, rname)
            if idx is not None:
                companies.pop(idx)
        companies.append(promo)
        audit_log.append(f"PROMOTE [auditor-listed]: {promo['company_name']} -> {promo['listing_tier']}")

    # 5. Apply additions from both audits
    for src_name, audit in (("auditor-listed", audit_listed), ("auditor-unlisted", audit_unlisted)):
        for add_rec in audit.get("add", []):
            rec = dict(add_rec)
            # Check not already present
            if find_idx(companies, rec["company_name"], rec.get("bse_code", "")) is not None:
                print(f"WARN: [{src_name}] add target already present, skipping: {rec['company_name']}")
                continue
            companies.append(rec)
            audit_log.append(f"ADD [{src_name}]: {rec['company_name']} ({rec['listing_tier']})")

    # 6. Add exclusions_verified from auditor-listed
    for ex in audit_listed.get("exclusions_verified", []):
        ex_rec = dict(ex)
        ex_rec["_source_batch"] = "auditor-listed_verified"
        excluded_all.append(ex_rec)

    # 7. Strip internal fields & normalize
    clean_companies = []
    for c in companies:
        clean = {}
        for k in sv.REQUIRED_COMPANY_KEYS:
            val = c.get(k)
            if k in LIST_COLS:
                clean[k] = dedupe_list(val if isinstance(val, list) else [])
            elif k == "market_cap_inr_cr":
                clean[k] = float(val) if isinstance(val, (int, float)) else None
            else:
                clean[k] = clean_str(val)
        clean_companies.append(clean)

    # 8. Validate ALL records
    all_errs = []
    for c in clean_companies:
        all_errs.extend(validate_record(c))
    if all_errs:
        print(f"SCHEMA ERRORS ({len(all_errs)}):")
        for e in all_errs[:30]:
            print("  -", e)
        sys.exit(1)

    # 9. Sort: Listed FIRST (Tier 1 mcap desc, Tier 2 mcap desc, Tier 3 mcap desc, Tier 4 alpha), then Unlisted (Tier 5, Tier 6)
    def sort_key(c: dict):
        t = TIER_ORDER[c["listing_tier"]]
        if t in (1, 2, 3):
            mc = c["market_cap_inr_cr"]
            return (t, 0 if mc is not None else 1, -(mc if mc is not None else 0), c["company_name"].lower())
        if t == 4:
            return (t, 0, 0, c["company_name"].lower())
        # Tiers 5 & 6: Vertical -> Primary industry -> Company name
        prim_ind = c["film_industries"][0].lower() if c.get("film_industries") else "zzz"
        return (t, 0, f"{c['primary_vertical'].lower()}|{prim_ind}", c["company_name"].lower())

    clean_companies.sort(key=sort_key)

    listed_rows = [c for c in clean_companies if TIER_ORDER[c["listing_tier"]] <= 4]
    unlisted_rows = [c for c in clean_companies if TIER_ORDER[c["listing_tier"]] >= 5]

    tier1 = [c for c in listed_rows if c["listing_tier"] == "1_pure_play_mainboard"]
    tier2 = [c for c in listed_rows if c["listing_tier"] == "2_pure_play_sme"]
    tier3 = [c for c in listed_rows if c["listing_tier"] == "3_listed_parent_conglomerate"]
    tier4 = [c for c in listed_rows if c["listing_tier"] == "4_listed_suspended_delisted_insolvent"]
    tier5 = [c for c in unlisted_rows if c["listing_tier"] == "5_unlisted_indian"]
    tier6 = [c for c in unlisted_rows if c["listing_tier"] == "6_foreign_listed_indian_subsidiary"]

    pure_play_mcap = sum(c["market_cap_inr_cr"] for c in tier1 + tier2 if c["market_cap_inr_cr"] is not None)
    conglom_mcap = sum(c["market_cap_inr_cr"] for c in tier3 if c["market_cap_inr_cr"] is not None)

    tier_counts = Counter(c["listing_tier"] for c in clean_companies)
    vert_counts = Counter(c["primary_vertical"] for c in clean_companies)
    status_counts = Counter(c["trading_status"] for c in clean_companies)
    ind_counts = Counter()
    for c in clean_companies:
        for ind in c["film_industries"]:
            ind_counts[ind] += 1

    # Write Master JSON
    master_obj = {
        "title": "Indian Movie-Business Companies Directory (Listed & Unlisted)",
        "as_of_date": "2026-12-25",
        "total_companies": len(clean_companies),
        "summary": {
            "listed_total": len(listed_rows),
            "listed_active_total": len(tier1) + len(tier2) + len(tier3),
            "listed_pure_play_total": len(tier1) + len(tier2),
            "unlisted_and_foreign_total": len(unlisted_rows),
            "pure_play_listed_market_cap_inr_cr": round(pure_play_mcap, 2),
            "tier3_parent_market_cap_inr_cr": round(conglom_mcap, 2),
            "by_tier": dict(sorted(tier_counts.items(), key=lambda kv: TIER_ORDER[kv[0]])),
            "by_vertical": dict(vert_counts.most_common()),
            "by_status": dict(status_counts.most_common()),
            "by_film_industry_mentions": dict(ind_counts.most_common()),
        },
        "audit_actions_applied": audit_log,
        "companies": clean_companies,
    }
    master_path = os.path.join(OUT_DIR, "indian_movie_companies_master.json")
    with open(master_path, "w", encoding="utf-8") as f:
        json.dump(master_obj, f, indent=2, ensure_ascii=False)

    # Write CSVs
    write_csv(os.path.join(OUT_DIR, "listed_indian_movie_companies.csv"), listed_rows)
    write_csv(os.path.join(OUT_DIR, "unlisted_indian_movie_companies.csv"), unlisted_rows)
    write_csv(os.path.join(OUT_DIR, "all_indian_movie_companies.csv"), clean_companies)

    # Deduplicate excluded candidates for excluded_candidates_audit.md
    excl_seen = set()
    deduped_excl = []
    for e in excluded_all:
        nm = clean_str(e.get("company_name", ""))
        tk = clean_str(e.get("ticker_or_code", ""))
        rs = clean_str(e.get("reason", ""))
        key = (norm_exact(nm), tk.lower())
        if not nm:
            continue
        if key in excl_seen:
            continue
        excl_seen.add(key)
        deduped_excl.append({
            "company_name": nm,
            "ticker_or_code": tk,
            "source": clean_str(e.get("source", "") or e.get("_source_batch", "")),
            "reason": rs,
        })
    deduped_excl.sort(key=lambda x: x["company_name"].lower())

    # Write excluded_candidates_audit.md
    excl_md = [
        "# Excluded Candidates & False-Positive Audit Log",
        "",
        f"> **As of December 25, 2026** | **{len(deduped_excl)} unique screened-out candidates** documented across Waves 1, 2, and 3 (packaging/plastic films, non-movie media, news/print/cable/OOH/gaming, pure IT/telecom keyword hits, exited/pivoted firms, and cross-batch defers).",
        "",
        "## Why Screening Matters",
        "- **Packaging & Polymer \"Films\" Trap**: Excluded industrial film makers such as Jindal Poly Films, Nahar Poly Films, Garware Hi-Tech Films, Essen Speciality Films, Premier Polyfilm, Barflex Polyfilms, and 3B Films.",
        "- **Non-Movie Media & Pivoted Companies**: Excluded pure print/news, cable/DTH MSOs, OOH/advertising agencies, theme parks, pure radio/gaming, and recent pivots (`MMWL`, `AQYLON` ex-SABTN, `Namastika` ex-Net Pix Shorts, `AMAGI` broadcast SaaS, `JPL` pure telecom/digital holdco outside Reliance's movie assets).",
        "- **100% Screener `IN020402001` & NSE Keyword Reconciliation**: Every single company across Screener.in's 33 *Film Production, Distribution & Exhibition* listings (plus all 10 unaccounted `IN020401`/`RADIOWALLA` stocks and all 31 residual NSE keyword candidates) is accounted for either in the master directory or in this exclusion log.",
        "",
        f"## Full Screened-Out List ({len(deduped_excl)} Entries)",
        "",
        "| # | Company Name | Ticker / Code | Audit / Batch Source | Reason for Exclusion / Deferral |",
        "|---:|---|---|---|---|",
    ]
    for i, e in enumerate(deduped_excl, 1):
        excl_md.append(f"| {i} | {md_esc(e['company_name'])} | {md_esc(e['ticker_or_code']) or '—'} | `{md_esc(e['source'])}` | {md_esc(e['reason'])} |")

    with open(os.path.join(OUT_DIR, "excluded_candidates_audit.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(excl_md) + "\n")

    # Write indian_movie_companies_report.md
    rpt = [
        "# Indian Movie-Business Companies Directory (Listed & Unlisted)",
        "",
        "> **Data Freshness**: December 25, 2026 | **Coverage**: India (Pan-India + All Major Regional Film Industries) | **Ordering**: Listed companies FIRST and preferred, followed by Unlisted Indian companies and Foreign-Listed Studio Indian Subsidiaries.",
        "",
        "## Executive Summary",
        "",
        f"This directory catalogues **{len(clean_companies)} verified companies** operating across the Indian movie value chain — film production, theatrical distribution & syndication, exhibition (multiplexes & cinemas), animation & VFX, post-production/labs/studio complexes, film music & audio rights, digital cinema technology, and movie ecosystem platforms (OTT film studios, ticketing, talent/casting). Every entry was researched, cross-referenced against official NSE/BSE files, Screener.in, Wikipedia, regulatory filings, and December 2026 market/corporate disclosures, deduplicated, and audited by independent Wave 3 verification passes.",
        "",
        "### Portfolio Snapshot",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| **Total Verified Companies** | **{len(clean_companies)}** |",
        f"| Active Listed — Pure-Play Mainboard (`Tier 1`) | **{len(tier1)}** |",
        f"| Active Listed — Pure-Play SME (`Tier 2`) | **{len(tier2)}** |",
        f"| Active Listed — Indian Parents & Conglomerates (`Tier 3`) | **{len(tier3)}** |",
        f"| Historical Listed — Suspended / Delisted / CIRP / Merged (`Tier 4`) | **{len(tier4)}** |",
        f"| **Total Listed (Tiers 1–4)** | **{len(listed_rows)}** |",
        f"| Unlisted Indian Companies (`Tier 5`) | **{len(tier5)}** |",
        f"| Foreign-Listed Studio Indian Subsidiaries (`Tier 6`) | **{len(tier6)}** |",
        f"| Combined Pure-Play Listed Market Cap (Tiers 1 + 2, Dec 2026) | **₹{pure_play_mcap:,.0f} Cr** |",
        f"| Unique Screened-Out Candidates Documented | **{len(deduped_excl)}** |",
        "",
        "### Breakdown by Primary Vertical",
        "",
        "| Primary Vertical | Total | Listed (T1–T4) | Unlisted / Foreign (T5–T6) |",
        "|---|---:|---:|---:|",
    ]
    for v, total in vert_counts.most_common():
        lc = sum(1 for c in listed_rows if c["primary_vertical"] == v)
        uc = sum(1 for c in unlisted_rows if c["primary_vertical"] == v)
        rpt.append(f"| {v} | {total} | {lc} | {uc} |")

    rpt += [
        "",
        "### Breakdown by Trading / Operating Status",
        "",
        "| Status | Count |",
        "|---|---:|",
    ]
    for s, cnt in status_counts.most_common():
        rpt.append(f"| {s} | {cnt} |")

    rpt += [
        "",
        "### Key 2024–2026 Industry & Corporate Developments Captured",
        "- **Listed Pure-Play Moves & IPOs**: `PANORAMA` (NSE Mainboard Aug 2026), `SUNSHINE` (Mainboard IPO Aug 25, 2026; reconciled Dec 24 mcap ₹1,040 Cr), `SOBO Films Holding` (`545064`, BSE SME IPO Dec 16, 2026), `OPTIMYSTIX` (NSE Emerge Aug 14, 2026), `CONNPLEX` (Aug 2025), `STUDIOLSD` (Aug 2025), `MMEL` (Jul 2025), `IDENTICAL` (Dec 2024), `TIPSFILMS` (board-approved promoter voluntary delisting proposal at ₹400/share on Dec 7, 2026; e-voting through Jan 10, 2027), and `V R Films & Studios` (`542654`, migrated to BSE Mainboard). Note: `Insomnia Media and Content Services` withdrew/deferred its SME offer document and remains unlisted.",
        "- **Major Conglomerate & M&A Consolidation**: **Reliance Industries** (`RELIANCE`) holds Jio Studios, **63.16% of JioStar India** (JV with Disney 36.84%, Star Studio18 + JioHotstar), **50.1% of Sikhya Entertainment** (Feb 2026), and **50.94% direct Network18** (Dec 2026) — Jio Platforms (`JPL`, IPO Oct 28, 2026) holds telecom/digital apps outside Reliance's movie assets. **Eternal Ltd** (ex-Zomato) owns **District** movie ticketing (acquired Paytm Insider / TicketNew in 2024). **Dharma Productions** (50% Serene Productions, Oct 2024), **Bhansali Productions** (Saregama ₹325 Cr CCPS, Dec 2025), **Excel Entertainment** (30% Universal Music India at ₹2,400 Cr val., Jan 2026), **BookMyShow / Big Tree Entertainment** (KKR ₹350 Cr Series E, Dec 2026, ~₹6,139 Cr val.; ~36.93% Network18), and **Skydance Corporation (`NYSE: SKYD`)** completed its acquisition of Warner Bros. Discovery on Oct 6, 2026 (placing both Warner Bros. Pictures India and Paramount Pictures India under Skydance).",
        "- **Insolvency, Suspension & Restructuring Watch**: `EROSMEDIA` (suspended since Dec 2024; interlinked SEBI Feb 2026 order on `503685` Mediaone Global), `TVVISION` (CIRP admitted Jul 30, 2026), `KSERASERA` (CIRP concluded Nov 23, 2026), `DQE`/`533176` (CIRP/Liquidation), `Channel Nine` (delisted Dec 2025), `Spicy Entertainment` (delisted Sep 2024), **Technicolor Group Feb 2025 breakup** (`MPC India`/`Technicolor India`/`Trace VFX` defunct; `The Mill` & `Technicolor Games` rescued by TransPerfect; `Mikros Animation` acquired by Rodeo FX), `RBEP Entertainment` (CIRP Oct 2025), `Planet Marathi Seller Services` (CIRP Oct 2025), and `Carnival Films` (NCLAT Jan 2026).",
        "- **Still Privately Held (Verified Dec 25, 2026)**: Yash Raj Films, T-Series (Super Cassettes Industries), Mythri Movie Makers (IPO explored Nov 2026, not yet filed), Hombale Films, Red Chillies Entertainment, Cinépolis India (504 screens), BookMyShow / Big Tree Entertainment, and Qube Cinema Technologies.",
        "",
        "---",
        "",
        "# Part I: Listed Indian Movie Companies (First & Preferred)",
        "",
        f"## 1. {TIER_LABELS['1_pure_play_mainboard']} ({len(tier1)} Companies)",
        "",
        "Sorted by Market Cap (₹ Cr, descending as of Dec 2026).",
        "",
    ]
    rpt += listed_table_rows(tier1, include_status=True)

    rpt += [
        "",
        f"## 2. {TIER_LABELS['2_pure_play_sme']} ({len(tier2)} Companies)",
        "",
        "Sorted by Market Cap (₹ Cr, descending as of Dec 2026).",
        "",
    ]
    rpt += listed_table_rows(tier2, include_status=True)

    rpt += [
        "",
        f"## 3. {TIER_LABELS['3_listed_parent_conglomerate']} ({len(tier3)} Companies)",
        "",
        "Actively listed Indian conglomerates, broadcasters, consumer-tech platforms, or investment holdcos with material movie studios, music labels, OTT film arms, cinema ticketing, or controlling/associate stakes in pure-play movie companies. Note: `542727` City Pulse Multiventures was reclassified here on audit because diversified non-cinema subsidiaries now drive consolidated revenue.",
        "",
    ]
    rpt += listed_table_rows(tier3, include_status=True)

    rpt += [
        "",
        f"## 4. {TIER_LABELS['4_listed_suspended_delisted_insolvent']} ({len(tier4)} Companies)",
        "",
        "Historical reference for previously active Indian listed movie/cinema/animation stocks that are currently suspended, compulsorily/voluntarily delisted, in CIRP/liquidation, or merged into surviving listed peers (e.g., INOX Leisure → PVR INOX).",
        "",
    ]
    rpt += listed_table_rows(tier4, include_status=False)

    # Part II: Unlisted Indian Movie Companies
    rpt += [
        "",
        "---",
        "",
        f"# Part II: Unlisted Indian Movie Companies ({len(tier5)} Companies)",
        "",
        "Organized by primary movie vertical, with Film Production & Distribution further segmented by regional film industry.",
        "",
    ]

    prod_verts = {"Film Production", "Film Production & Distribution", "Film Distribution & Syndication"}
    tier5_prod = [c for c in tier5 if c["primary_vertical"] in prod_verts]
    tier5_other = [c for c in tier5 if c["primary_vertical"] not in prod_verts]

    region_groups = defaultdict(list)
    for c in tier5_prod:
        region_groups[primary_region_bucket(c)].append(c)

    region_order = [
        "Hindi / Bollywood & Pan-India",
        "Pan-India",
        "Telugu",
        "Tamil",
        "Malayalam",
        "Kannada",
        "Bengali",
        "Marathi",
        "Punjabi",
        "Gujarati",
        "Bhojpuri",
        "Odia",
        "Assamese",
        "Other Regional & Northeast Indian",
    ]
    rpt += ["## Film Production, Distribution & Syndication (By Regional Industry)", ""]
    for reg in region_order:
        grp = region_groups.get(reg, [])
        if not grp:
            continue
        grp.sort(key=lambda x: x["company_name"].lower())
        rpt += [f"### {reg} ({len(grp)})", ""]
        rpt += unlisted_table_rows(grp, show_parent=False)
        rpt += [""]

    other_vert_order = [
        "Animation & VFX",
        "Film Exhibition (Multiplexes & Cinemas)",
        "Film Music & Audio Rights",
        "Post-Production, Labs & Studio Facilities",
        "Digital Cinema & Film Technology",
        "Movie Ecosystem (OTT, Ticketing, Talent & Financing)",
    ]
    other_groups = defaultdict(list)
    for c in tier5_other:
        other_groups[c["primary_vertical"]].append(c)

    for ov in other_vert_order:
        grp = other_groups.get(ov, [])
        if not grp:
            continue
        grp.sort(key=lambda x: x["company_name"].lower())
        rpt += [f"## {ov} — Unlisted Indian ({len(grp)})", ""]
        rpt += unlisted_table_rows(grp, show_parent=True)
        rpt += [""]

    # Part III: Foreign-Listed Studio Indian Subsidiaries
    rpt += [
        "---",
        "",
        f"# Part III: Foreign-Listed Studio Indian Subsidiaries ({len(tier6)} Companies)",
        "",
        "Indian operating subsidiaries and hubs of foreign-listed global studios, music majors, VFX houses, streaming platforms, cinema technology leaders, and measurement firms. Parent ticker symbols are listed in the Parent / Group column.",
        "",
    ]
    tier6_sorted = sorted(tier6, key=lambda x: (x["primary_vertical"], x["company_name"].lower()))
    rpt += unlisted_table_rows(tier6_sorted, show_parent=True)

    # Part IV: Methodology & Audit Summary
    rpt += [
        "",
        "---",
        "",
        "# Part IV: Methodology, Scope & Audit Summary",
        "",
        "- **Sources & Baseline Data**: Official NSE Mainboard (`2,663` equities) and NSE Emerge (`591` equities) CSV dumps (`nsearchives.nseindia.com`), complete Screener.in pagination across all 5 Media/Entertainment/Film sub-industries (`122` unique stocks, incl. 33/33 in `IN020402001`), Wikipedia category dumps, BSE/NSE corporate filings, SEBI/NCLT/NCLAT orders, DRHPs, official company websites, and financial/trade news through **December 25, 2026**.",
        "- **Multi-Wave Swarm Architecture**: 4 Wave 1 listed-discovery workers → 6 Wave 2 unlisted/regional/vertical workers → automated merge & fuzzy-duplicate pre-audit (`912` raw → `909` draft) → 2 independent Wave 3 auditors (`auditor-listed` & `auditor-unlisted`) → deterministic synthesis & verification.",
        f"- **Wave 3 Audit Actions Applied**: `{len(audit_log)}` total actions (`{len(audit_listed.get('add', [])) + len(audit_unlisted.get('add', []))}` additions, `{len(audit_listed.get('update', [])) + len(audit_unlisted.get('update', []))}` updates, `{len(audit_unlisted.get('merge_duplicates', []))}` duplicate merges, `{len(audit_listed.get('remove', [])) + len(audit_unlisted.get('remove', []))}` removals, `{len(audit_listed.get('exclusions_verified', []))}` newly verified exclusions).",
        f"- **Full Exclusion Log**: See `excluded_candidates_audit.md` ({len(deduped_excl)} unique screened-out candidates).",
        "- **Companion Files**: `indian_movie_companies_master.json`, `listed_indian_movie_companies.csv`, `unlisted_indian_movie_companies.csv`, `all_indian_movie_companies.csv`, and interactive `indian_movie_companies_explorer.html`.",
    ]

    with open(os.path.join(OUT_DIR, "indian_movie_companies_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(rpt) + "\n")

    print(f"[FINAL BUILD COMPLETE]")
    print(f"  Total verified companies: {len(clean_companies)}")
    print(f"  Listed (T1-T4): {len(listed_rows)} -> T1={len(tier1)}, T2={len(tier2)}, T3={len(tier3)}, T4={len(tier4)}")
    print(f"  Unlisted/Foreign (T5-T6): {len(unlisted_rows)} -> T5={len(tier5)}, T6={len(tier6)}")
    print(f"  Pure-play listed MCap (T1+T2): Rs {pure_play_mcap:,.2f} Cr")
    print(f"  Audit actions applied: {len(audit_log)} | Deduplicated exclusions: {len(deduped_excl)}")
    print(f"  Outputs written to: {OUT_DIR}")


if __name__ == "__main__":
    main()
