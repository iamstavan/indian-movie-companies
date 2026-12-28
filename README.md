# Indian Movie-Business Companies Directory

Verified directory of **918 Indian movie-business companies** (data freshness: **December 25, 2026**), ordered **listed first**, spanning production, distribution, exhibition, animation & VFX, post-production/studios, film music & audio rights, digital cinema technology, and foreign-listed studio Indian subsidiaries.

## Headline Counts
- **Total Verified Companies:** `918`
- **Listed (Tiers 1–4):** `95`
  - Tier 1 — Pure-Play Mainboard (`NSE` / `BSE`): `43`
  - Tier 2 — Pure-Play SME (`NSE Emerge` / `BSE SME`): `17`
  - Tier 3 — Listed Indian Parents & Conglomerates with Movie Divisions: `7`
  - Tier 4 — Suspended / Delisted / CIRP / Merged Listed (Historical): `28`
- **Unlisted & Foreign-Listed Subsidiaries (Tiers 5–6):** `823`
  - Tier 5 — Unlisted Indian Companies: `782`
  - Tier 6 — Foreign-Listed Studio Indian Subsidiaries: `41`
- **Screened-Out Candidates Logged:** `371` unique exclusions

## Repository Structure
- `output/` — Final deliverables:
  - `indian_movie_companies_explorer.html` — Interactive searchable/filterable HTML explorer (open directly in a browser)
  - `indian_movie_companies_report.md` — Full structured Markdown report
  - `indian_movie_companies_master.json` — Master dataset JSON (all 918 records)
  - `all_indian_movie_companies.csv` — Combined CSV (918 rows, Listed first)
  - `listed_indian_movie_companies.csv` — Listed companies only (95 rows)
  - `unlisted_indian_movie_companies.csv` — Unlisted & foreign subsidiaries CSV (823 rows)
  - `excluded_candidates_audit.md` — Screened-out candidates & false-positive audit log
  - `draft_merged.json`, `draft_audit_summary.md` — Intermediate pre-audit outputs
- `batches/` — Multi-wave swarm research batches & Wave 3 independent audit corrections
- `raw/` — Source snapshots (NSE mainboard/Emerge CSVs, Screener media JSON, Wikipedia categories)
- `scripts/` — Data bootstrap, schema validation, merge/audit, final build, explorer injection, and verification scripts
