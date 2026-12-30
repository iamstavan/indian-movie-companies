import os
import time
import json
import re
from bs4 import BeautifulSoup
import requests

os.makedirs('/home/antigravity/indian_movie_companies/vfx_investment_case/raw', exist_ok=True)
os.makedirs('/home/antigravity/indian_movie_companies/vfx_investment_case/batches', exist_ok=True)

companies = [
    {"sym": "PFOCUS", "url": "https://www.screener.in/company/PFOCUS/consolidated/"},
    {"sym": "BASILIC", "url": "https://www.screener.in/company/BASILIC/consolidated/"},
    {"sym": "PHANTOMFX", "url": "https://www.screener.in/company/PHANTOMFX/consolidated/"},
    {"sym": "DIGIKORE", "url": "https://www.screener.in/company/DIGIKORE/consolidated/"},
    {"sym": "IDENTICAL", "url": "https://www.screener.in/company/IDENTICAL/"},
    {"sym": "PPSL", "url": "https://www.screener.in/company/PPSL/"},
]

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

verified_data = {}

def clean_num(val):
    if not val:
        return None
    val_clean = val.replace(',', '').replace('₹', '').strip()
    if val_clean in ['', '-', 'N/A', 'nan']:
        return None
    try:
        if '.' in val_clean:
            return float(val_clean)
        else:
            return int(val_clean)
    except:
        return val_clean

for comp in companies:
    sym = comp["sym"]
    url = comp["url"]
    print(f"Fetching {sym} from {url}...")
    time.sleep(2.0)
    try:
        resp = requests.get(url, headers=headers, timeout=15)
        print(f"{sym} status: {resp.status_code}")
        html_content = resp.text
        html_path = f"/home/antigravity/indian_movie_companies/vfx_investment_case/raw/screener_{sym}.html"
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_content)
    except Exception as e:
        print(f"Error fetching {sym}: {e}")
        continue

    soup = BeautifulSoup(html_content, 'html.parser')
    
    company_id = None
    body_tag = soup.find('body')
    if body_tag and body_tag.get('data-company-id'):
        company_id = body_tag.get('data-company-id')
    else:
        match = re.search(r'company_id\s*[:=]\s*(\d+)', html_content)
        if match:
            company_id = match.group(1)
        else:
            el = soup.find(attrs={"data-company-id": True})
            if el:
                company_id = el.get("data-company-id")

    top_ratios = {}
    tr_div = soup.find(id='top-ratios')
    if tr_div:
        li_list = tr_div.find_all('li')
        for li in li_list:
            name_span = li.find('span', class_='name')
            val_span = li.find('span', class_='number')
            if name_span and val_span:
                key = name_span.get_text(strip=True).lower().replace(' ', '_').replace('(', '').replace(')', '').replace('.', '')
                val = val_span.get_text(strip=True)
                top_ratios[key] = clean_num(val)

    pros = [li.get_text(strip=True) for li in soup.select('.pros li')]
    cons = [li.get_text(strip=True) for li in soup.select('.cons li')]

    def parse_table(table_id):
        table = soup.find(id=table_id)
        if not table:
            table = soup.select_one(f'#{table_id} table') or soup.find('section', id=table_id)
            if table:
                table = table.find('table')
        if not table:
            return {}
        
        headers = []
        thead = table.find('thead')
        if thead:
            for th in thead.find_all('th'):
                headers.append(th.get_text(strip=True))
        
        rows = {}
        tbody = table.find('tbody')
        if tbody:
            for tr in tbody.find_all('tr'):
                cols = [td.get_text(strip=True) for td in tr.find_all(['td', 'th'])]
                if cols and cols[0]:
                    row_name = cols[0]
                    row_vals = cols[1:]
                    rows[row_name] = [clean_num(v) for v in row_vals]
        return {"headers": headers, "rows": rows}

    quarters = parse_table('quarters')
    profit_loss = parse_table('profit-loss')
    balance_sheet = parse_table('balance-sheet')
    cash_flow = parse_table('cash-flow')
    ratios = parse_table('ratios')
    shareholding = parse_table('shareholding')

    schedules = {}
    if company_id:
        for parent_val in ['Borrowings', 'Other Assets', 'Trade Receivables']:
            time.sleep(1.2)
            sched_url = f"https://www.screener.in/api/company/{company_id}/schedules/?parent={parent_val.replace(' ', '+')}&section=balance-sheet"
            try:
                s_resp = requests.get(sched_url, headers=headers, timeout=10)
                if s_resp.status_code == 200:
                    schedules[parent_val] = s_resp.json()
            except Exception as e:
                print(f"Schedule fetch error for {sym} {parent_val}: {e}")

    verified_data[sym] = {
        "company_id": company_id,
        "top_ratios": top_ratios,
        "pros": pros,
        "cons": cons,
        "quarters": quarters,
        "profit_loss": profit_loss,
        "balance_sheet": balance_sheet,
        "cash_flow": cash_flow,
        "ratios": ratios,
        "shareholding": shareholding,
        "schedules": schedules
    }

out_path = "/home/antigravity/indian_movie_companies/vfx_investment_case/raw/screener_verified_truth.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(verified_data, f, indent=2)

print(f"Saved verified truth to {out_path}")
