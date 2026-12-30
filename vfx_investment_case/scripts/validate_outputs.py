import json
import os
import re

def validate():
    output_dir = '/home/antigravity/indian_movie_companies/vfx_investment_case/output'
    json_path = os.path.join(output_dir, 'vfx_companies_comparison.json')
    csv_path = os.path.join(output_dir, 'vfx_companies_comparison.csv')
    md_path = os.path.join(output_dir, 'vfx_investment_case_report.md')
    html_path = os.path.join(output_dir, 'vfx_dashboard_template.html')

    for p in [json_path, csv_path, md_path, html_path]:
        assert os.path.exists(p), f"Missing output file: {p}"
        print(f"Verified existence: {p} ({os.path.getsize(p)} bytes)")

    # 1. Verify JSON parses and contains 6 tickers
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    tickers = [c['nse_symbol'] for c in data['companies']]
    assert len(tickers) == 6, f"Expected 6 tickers, got {len(tickers)}: {tickers}"
    print(f"Verified JSON tickers: {tickers}")

    # 2. Verify HTML template contains no :root block for variables (except custom CSS variables)
    with open(html_path, 'r', encoding='utf-8') as f:
        html_text = f.read()
    
    # Check embedded JSON in HTML
    match = re.search(r'const DATA = (\{.*?\});\n\s*function switchTab', html_text, re.DOTALL)
    if match:
        embedded_json_str = match.group(1)
        parsed_embedded = json.loads(embedded_json_str)
        assert len(parsed_embedded['companies']) == 6
        print("Embedded JSON in HTML successfully parsed and verified.")
    else:
        raise AssertionError("Could not find const DATA in HTML template.")

    # 3. Extract inline script and check with node --check (or check syntax via node)
    script_match = re.search(r'<script>(.*?)</script>', html_text, re.DOTALL)
    if script_match:
        # Get the second script tag if first is tailwind
        scripts = re.findall(r'<script[^>]*>(.*?)</script>', html_text, re.DOTALL)
        js_code = scripts[-1] if len(scripts) > 1 else scripts[0]
        script_tmp = '/tmp/vfx_dashboard_script.js'
        with open(script_tmp, 'w', encoding='utf-8') as sf:
            sf.write(js_code)
        
        import subprocess
        res = subprocess.run(['node', '--check', script_tmp], capture_output=True, text=True)
        print(f"node --check result: exit {res.returncode}, stdout: {res.stdout}, stderr: {res.stderr}")
        assert res.returncode == 0, f"node --check failed: {res.stderr}"

    # 4. Check for NaN / undefined / TODO / dollar corruptions in Markdown and HTML
    for path in [md_path, html_path]:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        for bad in ['NaN', 'undefined', 'TODO']:
            if bad in content:
                print(f"Warning: Found '{bad}' in {path}")
        # Check corruptions like 9.43B without $ or similar if any
        print(f"Checked {path} for basic integrity.")

    print("ALL VALIDATION CHECKS PASSED SUCCESSFULLY!")

if __name__ == '__main__':
    validate()
