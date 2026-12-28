#!/usr/bin/env python3
"""Schema validator for Indian movie companies batch JSON files."""

import json
import re
import sys
from collections import Counter

REQUIRED_COMPANY_KEYS = [
    "company_name",
    "brand_or_dba",
    "listing_tier",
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

ALLOWED_TIERS = {
    "1_pure_play_mainboard",
    "2_pure_play_sme",
    "3_listed_parent_conglomerate",
    "4_listed_suspended_delisted_insolvent",
    "5_unlisted_indian",
    "6_foreign_listed_indian_subsidiary",
}

ALLOWED_STATUSES = {
    "Active",
    "Suspended",
    "Delisted",
    "Insolvent/CIRP",
    "Merged",
    "Unlisted",
    "Acquired",
    "Defunct",
}

ALLOWED_VERTICALS = {
    "Film Production",
    "Film Distribution & Syndication",
    "Film Production & Distribution",
    "Film Exhibition (Multiplexes & Cinemas)",
    "Animation & VFX",
    "Post-Production, Labs & Studio Facilities",
    "Film Music & Audio Rights",
    "Digital Cinema & Film Technology",
    "Movie Ecosystem (OTT, Ticketing, Talent & Financing)",
}

PACKAGING_RE = re.compile(
    r"\b(poly\s*film|poly\s*films|bopp|bopet|packaging\s+film|polyester\s+film|"
    r"flexible\s+packaging|plastic\s+film|shrink\s+film|stretch\s+film|"
    r"optical\s+film|window\s+film|thermal\s+film|metallized\s+film)\b",
    re.IGNORECASE,
)


def validate_file(path: str) -> tuple[list[str], dict]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    errors = []
    if not isinstance(data, dict):
        return [f"{path}: root must be a JSON object"], {}
    for top_key in ("worker", "generated_at", "companies", "excluded_candidates"):
        if top_key not in data:
            errors.append(f"{path}: missing top-level key '{top_key}'")

    companies = data.get("companies", [])
    if not isinstance(companies, list):
        errors.append(f"{path}: 'companies' must be a list")
        return errors, {}

    tier_counts = Counter()
    vert_counts = Counter()
    seen_names = set()

    for idx, c in enumerate(companies):
        label = c.get("company_name", f"index[{idx}]") if isinstance(c, dict) else f"index[{idx}]"
        if not isinstance(c, dict):
            errors.append(f"[{idx}] record is not an object")
            continue
        missing = [k for k in REQUIRED_COMPANY_KEYS if k not in c]
        if missing:
            errors.append(f"[{label}] missing keys: {missing}")
            continue

        name = str(c["company_name"]).strip()
        if not name:
            errors.append(f"[{idx}] empty company_name")
        norm = name.lower()
        if norm in seen_names:
            errors.append(f"[{label}] duplicate company_name within batch")
        seen_names.add(norm)

        tier = c["listing_tier"]
        if tier not in ALLOWED_TIERS:
            errors.append(f"[{label}] invalid listing_tier: {tier}")
        status = c["trading_status"]
        if status not in ALLOWED_STATUSES:
            errors.append(f"[{label}] invalid trading_status: {status}")
        vert = c["primary_vertical"]
        if vert not in ALLOWED_VERTICALS:
            errors.append(f"[{label}] invalid primary_vertical: {vert}")

        if not isinstance(c["source_urls"], list) or len([u for u in c["source_urls"] if str(u).strip()]) == 0:
            errors.append(f"[{label}] source_urls must be a non-empty list")

        if tier in ("1_pure_play_mainboard", "2_pure_play_sme", "3_listed_parent_conglomerate"):
            if not str(c.get("nse_symbol", "")).strip() and not str(c.get("bse_code", "")).strip():
                errors.append(f"[{label}] listed tier {tier} must have nse_symbol or bse_code")
            if not isinstance(c.get("exchanges"), list) or len(c["exchanges"]) == 0:
                errors.append(f"[{label}] listed tier {tier} must have non-empty exchanges")

        if not isinstance(c.get("secondary_verticals"), list):
            errors.append(f"[{label}] secondary_verticals must be a list")
        if not isinstance(c.get("film_industries"), list) or len(c["film_industries"]) == 0:
            errors.append(f"[{label}] film_industries must be a non-empty list")
        if not isinstance(c.get("key_subsidiaries_or_brands"), list):
            errors.append(f"[{label}] key_subsidiaries_or_brands must be a list")

        mcap = c.get("market_cap_inr_cr")
        if mcap is not None and not isinstance(mcap, (int, float)):
            errors.append(f"[{label}] market_cap_inr_cr must be number or null, got {type(mcap).__name__}")

        if PACKAGING_RE.search(name) or PACKAGING_RE.search(str(c.get("business_summary", ""))):
            errors.append(f"[{label}] FLAGGED packaging/plastic film false positive!")

        bse = str(c.get("bse_code", "")).strip()
        if bse and not re.match(r"^\d{6}$", bse):
            errors.append(f"[{label}] bse_code should be 6 digits or empty, got '{bse}'")

        isin = str(c.get("isin", "")).strip()
        if isin and not re.match(r"^[A-Z]{2}[A-Z0-9]{10}$", isin):
            errors.append(f"[{label}] isin format invalid: '{isin}'")

        tier_counts[tier] += 1
        vert_counts[vert] += 1

    stats = {
        "worker": data.get("worker"),
        "company_count": len(companies),
        "excluded_count": len(data.get("excluded_candidates", [])),
        "tiers": dict(tier_counts),
        "verticals": dict(vert_counts),
    }
    return errors, stats


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 schema_validator.py <batch1.json> [batch2.json ...]")
        sys.exit(2)
    any_err = False
    for path in sys.argv[1:]:
        errs, stats = validate_file(path)
        print(f"=== {path} ===")
        print(json.dumps(stats, indent=2))
        if errs:
            any_err = True
            print(f"ERRORS ({len(errs)}):")
            for e in errs[:50]:
                print("  -", e)
            if len(errs) > 50:
                print(f"  ... and {len(errs) - 50} more errors")
        else:
            print("STATUS: OK")
    sys.exit(1 if any_err else 0)


if __name__ == "__main__":
    main()
