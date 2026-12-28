#!/usr/bin/env python3
"""Bootstrap authoritative baseline datasets for Indian movie companies directory."""

import csv
import html
import json
import os
import re
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser

BASE_DIR = "/home/antigravity/indian_movie_companies"
RAW_DIR = os.path.join(BASE_DIR, "raw")
os.makedirs(RAW_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

KEYWORD_REGEX = re.compile(
    r"FILM|MOVIE|CINE|STUDIO|ENTERTAIN|MEDIA|PICTURE|VFX|ANIMAT|MUSIC|TELE|"
    r"\bART\b|ARTS|VISION|SCREEN|MULTIPLEX|THEATR|AUDIO|SOUND|BROADCAST|"
    r"CREATIVE|REEL|FRAME|POST|CONTENT|TOON|PIXEL|SHOW|STAGE|DRAMA|PLAY",
    re.IGNORECASE,
)


def fetch(url: str, timeout: int = 20, accept: str | None = None) -> bytes:
    headers = dict(HEADERS)
    if accept:
        headers["Accept"] = accept
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def download_nse_csvs() -> tuple[list[dict], list[dict]]:
    sources = {
        "mainboard": (
            "https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv",
            os.path.join(RAW_DIR, "nse_mainboard.csv"),
        ),
        "emerge": (
            "https://nsearchives.nseindia.com/emerge/corporates/content/SME_EQUITY_L.csv",
            os.path.join(RAW_DIR, "nse_emerge.csv"),
        ),
    }
    parsed = {}
    for label, (url, out_path) in sources.items():
        raw = fetch(url)
        with open(out_path, "wb") as f:
            f.write(raw)
        text = raw.decode("utf-8-sig", errors="ignore")
        reader = csv.DictReader(text.splitlines())
        rows = []
        for row in reader:
            cleaned = {(k or "").strip(): (v or "").strip() for k, v in row.items()}
            if cleaned.get("SYMBOL"):
                rows.append(cleaned)
        parsed[label] = rows
        print(f"[NSE {label}] Downloaded {len(rows)} rows -> {out_path}")

    candidates = []
    for board, rows in parsed.items():
        for r in rows:
            sym = r.get("SYMBOL", "")
            name = r.get("NAME OF COMPANY", "") or r.get("NAME_OF_COMPANY", "")
            if KEYWORD_REGEX.search(sym) or KEYWORD_REGEX.search(name):
                candidates.append(
                    {
                        "board": board,
                        "symbol": sym,
                        "company_name": name,
                        "series": r.get("SERIES", ""),
                        "date_of_listing": r.get("DATE OF LISTING", "") or r.get("DATE_OF_LISTING", ""),
                        "isin": r.get("ISIN NUMBER", "") or r.get("ISIN_NUMBER", ""),
                        "face_value": r.get("FACE VALUE", "") or r.get("FACE_VALUE", ""),
                    }
                )
    cand_path = os.path.join(RAW_DIR, "nse_keyword_candidates.csv")
    with open(cand_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["board", "symbol", "company_name", "series", "date_of_listing", "isin", "face_value"],
        )
        writer.writeheader()
        writer.writerows(candidates)
    print(f"[NSE candidates] Wrote {len(candidates)} keyword candidates -> {cand_path}")
    return parsed["mainboard"], parsed["emerge"]


def rebuild_nse_candidates():
    """Rebuild nse_keyword_candidates.csv from already downloaded CSV files."""
    candidates = []
    for board, fname in [("mainboard", "nse_mainboard.csv"), ("emerge", "nse_emerge.csv")]:
        path = os.path.join(RAW_DIR, fname)
        with open(path, "r", encoding="utf-8-sig", errors="ignore") as f:
            reader = csv.DictReader(f)
            for row in reader:
                r = {(k or "").strip(): (v or "").strip() for k, v in row.items()}
                sym = r.get("SYMBOL", "")
                name = r.get("NAME OF COMPANY", "") or r.get("NAME_OF_COMPANY", "")
                if not sym:
                    continue
                if KEYWORD_REGEX.search(sym) or KEYWORD_REGEX.search(name):
                    candidates.append(
                        {
                            "board": board,
                            "symbol": sym,
                            "company_name": name,
                            "series": r.get("SERIES", ""),
                            "date_of_listing": r.get("DATE OF LISTING", "") or r.get("DATE_OF_LISTING", ""),
                            "isin": r.get("ISIN NUMBER", "") or r.get("ISIN_NUMBER", ""),
                            "face_value": r.get("FACE VALUE", "") or r.get("FACE_VALUE", ""),
                        }
                    )
    cand_path = os.path.join(RAW_DIR, "nse_keyword_candidates.csv")
    with open(cand_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["board", "symbol", "company_name", "series", "date_of_listing", "isin", "face_value"],
        )
        writer.writeheader()
        writer.writerows(candidates)
    print(f"[NSE candidates] Rebuilt {len(candidates)} keyword candidates -> {cand_path}")


class ScreenerTableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_table = False
        self.in_row = False
        self.in_cell = False
        self.is_header_row = False
        self.current_row: list[dict] = []
        self.current_cell_text: list[str] = []
        self.current_href = ""
        self.headers: list[str] = []
        self.rows: list[list[dict]] = []

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        if tag == "table" and "data-table" in attrs_dict.get("class", ""):
            self.in_table = True
        elif self.in_table and tag == "tr":
            self.in_row = True
            self.current_row = []
            self.is_header_row = False
        elif self.in_row and tag in ("th", "td"):
            self.in_cell = True
            if tag == "th":
                self.is_header_row = True
            self.current_cell_text = []
            self.current_href = ""
        elif self.in_cell and tag == "a":
            href = attrs_dict.get("href", "")
            if "/company/" in href:
                self.current_href = href

    def handle_data(self, data):
        if self.in_cell:
            self.current_cell_text.append(data)

    def handle_endtag(self, tag):
        if self.in_cell and tag in ("th", "td"):
            text = re.sub(r"\s+", " ", "".join(self.current_cell_text)).strip()
            self.current_row.append({"text": text, "href": self.current_href})
            self.in_cell = False
        elif self.in_row and tag == "tr":
            if self.current_row:
                if self.is_header_row and not self.headers:
                    self.headers = [c["text"] for c in self.current_row]
                elif not self.is_header_row and any(c["href"] for c in self.current_row):
                    self.rows.append(self.current_row)
            self.in_row = False
        elif self.in_table and tag == "table":
            self.in_table = False


def parse_number(val: str):
    if not val:
        return None
    cleaned = val.replace(",", "").replace("₹", "").replace("%", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def scrape_screener_categories() -> dict:
    categories = [
        ("IN020402001", "Film Production, Distribution & Exhibition", "https://www.screener.in/market/IN02/IN0204/IN020402/IN020402001/"),
        ("IN020402003", "Media & Entertainment", "https://www.screener.in/market/IN02/IN0204/IN020402/IN020402003/"),
        ("IN020402004", "TV Broadcasting & Software Production", "https://www.screener.in/market/IN02/IN0204/IN020402/IN020402004/"),
        ("IN020402002", "Digital Entertainment", "https://www.screener.in/market/IN02/IN0204/IN020402/IN020402002/"),
        ("IN020401", "Media", "https://www.screener.in/market/IN02/IN0204/IN020401/"),
    ]
    all_by_slug: dict[str, dict] = {}
    cat_summary: dict[str, dict] = {}

    for code, label, base_url in categories:
        cat_rows = []
        seen_in_cat = set()
        expected_total = None
        for page in range(1, 10):
            url = base_url if page == 1 else f"{base_url}?page={page}"
            raw_html = fetch(url).decode("utf-8", errors="ignore")
            if page == 1:
                m = re.search(r"(\d+)\s+results?\s+found", raw_html, re.IGNORECASE)
                if not m:
                    m = re.search(r"List of\s+(\d+)\s+", raw_html, re.IGNORECASE)
                if m:
                    expected_total = int(m.group(1))
            parser = ScreenerTableParser()
            parser.feed(raw_html)
            if not parser.rows:
                break
            new_on_page = 0
            headers = parser.headers
            for row in parser.rows:
                name_cell = next((c for c in row if c["href"]), None)
                if not name_cell:
                    continue
                href = name_cell["href"]
                slug_match = re.search(r"/company/([^/]+)/", href)
                slug = slug_match.group(1) if slug_match else href
                if slug in seen_in_cat:
                    continue
                seen_in_cat.add(slug)
                new_on_page += 1
                row_map = {}
                for i, c in enumerate(row):
                    h = headers[i] if i < len(headers) else f"col_{i}"
                    row_map[h] = c["text"]
                cmp_val = None
                mcap_val = None
                for k, v in row_map.items():
                    kl = k.lower()
                    if "cmp" in kl:
                        cmp_val = parse_number(v)
                    elif "mar cap" in kl or "market cap" in kl:
                        mcap_val = parse_number(v)
                entry = {
                    "slug": slug,
                    "name": html.unescape(name_cell["text"]),
                    "screener_url": f"https://www.screener.in{href}",
                    "cmp_inr": cmp_val,
                    "market_cap_inr_cr": mcap_val,
                    "raw_cols": row_map,
                }
                cat_rows.append(entry)
                if slug not in all_by_slug:
                    all_by_slug[slug] = {
                        "slug": slug,
                        "name": entry["name"],
                        "screener_url": entry["screener_url"],
                        "cmp_inr": cmp_val,
                        "market_cap_inr_cr": mcap_val,
                        "categories": [],
                        "category_codes": [],
                    }
                if label not in all_by_slug[slug]["categories"]:
                    all_by_slug[slug]["categories"].append(label)
                    all_by_slug[slug]["category_codes"].append(code)
            has_next = bool(re.search(rf"\?page={page + 1}\b", raw_html))
            time.sleep(0.8)
            if new_on_page == 0 or not has_next:
                break

        cat_summary[code] = {
            "code": code,
            "label": label,
            "url": base_url,
            "expected_total": expected_total,
            "fetched_count": len(cat_rows),
            "companies": cat_rows,
        }
        print(f"[Screener {code}] {label}: fetched {len(cat_rows)} (expected={expected_total})")

    out = {
        "fetched_at": "2026-12-24",
        "unique_company_count": len(all_by_slug),
        "categories": cat_summary,
        "unique_companies": sorted(
            all_by_slug.values(),
            key=lambda x: (x["market_cap_inr_cr"] if x["market_cap_inr_cr"] is not None else -1),
            reverse=True,
        ),
    }
    out_path = os.path.join(RAW_DIR, "screener_media_entertainment.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"[Screener] Saved {len(all_by_slug)} unique companies -> {out_path}")
    return out


def fetch_wiki_category_members(title: str, max_depth: int = 0, depth: int = 0, visited: set | None = None) -> dict:
    if visited is None:
        visited = set()
    if title in visited:
        return {"pages": [], "subcategories": [], "subcat_pages": {}}
    visited.add(title)
    pages = []
    subcats = []
    cmcontinue = None
    wiki_headers = {
        "User-Agent": "IndianMovieDirectoryResearch/1.0 (https://example.org; python-urllib)",
        "Accept": "application/json",
    }
    while True:
        params = {
            "action": "query",
            "list": "categorymembers",
            "cmtitle": title,
            "cmlimit": "500",
            "cmprop": "ids|title|type",
            "format": "json",
        }
        if cmcontinue:
            params["cmcontinue"] = cmcontinue
        url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)
        data = None
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers=wiki_headers)
                with urllib.request.urlopen(req, timeout=20) as resp:
                    raw = resp.read()
                data = json.loads(raw.decode("utf-8", errors="ignore"))
                break
            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt < 2:
                    wait_s = 6 * (attempt + 1)
                    print(f"[Wikipedia] 429 on {title}, sleeping {wait_s}s...")
                    time.sleep(wait_s)
                else:
                    raise
        for m in data.get("query", {}).get("categorymembers", []):
            mtype = m.get("type")
            mtitle = m.get("title", "")
            if mtype == "page":
                pages.append(mtitle)
            elif mtype == "subcat":
                subcats.append(mtitle)
        cmcontinue = data.get("continue", {}).get("cmcontinue")
        time.sleep(1.5)
        if not cmcontinue:
            break

    subcat_pages = {}
    if depth < max_depth:
        for sc in subcats[:20]:
            if any(k in sc.lower() for k in ("cinema", "film", "animation", "record", "production", "studio")):
                res = fetch_wiki_category_members(sc, max_depth=max_depth, depth=depth + 1, visited=visited)
                subcat_pages[sc] = res["pages"]

    return {"pages": sorted(set(pages)), "subcategories": subcats, "subcat_pages": subcat_pages}


def scrape_wikipedia_categories() -> dict:
    cats = [
        "Category:Film_production_companies_of_India",
        "Category:Film_distributors_of_India",
        "Category:Cinema_chains_in_India",
        "Category:Indian_animation_studios",
        "Category:Indian_record_labels",
        "Category:Film_studios_in_India",
        "Category:Hindi_film_production_companies",
        "Category:Telugu_film_production_companies",
        "Category:Tamil_film_production_companies",
        "Category:Malayalam_film_production_companies",
        "Category:Kannada_film_production_companies",
        "Category:Bengali_film_production_companies",
        "Category:Marathi_film_production_companies",
        "Category:Punjabi_film_production_companies",
    ]
    result = {"fetched_at": "2026-12-24", "categories": {}}
    all_titles = set()
    for cat in cats:
        try:
            data = fetch_wiki_category_members(cat, max_depth=0, depth=0)
            result["categories"][cat] = data
            all_titles.update(data["pages"])
            print(f"[Wikipedia] {cat}: {len(data['pages'])} pages, {len(data['subcategories'])} subcats")
        except Exception as e:
            print(f"[Wikipedia] WARN {cat}: {e}")
            result["categories"][cat] = {"pages": [], "subcategories": [], "error": str(e)}

    result["unique_title_count"] = len(all_titles)
    out_path = os.path.join(RAW_DIR, "wikipedia_categories.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"[Wikipedia] Saved {len(all_titles)} unique titles -> {out_path}")
    return result


if __name__ == "__main__":
    download_nse_csvs()
    scrape_screener_categories()
    scrape_wikipedia_categories()
    print("[BOOTSTRAP DONE]")
