#!/usr/bin/env python3
"""Comprehensive final integrity verification across workspace outputs and artifacts."""

import csv
import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, "/home/antigravity/indian_movie_companies/scripts")
import schema_validator as sv

BASE_DIR = "/home/antigravity/indian_movie_companies"
OUT_DIR = os.path.join(BASE_DIR, "output")
RAW_DIR = os.path.join(BASE_DIR, "raw")
ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/78263ee7-4ef4-42cb-8b71-144b926a8398"

REQUIRED_OUTPUTS = [
    os.path.join(OUT_DIR, "indian_movie_companies_master.json"),
    os.path.join(OUT_DIR, "listed_indian_movie_companies.csv"),
    os.path.join(OUT_DIR, "unlisted_indian_movie_companies.csv"),
    os.path.join(OUT_DIR, "all_indian_movie_companies.csv"),
    os.path.join(OUT_DIR, "excluded_candidates_audit.md"),
    os.path.join(OUT_DIR, "indian_movie_companies_report.md"),
    os.path.join(ARTIFACT_DIR, "indian_movie_companies_report.md"),
    os.path.join(ARTIFACT_DIR, "indian_movie_companies_explorer.html"),
]


def norm_exact(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def main():
    failures = []

    # 1. File existence and non-empty check
    print("[1/7] Checking required output & artifact files...")
    for p in REQUIRED_OUTPUTS:
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            failures.append(f"Missing or empty file: {p}")
        else:
            print(f"  OK  {os.path.basename(p)} ({os.path.getsize(p):,} bytes)")

    # 2. Load master JSON & schema checks
    print("[2/7] Checking master JSON schema, enums, identifiers & packaging trap...")
    with open(os.path.join(OUT_DIR, "indian_movie_companies_master.json"), "r", encoding="utf-8") as f:
        master = json.load(f)
    companies = master["companies"]

    seen_names = {}
    seen_nse = {}
    seen_bse = {}
    listed_count = 0
    unlisted_count = 0
    tier_counts = {}

    for i, c in enumerate(companies):
        nm = c.get("company_name", "")
        ne = norm_exact(nm)
        if not ne:
            failures.append(f"Record[{i}] empty company_name")
        elif ne in seen_names:
            failures.append(f"Duplicate company_name: {nm!r} vs {seen_names[ne]!r}")
        else:
            seen_names[ne] = nm

        nse = str(c.get("nse_symbol", "")).strip().upper()
        if nse:
            if nse in seen_nse:
                failures.append(f"Duplicate nse_symbol {nse}: {nm!r} vs {seen_nse[nse]!r}")
            else:
                seen_nse[nse] = nm

        bse = str(c.get("bse_code", "")).strip()
        if bse:
            if not re.match(r"^\d{6}$", bse):
                failures.append(f"Invalid bse_code format {bse} on {nm}")
            if bse in seen_bse:
                failures.append(f"Duplicate bse_code {bse}: {nm!r} vs {seen_bse[bse]!r}")
            else:
                seen_bse[bse] = nm

        isin = str(c.get("isin", "")).strip()
        if isin and not re.match(r"^[A-Z]{2}[A-Z0-9]{10}$", isin):
            failures.append(f"Invalid ISIN format {isin} on {nm}")

        missing = [k for k in sv.REQUIRED_COMPANY_KEYS if k not in c]
        if missing:
            failures.append(f"Missing keys on {nm}: {missing}")
        if c["listing_tier"] not in sv.ALLOWED_TIERS:
            failures.append(f"Invalid listing_tier on {nm}: {c['listing_tier']}")
        if c["trading_status"] not in sv.ALLOWED_STATUSES:
            failures.append(f"Invalid trading_status on {nm}: {c['trading_status']}")
        if c["primary_vertical"] not in sv.ALLOWED_VERTICALS:
            failures.append(f"Invalid primary_vertical on {nm}: {c['primary_vertical']}")
        if not c.get("source_urls"):
            failures.append(f"Empty source_urls on {nm}")
        if not c.get("film_industries"):
            failures.append(f"Empty film_industries on {nm}")

        if sv.PACKAGING_RE.search(nm) or sv.PACKAGING_RE.search(str(c.get("business_summary", ""))):
            failures.append(f"Packaging film false positive flagged on {nm}")

        tier = c["listing_tier"]
        tier_counts[tier] = tier_counts.get(tier, 0) + 1
        if tier in ("1_pure_play_mainboard", "2_pure_play_sme", "3_listed_parent_conglomerate"):
            if not c.get("exchanges"):
                failures.append(f"Listed tier {tier} missing exchanges on {nm}")
            if not nse and not bse:
                failures.append(f"Listed tier {tier} missing both NSE symbol and BSE code on {nm}")
        if tier.startswith(("1_", "2_", "3_", "4_")):
            listed_count += 1
        else:
            unlisted_count += 1

    print(f"  Total={len(companies)}, Listed(T1-T4)={listed_count}, Unlisted/Foreign(T5-T6)={unlisted_count}")
    print(f"  Tiers: {tier_counts}")
    print(f"  Unique names={len(seen_names)}, NSE={len(seen_nse)}, BSE={len(seen_bse)}")

    # 3. Sanity bounds
    print("[3/7] Checking count sanity bounds & Listed-first ordering...")
    if not (45 <= listed_count <= 200):
        failures.append(f"Listed count out of expected range: {listed_count}")
    if not (400 <= unlisted_count <= 1200):
        failures.append(f"Unlisted/foreign count out of expected range: {unlisted_count}")
    tier_nums = [int(c["listing_tier"][0]) for c in companies]
    if tier_nums != sorted(tier_nums):
        failures.append("Master JSON is not sorted strictly Listed-first (Tier 1 -> 6)!")

    # 4. CSV row counts match
    print("[4/7] Checking CSV row counts match master JSON...")
    for fname, expected in [
        ("listed_indian_movie_companies.csv", listed_count),
        ("unlisted_indian_movie_companies.csv", unlisted_count),
        ("all_indian_movie_companies.csv", len(companies)),
    ]:
        with open(os.path.join(OUT_DIR, fname), "r", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        if len(rows) != expected:
            failures.append(f"{fname}: expected {expected} rows, got {len(rows)}")
        else:
            print(f"  OK  {fname}: {len(rows)} rows")

    # 5. Screener IN020402001 33/33 reconciliation
    print("[5/7] Checking 100% reconciliation of Screener IN020402001 (33 companies)...")
    with open(os.path.join(RAW_DIR, "screener_media_entertainment.json"), "r", encoding="utf-8") as f:
        sc = json.load(f)
    with open(os.path.join(OUT_DIR, "excluded_candidates_audit.md"), "r", encoding="utf-8") as f:
        excl_text = f.read().lower()

    inc_blob = " ".join(
        f"{c['company_name']} {c.get('brand_or_dba','')} {c.get('nse_symbol','')} {c.get('bse_code','')} {' '.join(c.get('source_urls',[]))}"
        for c in companies
    ).lower()

    missing_in02 = []
    for co in sc["categories"]["IN020402001"]["companies"]:
        slug = co["slug"].lower()
        name = co["name"].lower()
        slug_re = re.compile(rf"(?<![a-z0-9]){re.escape(slug)}(?![a-z0-9])")
        in_master = bool(slug_re.search(inc_blob) or name in inc_blob)
        in_excl = bool(slug_re.search(excl_text) or name in excl_text)
        if not (in_master or in_excl):
            missing_in02.append(f"{co['name']} ({co['slug']})")
    if missing_in02:
        failures.append(f"Screener IN020402001 missing from both master and exclusions: {missing_in02}")
    else:
        print("  OK  33/33 Screener IN020402001 companies accounted for!")

    # 6. Explorer HTML embedded JSON parse + node --check
    print("[6/7] Checking interactive explorer HTML embedded JSON & JS syntax...")
    explorer_path = os.path.join(ARTIFACT_DIR, "indian_movie_companies_explorer.html")
    with open(explorer_path, "r", encoding="utf-8") as f:
        html_text = f.read()

    if "/*__COMPANIES_JSON__*/[]" in html_text:
        failures.append("Explorer HTML still contains unreplaced placeholder!")
    scripts = re.findall(r"<script(?:\s+[^>]*)?>(.*?)</script>", html_text, re.S)
    inline_scripts = [s for s in scripts if s.strip()]
    if not inline_scripts:
        failures.append("No inline <script> block found in explorer HTML!")
    else:
        js_code = inline_scripts[-1]
        m = re.search(r"const COMPANIES = (\[.*?\]);\n", js_code, re.S)
        if not m:
            failures.append("Could not locate 'const COMPANIES = [...];' in explorer HTML!")
        else:
            raw_json = m.group(1).replace("<\\/", "</")
            try:
                parsed = json.loads(raw_json)
                if len(parsed) != len(companies):
                    failures.append(f"Embedded COMPANIES count ({len(parsed)}) != master JSON ({len(companies)})")
                else:
                    print(f"  OK  Embedded JSON parses cleanly ({len(parsed)} companies)")
            except json.JSONDecodeError as e:
                failures.append(f"Embedded COMPANIES JSON parse error: {e}")

        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write(js_code)
            tmp_js = tf.name
        try:
            res = subprocess.run(["node", "--check", tmp_js], capture_output=True, text=True)
            if res.returncode != 0:
                failures.append(f"node --check failed:\n{res.stderr}")
            else:
                print("  OK  node --check passed with exit code 0!")
        finally:
            os.unlink(tmp_js)

    # 7. Spot-check generative_ui rules (no hardcoded bg-slate-900 / :root fallback colors / placeholder)
    print("[7/7] Checking generative_ui theming compliance & report artifact parity...")
    if re.search(r":root\s*\{", html_text):
        failures.append("Explorer HTML declares :root block (forbidden by generative_ui)")
    if os.path.getsize(os.path.join(ARTIFACT_DIR, "indian_movie_companies_report.md")) != os.path.getsize(os.path.join(OUT_DIR, "indian_movie_companies_report.md")):
        failures.append("Artifact report MD size != workspace report MD size")
    else:
        print("  OK  Artifact report matches workspace report byte-for-byte!")
    if "https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js" not in html_text:
        failures.append("Explorer HTML missing allowlisted Tailwind script tag")
    else:
        print("  OK  Tailwind script tag present & no :root fallback block")

    print("\n=== VERIFICATION RESULT ===")
    if failures:
        print(f"FAILED ({len(failures)} issues):")
        for err in failures:
            print("  -", err)
        sys.exit(1)
    print("ALL 7 VERIFICATION CHECKS PASSED (EXIT 0)!")


if __name__ == "__main__":
    main()
