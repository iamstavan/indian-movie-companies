#!/usr/bin/env python3
"""Populate user-facing report and inject master JSON into explorer HTML artifact."""

import json
import os
import shutil

MASTER_JSON = "/home/antigravity/indian_movie_companies/output/indian_movie_companies_master.json"
REPORT_SRC = "/home/antigravity/indian_movie_companies/output/indian_movie_companies_report.md"
ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/78263ee7-4ef4-42cb-8b71-144b926a8398"
REPORT_DST = os.path.join(ARTIFACT_DIR, "indian_movie_companies_report.md")
EXPLORER_HTML = os.path.join(ARTIFACT_DIR, "indian_movie_companies_explorer.html")

PLACEHOLDER = "/*__COMPANIES_JSON__*/[]"


def main():
    shutil.copyfile(REPORT_SRC, REPORT_DST)
    print(f"Copied full report -> {REPORT_DST} ({os.path.getsize(REPORT_DST)} bytes)")

    with open(MASTER_JSON, "r", encoding="utf-8") as f:
        master = json.load(f)
    companies = master["companies"]
    # Escape </ so script tag cannot terminate prematurely; also escape U+2028/U+2029
    payload = (
        json.dumps(companies, ensure_ascii=False, separators=(",", ":"))
        .replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )

    with open(EXPLORER_HTML, "r", encoding="utf-8") as f:
        html_text = f.read()

    if PLACEHOLDER not in html_text:
        raise RuntimeError(f"Placeholder {PLACEHOLDER!r} not found in {EXPLORER_HTML}")

    updated = html_text.replace(PLACEHOLDER, payload, 1)
    with open(EXPLORER_HTML, "w", encoding="utf-8") as f:
        f.write(updated)
    print(f"Injected {len(companies)} companies into {EXPLORER_HTML} ({os.path.getsize(EXPLORER_HTML)} bytes)")


if __name__ == "__main__":
    main()
