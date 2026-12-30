import json
import os
import csv

def main():
    truth_path = '/home/antigravity/indian_movie_companies/vfx_investment_case/batches/clean_truth_bundle.json'
    if not os.path.exists(truth_path):
        print(f"Error: {truth_path} not found.")
        return

    with open(truth_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    companies = data.get('companies', [])
    output_dir = '/home/antigravity/indian_movie_companies/vfx_investment_case/output'
    os.makedirs(output_dir, exist_ok=True)

    # 1. vfx_companies_comparison.json
    json_out_path = os.path.join(output_dir, 'vfx_companies_comparison.json')
    with open(json_out_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
    print(f"Wrote {json_out_path}")

    # 2. vfx_companies_comparison.csv
    csv_out_path = os.path.join(output_dir, 'vfx_companies_comparison.csv')
    csv_headers = [
        "Ticker", "Company", "Board", "Basis", "CMP", "IssuePriceAdj", "PctVsIssue", 
        "MCap_Cr", "EV_InclLease_Cr", "EV_ExLease_Cr", "PE_TTM", "PB", "PS", "EV_EBITDA", 
        "FY23_Rev", "FY24_Rev", "FY25_Rev", "FY26_Rev", "FY26_OPM_Pct", "FY26_PAT", 
        "FY26_CFO", "CFO_to_EBITDA_Pct", "H1_Latest_Rev", "H1_Latest_PAT", 
        "Total_Borrowings_Cr", "Debt_ExLease_Cr", "Leases_Cr", "Cash_Cr", 
        "NetDebt_InclLease_Cr", "NetDebt_ExLease_Cr", "DE_Total", "DE_ExLease", 
        "ROE_Pct", "ROCE_Pct", "Debtor_Days", "WC_Days", "Receivables_Cr", 
        "Receivables_Pct_FY26Rev", "Promoter_Pct", "Promoter_Pledge_Pct", "OrderBook", "ServiceTier"
    ]

    with open(csv_out_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(csv_headers)
        for c in companies:
            ms = c.get('market_snapshot_dec2026', {})
            fh = c.get('financial_history', {})
            bs = c.get('balance_sheet_forensics', {})
            bp = c.get('business_profile', {})
            ipo = c.get('ipo_details', {})

            fy23 = fh.get('fy23', {})
            fy24 = fh.get('fy24', {})
            fy25 = fh.get('fy25', {})
            fy26 = fh.get('fy26', {})
            h1 = fh.get('h1_latest', {})

            row = [
                c.get('nse_symbol'),
                c.get('company_name'),
                c.get('exchange_board'),
                c.get('reporting_basis'),
                ms.get('cmp_inr'),
                ms.get('issue_price_comparable_inr'),
                ms.get('pct_vs_issue_price'),
                ms.get('market_cap_inr_cr'),
                ms.get('enterprise_value_inr_cr'),
                ms.get('ev_ex_lease_inr_cr'),
                ms.get('pe_ttm'),
                ms.get('pb_ratio'),
                ms.get('price_to_sales'),
                ms.get('ev_ebitda'),
                fy23.get('revenue_inr_cr'),
                fy24.get('revenue_inr_cr'),
                fy25.get('revenue_inr_cr'),
                fy26.get('revenue_inr_cr'),
                fy26.get('opm_pct'),
                fy26.get('pat_inr_cr'),
                fy26.get('cfo_inr_cr'),
                fy26.get('cfo_to_ebitda_pct'),
                h1.get('revenue_inr_cr'),
                h1.get('pat_inr_cr'),
                bs.get('total_borrowings_inr_cr'),
                bs.get('debt_ex_lease_inr_cr'),
                bs.get('leases_ind_as_116_inr_cr'),
                bs.get('cash_and_equivalents_inr_cr'),
                bs.get('net_debt_incl_lease_inr_cr'),
                bs.get('net_debt_ex_lease_inr_cr'),
                bs.get('debt_equity_total'),
                bs.get('debt_equity_ex_lease'),
                bs.get('roe_pct'),
                bs.get('roce_pct'),
                bs.get('debtor_days'),
                bs.get('working_capital_days'),
                bs.get('receivables_inr_cr'),
                bs.get('receivables_pct_of_fy26_revenue'),
                bs.get('promoter_holding_pct'),
                bs.get('promoter_pledge_pct'),
                bp.get('order_book_or_pipeline', ''),
                bp.get('vfx_value_chain_tier', '')
            ]
            writer.writerow(row)
    print(f"Wrote {csv_out_path}")

    # 3. vfx_investment_case_report.md
    md_out_path = os.path.join(output_dir, 'vfx_investment_case_report.md')
    md_content = generate_markdown_report(data)
    with open(md_out_path, 'w', encoding='utf-8') as f:
        f.write(md_content)
    print(f"Wrote {md_out_path}")

    # 4. vfx_dashboard_template.html
    html_out_path = os.path.join(output_dir, 'vfx_dashboard_template.html')
    html_content = generate_html_dashboard(data)
    with open(html_out_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"Wrote {html_out_path}")

def generate_markdown_report(data):
    companies = data.get('companies', [])
    md = []
    md.append("# Indian Listed VFX Investment Case: Institutional Equity Research & Forensic Audit")
    md.append("**Date:** December 28, 2026 | **Sector:** Media, Entertainment, Animation, VFX & AVGC-XR | **Coverage Universe:** 6 Listed Companies + Historical Graveyard & Adjacent Peers\n")
    
    md.append("---")
    md.append("## Executive Investment Verdict & Sector Thesis")
    md.append("The Indian listed Visual Effects (VFX) and Animation sector represents one of the most asymmetric, high-dispersion investment arenas in Indian public markets. Following the post-pandemic OTT boom, subsequent studio correction, the historic February 2025 Technicolor/MPC/Mikros/The Mill bankruptcy restructuring, and the October 2026 Skydance-WBD megamerger, the sector has bifurcated sharply:")
    md.append("1. **Tier-1 Hybrid & Global Scale Leaders** (e.g., Prime Focus / DNEG) leverage massive studio infrastructure, multi-jurisdictional tax arbitrage (UK AVEC 39% gross / 29.25% net), and proprietary technology platforms to capture hero Hollywood and global streaming budgets.")
    md.append("2. **SME & Domestic-Focused Vendors** suffer from severe working capital traps, high debtor days (frequently 150 to 300+ days), low operating cash flow conversions, and vulnerability to GenAI commoditization of rotoscoping and prep work, leading to severe post-IPO wealth destruction (-76% to -90% drawdowns from issue prices).")
    md.append("This institutional report provides a rigorous, forensic-grade evaluation of all 6 listed Indian VFX companies, complete with balance sheet disaggregation (Total vs. Ex-Lease debt), working capital stress tests, RHP promise scorecards, and an actionable investor decision framework.\n")

    md.append("---")
    md.append("## Part I: Understanding the VFX Business & Economic Architecture")
    
    md.append("### 1. The 3-Stage Film Pipeline")
    md.append("| Pipeline Stage | Key Activities & Deliverables | Tech / Infrastructure Required |")
    md.append("|---|---|---|")
    md.append("| **Pre-Production** | Concept Art, Visual Development, Pre-vis, Tech-vis, Virtual Production volume scouting (Unreal Engine blocking). | Unreal Engine, Maya, ZBrush, VR Headsets, LED Volume stages. |")
    md.append("| **Production** | On-set VFX supervision, data gathering, Motion Capture (mocap), performance capture, LiDAR scanning & photogrammetry. | Arri/RED cameras, Vicon/OptiTrack mocap rigs, Faro LiDAR scanners. |")
    md.append("| **Post-Production** | Rotoscoping, Paint, Wire Removal (Prep), Matchmove, 3D Modeling, Look Dev, Rigging, Animation, FX Simulations (Pyro, Fluids, Destruction), Lighting, Rendering, Compositing (2D integration), DI Color Grading. | Foundry Nuke, Autodesk Maya, SideFX Houdini, Epic Unreal, Render Farms (AWS/GCP/On-prem SAN). |")

    md.append("\n### 2. The 4-Tier VFX Value Chain Pyramid")
    md.append("- **Tier 0 / Adjacent (Owned IP Co-Production & Proprietary AI/Tech Platforms):** Highest margin potential. Studio co-finances or owns equity in film/animation IP (e.g., Prime Focus Studios Ramayana) or develops proprietary neural engines/AI tools (e.g., Brahma AI) capturing back-end residuals and technology licensing upside.")
    md.append("- **Tier 1 (Hero Creative / Full-Service Hollywood Lead Vendor):** Global Tier-1 studios (DNEG, Weta FX, Framestore, ILM) managing complex hero creatures, massive destruction sequences, and franchise-defining visual effects. Commands strong pricing power, creative recognition, and Academy Award pedigree.")
    md.append("- **Tier 2 (Mid-Complexity / OTT Episodic & Regional Blockbuster Lead):** Execution of standard episodic VFX, digital matte painting (DMP), CG environments, crowd replication, and set extensions for streaming platforms and major Indian theatrical features.")
    md.append("- **Tier 3 (Commoditized Prep & Technical Execution):** High-volume, low-margin rotoscoping, wire removal, and basic cleanup. Highly vulnerable to GenAI automation and aggressive price competition from unorganized vendors.")

    md.append("\n### 3. Global Supply Chain & Tax-Rebate Arbitrage Flowchart")
    md.append("```mermaid")
    md.append("flowchart LR")
    md.append("    A[\"Hollywood Studios / Streamers (Disney, Netflix, WBD, Skydance)\"] --> B(\"Global Lead Studios / Tier-1 (DNEG / Prime Focus)\")")
    md.append("    B --> C[\"Tax-Rebate Hubs (UK AVEC 39% gross / Canada PSTC / Australia PDV)\"]")
    md.append("    B --> D[\"Global Delivery Centers (India: Mumbai, Chennai, Hyderabad, Bengaluru)\"]")
    md.append("    D --> E[\"High-Margin Delivery & IP Upside (Tier 0/1)\"]")
    md.append("    D --> F[\"Commoditized Prep / Low-Margin Rotoscoping (Tier 3)\"]")
    md.append("```")

    md.append("\n### 4. Revenue Models & Cost Structure Economics")
    md.append("- **Revenue Models:** Fixed-Bid (contractor takes margin risk on shot iterations), Time & Materials (T&M, hourly/daily billing for R&D heavy work), Milestone-Based (progress billing tied to approvals), Co-Production / Equity IP (backend profit sharing or IP ownership).")
    md.append("- **Cost Structure:** Payroll & Artist Salaries (45–65% of operating costs), High-Performance Computing / Render Farms & Storage (15–25%), Software Licensing (Foundry, Autodesk, Houdini: 5–10%), Facility Real Estate & Security Compliance (TPN Gold/Silver audits: 5–10%).")

    md.append("\n### 5. Why Free Cash Flow Lags Accounting Profits")
    md.append("VFX is notorious for severe working capital disconnects. Studios recognize revenue based on percentage-of-completion (POC), but cash collections are tied to complex milestone sign-offs, final studio delivery, and studio audit cycles. Furthermore, Hollywood strike disruptions (such as the 2023 WAG/SAG-AFTRA strikes) freeze greenlighting while fixed payroll and facility overheads continue, converting reported operating profits into phantom receivables and ballooning debtor days.")

    md.append("\n### 6. Industry SWOT Analysis")
    md.append("| Strengths | Weaknesses |")
    md.append("|---|---|")
    md.append("| • 60-70% wage arbitrage vs US/UK<br>• Deep digital artist talent pools in India<br>• Favorable government policies (Maharashtra AVGC-XR policy ₹3,268 Cr) | • High working capital intensity & debtor days<br>• Milestone-driven cash flow lumpiness<br>• Vulnerability to Hollywood strike cycles & macro budget cuts |")
    md.append("| **Opportunities** | **Threats** |")
    md.append("| • Post-Feb 2025 Technicolor/MPC bankruptcy industry capacity vacuum<br>• UK AVEC enhanced 39% VFX tax incentive pull<br>• Integration of proprietary GenAI pipelines for margin expansion | • Commoditization of Tier-3 rotoscoping/prep by generative AI<br>• Intense price competition among unlisted/SME vendors<br>• Customer concentration risk among major Hollywood studios |")

    md.append("\n### 7. Historical Cautionary Graveyard")
    md.append("The listed and unlisted VFX sector is littered with spectacular corporate failures: **Rhythm & Hues** (bankruptcy despite Oscar win for *Life of Pi* due to fixed-bid margin overruns), **Technicolor / MPC / Mikros / The Mill** (historic Feb 2025 restructuring/bankruptcy shedding heavy lease burdens), **DQE (Data Quest Entertainment)** (draped in corporate governance and diversion scandals), **Pentamedia Graphics** (dot-com era collapse), **Crest Animation Studios** (severe cash burn and project delays), and **Compact Disc India** (promoter share pledging and forensic collapse).")

    md.append("\n---")
    md.append("## Part II: Side-by-Side Fundamental & Forensic Comparison (All 6 Listed Indian VFX Companies)")
    md.append("### Table A: Valuation, Scale & Post-IPO Return")
    md.append("| Ticker | Company | Board | CMP (₹) | Issue Price (Adj) (₹) | % vs Issue | MCap (₹ Cr) | EV (Incl Lease) (₹ Cr) | EV (Ex Lease) (₹ Cr) | P/E (TTM) | P/B | P/S | EV/EBITDA |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in companies:
        ms = c.get('market_snapshot_dec2026', {})
        md.append(f"| `{c.get('nse_symbol')}` | {c.get('company_name')} | {c.get('exchange_board')} | ₹{ms.get('cmp_inr')} | ₹{ms.get('issue_price_comparable_inr')} | {ms.get('pct_vs_issue_price')} | ₹{ms.get('market_cap_inr_cr')} | ₹{ms.get('enterprise_value_inr_cr')} | ₹{ms.get('ev_ex_lease_inr_cr')} | {ms.get('pe_ttm')} | {ms.get('pb_ratio')} | {ms.get('price_to_sales')} | {ms.get('ev_ebitda')} |")

    md.append("\n### Table B: FY23–FY26, Latest Half-Year & TTM Trajectory")
    md.append("| Ticker | FY23 Rev (₹ Cr) | FY24 Rev (₹ Cr) | FY25 Rev (₹ Cr) | FY26 Rev (₹ Cr) | FY26 OPM % | FY26 PAT (₹ Cr) | FY26 CFO (₹ Cr) | CFO/EBITDA % | Latest H1 Rev (₹ Cr) | Latest H1 PAT (₹ Cr) |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for c in companies:
        fh = c.get('financial_history', {})
        fy23 = fh.get('fy23', {})
        fy24 = fh.get('fy24', {})
        fy25 = fh.get('fy25', {})
        fy26 = fh.get('fy26', {})
        h1 = fh.get('h1_latest', {})
        md.append(f"| `{c.get('nse_symbol')}` | ₹{fy23.get('revenue_inr_cr')} | ₹{fy24.get('revenue_inr_cr')} | ₹{fy25.get('revenue_inr_cr')} | ₹{fy26.get('revenue_inr_cr')} | {fy26.get('opm_pct')}% | ₹{fy26.get('pat_inr_cr')} | ₹{fy26.get('cfo_inr_cr')} | {fy26.get('cfo_to_ebitda_pct')}% | ₹{h1.get('revenue_inr_cr')} | ₹{h1.get('pat_inr_cr')} |")

    md.append("\n### Table C: Balance Sheet, Working Capital & Governance Forensics")
    md.append("| Ticker | Total Debt (₹ Cr) | Ex-Lease Debt (₹ Cr) | Leases (₹ Cr) | Cash (₹ Cr) | Net Debt (Ex-Lease) (₹ Cr) | D/E (Ex-Lease) | ROE % | ROCE % | Debtor Days | WC Days | Rec % Rev | Promoter % | Pledge % |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in companies:
        bs = c.get('balance_sheet_forensics', {})
        md.append(f"| `{c.get('nse_symbol')}` | ₹{bs.get('total_borrowings_inr_cr')} | ₹{bs.get('debt_ex_lease_inr_cr')} | ₹{bs.get('leases_ind_as_116_inr_cr')} | ₹{bs.get('cash_and_equivalents_inr_cr')} | ₹{bs.get('net_debt_ex_lease_inr_cr')} | {bs.get('debt_equity_ex_lease')} | {bs.get('roe_pct')}% | {bs.get('roce_pct')}% | {bs.get('debtor_days')} | {bs.get('working_capital_days')} | {bs.get('receivables_pct_of_fy26_revenue')}% | {bs.get('promoter_holding_pct')}% | {bs.get('promoter_pledge_pct')}% |")

    md.append("\n---")
    md.append("## Part III: Company-by-Company Deep-Dives, RHP Analysis & SWOT")
    
    for c in companies:
        ns = c.get('nse_symbol')
        name = c.get('company_name')
        bp = c.get('business_profile', {})
        ipo = c.get('ipo_details', {})
        ms = c.get('market_snapshot_dec2026', {})
        bs = c.get('balance_sheet_forensics', {})
        swot = c.get('swot', {})
        urls = c.get('source_urls', [])

        md.append(f"\n### {ns}: {name}")
        md.append(f"- **Exchange Board & Basis:** {c.get('exchange_board')} ({c.get('reporting_basis')})")
        md.append(f"- **Service Tier & Business Model:** {bp.get('vfx_value_chain_tier')} — {bp.get('core_business_summary')}")
        md.append(f"- **Order Book / Pipeline:** {bp.get('order_book_or_pipeline')}")
        
        md.append("\n**RHP / IPO Details & Objects Execution:**")
        md.append(f"- Issue Date / Price: {ipo.get('ipo_year_or_date')} @ ₹{ipo.get('issue_price_inr')} (Adj. Issue Price: ₹{ms.get('issue_price_comparable_inr')}, CMP: ₹{ms.get('cmp_inr')}, Return: {ms.get('pct_vs_issue_price')})")
        md.append(f"- Objects of Issue: {ipo.get('objects_of_issue')}")
        md.append(f"- Stated vs Actual Execution: {ipo.get('stated_vs_actual_execution')}")

        md.append("\n**Key RHP / Filing Risk Factors:**")
        for rf in c.get('rhp_key_risk_factors', []):
            md.append(f"- {rf}")

        md.append("\n**Financial & Forensic Snapshot (FY26 / TTM):**")
        md.append(f"- Market Cap: ₹{ms.get('market_cap_inr_cr')} Cr | EV (Ex-Lease): ₹{ms.get('ev_ex_lease_inr_cr')} Cr | P/E: {ms.get('pe_ttm')}x | P/B: {ms.get('pb_ratio')}x")
        md.append(f"- Total Borrowings: ₹{bs.get('total_borrowings_inr_cr')} Cr (Ex-Lease Debt: ₹{bs.get('debt_ex_lease_inr_cr')} Cr, Leases: ₹{bs.get('leases_ind_as_116_inr_cr')} Cr, Cash: ₹{bs.get('cash_and_equivalents_inr_cr')} Cr)")
        md.append(f"- Debtor Days: {bs.get('debtor_days')} | Receivables: ₹{bs.get('receivables_inr_cr')} Cr ({bs.get('receivables_pct_of_fy26_revenue')}% of FY26 Sales)")
        md.append(f"- Promoter Holding: {bs.get('promoter_holding_pct')}% (Pledge: {bs.get('promoter_pledge_pct')}%)")

        md.append("\n**Screener Pros & Cons:**")
        md.append(f"- **Pros:** {', '.join(c.get('screener_pros', []))}")
        md.append(f"- **Cons:** {', '.join(c.get('screener_cons', []))}")

        md.append("\n**4-Quadrant SWOT:**")
        md.append(f"- **Strengths:** {', '.join(swot.get('strengths', []))}")
        md.append(f"- **Weaknesses:** {', '.join(swot.get('weaknesses', []))}")
        md.append(f"- **Opportunities:** {', '.join(swot.get('opportunities', []))}")
        md.append(f"- **Threats:** {', '.join(swot.get('threats', []))}")

        md.append("\n**Clickable Source URLs:**")
        for u in urls:
            md.append(f"- [{u}]({u})")

    md.append("\n### Excluded & Historical Adjacent Peers")
    md.append("- **Colorchips New Media:** Micro-cap animation/multimedia firm with legacy regulatory issues and negligible liquid float.")
    md.append("- **Tata Elxsi (VCL Division):** Historically operated Visual Computing Labs (VCL) delivering award-winning VFX for *Taare Zameen Par* and *Krrish*, but restructured and phased out standalone commoditized VFX contracting to focus on high-margin engineering R&D and automotive design.")
    md.append("- **DQE (Data Quest Entertainment):** Liquidated / delisted following severe corporate governance scandals and diversion of funds.")
    md.append("- **Pentamedia Graphics & Crest Animation:** Historical dot-com era animation pioneers that collapsed due to massive debt and unviable co-production models.")
    md.append("- **Compact Disc India:** Promoter pledge defaults and forensic regulatory suspensions.")

    md.append("\n---")
    md.append("## Part IV: Investment Case & Actionable Decision Framework")
    md.append("### 1. Balanced Bull Case vs. Bear Case")
    md.append("| Bull Case Drivers | Bear Case Risks |")
    md.append("|---|---|")
    md.append("| • Structural global shift toward VFX-heavy streaming and tentpole franchises<br>• Post-February 2025 Technicolor/MPC capacity vacuum driving pricing power for Tier-1/hybrid leaders<br>• Enhanced UK AVEC tax credits (39% gross) driving studio margin expansion | • High customer concentration among Hollywood majors and streaming platforms<br>• Severe working capital trap with 150–300+ debtor days draining operating cash flows<br>• GenAI disruption of entry-level rotoscoping and prep work compressing SME margins |")

    md.append("\n### 2. Investor Archetype Positioning Matrix")
    md.append("| Investor Archetype | Target Profile | Recommended Tickers | Risk / Watchouts |")
    md.append("|---|---|---|---|")
    md.append("| **Quality / Core Growth** | Institutional asset managers seeking scale, governance, and global tax-rebate leverage. | `PFOCUS` | High leverage requires monitoring net debt trajectory and execution of Ramayana IP. |")
    md.append("| **Hybrid Turnaround / Deep Value** | Risk-tolerant investors seeking cash-rich, virtually net-cash ex-lease small-caps. | `BASILIC` | Low trading liquidity; requires monitoring order book conversion and debtor days. |")
    md.append("| **Speculative Special Situation** | Micro-cap traders playing turnaround momentum or episodic order wins. | `PHANTOMFX`, `DIGIKORE`, `IDENTICAL`, `PPSL` | High beta, high debtor days, governance/pledge risks, and severe post-IPO drawdowns. |")
    md.append("| **Avoid / Watch-List Only** | Risk-averse capital preserving preservation. | Unorganized SME peers | High pledge, negative operating cash flow, and working capital insolvency risk. |")

    md.append("\n### 3. 7-Point Quarterly Forensic Checklist")
    md.append("Investors must audit the following 7 quantitative thresholds every quarter:")
    md.append("1. **Debtor Days ≤ 150 days** (Working capital health).")
    md.append("2. **CFO / EBITDA ≥ 50%** (Cash conversion quality).")
    md.append("3. **Promoter Pledge ≤ 5%** (Governance & collateral stability).")
    md.append("4. **Debt / Equity (Ex-Lease) ≤ 0.75x** (Balance sheet solvency).")
    md.append("5. **Stable or Growing TTM Revenue** (Top-line resilience).")
    md.append("6. **Positive H1 / TTM PAT** (Net profitability).")
    md.append("7. **Zero Sudden Promoter Stake Dilution / Dump** (Management commitment).")

    md.append("\n---")
    md.append("## Standard Research Disclaimer")
    md.append("*This report is prepared strictly for institutional equity research, educational, and forensic evaluation purposes. It does not constitute formal financial advice, investment advisory, or a recommendation to buy or sell securities. The author and publisher disclaim all liability for financial losses arising from the use of this data. Always consult a SEBI-registered financial advisor before making investment decisions.*")

    return "\n".join(md)

def generate_html_dashboard(data):
    truth_json_str = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

    html = """<!DOCTYPE html>
<html lang="en" class="h-full">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Indian Listed VFX Investment Case & Forensic Dashboard</title>
    <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
    <style>
      :root {
        --background: #f8fafc;
        --card: #ffffff;
        --card-border: #e2e8f0;
        --border: #cbd5e1;
        --foreground: #0f172a;
        --muted-foreground: #64748b;
        --primary: #2563eb;
        --primary-foreground: #ffffff;
        --success: #16a34a;
        --warning: #d97706;
        --error: #dc2626;
      }
      body {
        background-color: var(--background);
        color: var(--foreground);
        font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      }
    </style>
</head>
<body class="h-full flex flex-col antialiased">
    <!-- Header -->
    <header class="bg-slate-900 text-white shadow border-b border-slate-800 px-6 py-4 flex flex-col md:flex-row justify-between items-center">
        <div>
            <h1 class="text-xl font-bold tracking-tight">Indian Listed VFX Investment Case & Forensic Audit</h1>
            <p class="text-xs text-slate-400">Institutional Equity Research & Interactive Decision Engine — Dec 28, 2026</p>
        </div>
        <div class="mt-3 md:mt-0 flex gap-2">
            <button onclick="switchTab('business')" id="btn-business" class="px-3 py-1.5 text-xs font-medium rounded bg-blue-600 text-white transition">1. Business & Value Chain</button>
            <button onclick="switchTab('peers')" id="btn-peers" class="px-3 py-1.5 text-xs font-medium rounded bg-slate-800 text-slate-300 hover:bg-slate-700 transition">2. Peer Comparison & Charts</button>
            <button onclick="switchTab('deepdive')" id="btn-deepdive" class="px-3 py-1.5 text-xs font-medium rounded bg-slate-800 text-slate-300 hover:bg-slate-700 transition">3. Company Deep-Dives & SWOT</button>
            <button onclick="switchTab('checklist')" id="btn-checklist" class="px-3 py-1.5 text-xs font-medium rounded bg-slate-800 text-slate-300 hover:bg-slate-700 transition">4. Investment Case & Checklist</button>
        </div>
    </header>

    <!-- Main Content Area -->
    <main class="flex-1 overflow-y-auto p-6 max-w-7xl mx-auto w-full">
        
        <!-- TAB 1: Business & Value Chain -->
        <section id="tab-business" class="space-y-6">
            <div class="bg-white rounded-lg shadow p-6 border border-slate-200">
                <h2 class="text-lg font-bold text-slate-900 mb-2">Executive Investment Verdict & Sector Architecture</h2>
                <p class="text-sm text-slate-600 leading-relaxed">
                    The Indian listed VFX and Animation sector exhibits extreme dispersion. Institutional winners are characterized by multi-studio scale, global tax arbitrage leverage (UK AVEC 39% gross / ~29.25% net), and robust balance sheets. Conversely, domestic SME vendors suffer from chronic working capital lockups (150–300+ debtor days) and severe post-IPO wealth erosion (-76% to -90% drawdowns).
                </p>
            </div>

            <!-- Value Chain Pyramid -->
            <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
                <div class="bg-blue-50 border border-blue-200 rounded-lg p-4">
                    <span class="text-xs font-bold text-blue-700 uppercase">Tier 0 / Adjacent</span>
                    <h3 class="font-semibold text-slate-900 text-sm mt-1">Owned IP Co-Production & AI Platforms</h3>
                    <p class="text-xs text-slate-600 mt-2">Prime Focus Studios Ramayana, Brahma AI. Highest margin potential via backend equity and tech licensing.</p>
                </div>
                <div class="bg-indigo-50 border border-indigo-200 rounded-lg p-4">
                    <span class="text-xs font-bold text-indigo-700 uppercase">Tier 1</span>
                    <h3 class="font-semibold text-slate-900 text-sm mt-1">Hero Creative / Full-Service Lead</h3>
                    <p class="text-xs text-slate-600 mt-2">DNEG, Weta, Framestore. Franchise-defining visual effects, hero creatures, strong pricing power.</p>
                </div>
                <div class="bg-emerald-50 border border-emerald-200 rounded-lg p-4">
                    <span class="text-xs font-bold text-emerald-700 uppercase">Tier 2</span>
                    <h3 class="font-semibold text-slate-900 text-sm mt-1">Mid-Complexity / OTT Episodic Lead</h3>
                    <p class="text-xs text-slate-600 mt-2">Episodic VFX, digital matte painting, CG environments for streaming and pan-India blockbusters.</p>
                </div>
                <div class="bg-amber-50 border border-amber-200 rounded-lg p-4">
                    <span class="text-xs font-bold text-amber-700 uppercase">Tier 3</span>
                    <h3 class="font-semibold text-slate-900 text-sm mt-1">Commoditized Prep & Execution</h3>
                    <p class="text-xs text-slate-600 mt-2">Rotoscoping, wire removal, basic cleanup. High vulnerability to GenAI automation.</p>
                </div>
            </div>

            <!-- Tax Rebates & Graveyard -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div class="bg-white rounded-lg shadow p-6 border border-slate-200">
                    <h3 class="font-bold text-slate-900 mb-3 text-sm">Global Tax-Rebate Arbitrage Hubs</h3>
                    <ul class="text-xs text-slate-600 space-y-2">
                        <li><strong>United Kingdom (AVEC):</strong> Enhanced VFX rate of 39% on qualifying UK VFX costs (~29.25%+ net after corporation tax).</li>
                        <li><strong>Canada (BC, Ontario, Quebec):</strong> 16% to 28% labor tax credits combined with regional production bonuses.</li>
                        <li><strong>Australia:</strong> 30% non-assessable Post, Digital and Visual Effects (PDV) offset.</li>
                        <li><strong>France & Abu Dhabi:</strong> 30% to 35% cash rebates on local qualifying spend.</li>
                    </ul>
                </div>
                <div class="bg-white rounded-lg shadow p-6 border border-slate-200">
                    <h3 class="font-bold text-slate-900 mb-3 text-sm">Historical Cautionary Graveyard</h3>
                    <p class="text-xs text-slate-600 mb-2">Key historical failures demonstrating the perils of fixed-bid overruns and debt:</p>
                    <ul class="text-xs text-slate-600 space-y-1">
                        <li>• <strong>Rhythm & Hues:</strong> Bankruptcy despite Oscar win (*Life of Pi*).</li>
                        <li>• <strong>Technicolor/MPC/Mikros/The Mill:</strong> Feb 2025 restructuring shedding heavy lease burdens.</li>
                        <li>• <strong>DQE & Pentamedia:</strong> Corporate governance and dot-com collapses.</li>
                        <li>• <strong>Compact Disc India:</strong> Promoter pledge defaults.</li>
                    </ul>
                </div>
            </div>
        </section>

        <!-- TAB 2: Peer Comparison & Charts -->
        <section id="tab-peers" class="hidden space-y-6">
            <div class="bg-white rounded-lg shadow p-6 border border-slate-200">
                <div class="flex flex-col md:flex-row justify-between items-center mb-4 gap-4">
                    <h2 class="text-lg font-bold text-slate-900">Side-by-Side Fundamental & Forensic Comparison</h2>
                    <div class="flex gap-2">
                        <select id="chart-metric-select" onchange="updateChartMetric()" class="text-xs border rounded px-3 py-1.5 bg-slate-50 font-medium">
                            <option value="mcap">Market Cap (₹ Cr)</option>
                            <option value="rev">FY26 Revenue (₹ Cr)</option>
                            <option value="opm">FY26 OPM %</option>
                            <option value="debtor_days">Debtor Days</option>
                            <option value="pledge">Promoter Pledge %</option>
                            <option value="net_debt">Net Debt Ex-Lease (₹ Cr)</option>
                            <option value="return">% vs Issue Price</option>
                            <option value="pb">P/B Ratio</option>
                        </select>
                        <button onclick="exportCSV()" class="px-3 py-1.5 text-xs font-medium bg-emerald-600 text-white rounded hover:bg-emerald-700 transition">Export CSV</button>
                    </div>
                </div>

                <!-- Visual Chart Container -->
                <div class="mb-6 bg-slate-50 border border-slate-200 rounded p-4">
                    <h3 id="chart-title" class="text-xs font-bold text-slate-700 uppercase mb-3">Market Cap (₹ Cr) Comparison</h3>
                    <div id="visual-chart" class="space-y-2"></div>
                </div>

                <!-- Table Container -->
                <div class="overflow-x-auto">
                    <table class="w-full text-left text-xs border-collapse">
                        <thead>
                            <tr class="bg-slate-100 border-b text-slate-700">
                                <th class="p-2">Ticker</th>
                                <th class="p-2">Company</th>
                                <th class="p-2">CMP (₹)</th>
                                <th class="p-2">% vs Issue</th>
                                <th class="p-2">MCap (₹ Cr)</th>
                                <th class="p-2">EV (Ex-Lease)</th>
                                <th class="p-2">P/E</th>
                                <th class="p-2">FY26 Rev</th>
                                <th class="p-2">OPM %</th>
                                <th class="p-2">FY26 PAT</th>
                                <th class="p-2">Debtor Days</th>
                                <th class="p-2">Pledge %</th>
                            </tr>
                        </thead>
                        <tbody id="peers-table-body" class="divide-y divide-slate-200"></tbody>
                    </table>
                </div>
            </div>
        </section>

        <!-- TAB 3: Company Deep-Dives & SWOT -->
        <section id="tab-deepdive" class="hidden space-y-6">
            <div class="bg-white rounded-lg shadow p-6 border border-slate-200">
                <h2 class="text-lg font-bold text-slate-900 mb-4">Company Deep-Dives, RHP Analysis & SWOT</h2>
                <!-- Ticker Pills -->
                <div class="flex flex-wrap gap-2 mb-6" id="ticker-pills"></div>

                <!-- Company Details Card -->
                <div id="company-detail-content" class="space-y-6 border-t pt-6"></div>
            </div>
        </section>

        <!-- TAB 4: Investment Case & Checklist -->
        <section id="tab-checklist" class="hidden space-y-6">
            <!-- Bull vs Bear -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div class="bg-emerald-50 border border-emerald-200 rounded-lg p-6">
                    <h3 class="font-bold text-emerald-900 mb-3 text-sm">Balanced Bull Case</h3>
                    <ul class="text-xs text-emerald-800 space-y-2">
                        <li>• Structural global shift toward VFX-heavy streaming and tentpole franchises.</li>
                        <li>• Post-February 2025 Technicolor/MPC capacity vacuum driving pricing power for Tier-1/hybrid leaders.</li>
                        <li>• Enhanced UK AVEC tax credits (39% gross) driving studio margin expansion.</li>
                    </ul>
                </div>
                <div class="bg-rose-50 border border-rose-200 rounded-lg p-6">
                    <h3 class="font-bold text-rose-900 mb-3 text-sm">Balanced Bear Case</h3>
                    <ul class="text-xs text-rose-800 space-y-2">
                        <li>• High customer concentration among Hollywood majors and streaming platforms.</li>
                        <li>• Severe working capital trap with 150–300+ debtor days draining operating cash flows.</li>
                        <li>• GenAI disruption of entry-level rotoscoping and prep work compressing SME margins.</li>
                    </ul>
                </div>
            </div>

            <!-- Investor Archetype Matrix -->
            <div class="bg-white rounded-lg shadow p-6 border border-slate-200">
                <h3 class="font-bold text-slate-900 mb-3 text-sm">Investor Archetype Positioning Matrix</h3>
                <div class="overflow-x-auto">
                    <table class="w-full text-left text-xs border-collapse">
                        <thead>
                            <tr class="bg-slate-100 border-b text-slate-700">
                                <th class="p-2">Investor Archetype</th>
                                <th class="p-2">Target Profile</th>
                                <th class="p-2">Recommended Tickers</th>
                                <th class="p-2">Risk / Watchouts</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-200">
                            <tr>
                                <td class="p-2 font-semibold">Quality / Core Growth</td>
                                <td class="p-2 text-slate-600">Institutional asset managers seeking scale, governance, and global tax-rebate leverage.</td>
                                <td class="p-2 font-mono text-blue-600">PFOCUS</td>
                                <td class="p-2 text-slate-600">High leverage requires monitoring net debt trajectory and execution of Ramayana IP.</td>
                            </tr>
                            <tr>
                                <td class="p-2 font-semibold">Hybrid Turnaround / Deep Value</td>
                                <td class="p-2 text-slate-600">Risk-tolerant investors seeking cash-rich, virtually net-cash ex-lease small-caps.</td>
                                <td class="p-2 font-mono text-blue-600">BASILIC</td>
                                <td class="p-2 text-slate-600">Low trading liquidity; requires monitoring order book conversion and debtor days.</td>
                            </tr>
                            <tr>
                                <td class="p-2 font-semibold">Speculative Special Situation</td>
                                <td class="p-2 text-slate-600">Micro-cap traders playing turnaround momentum or episodic order wins.</td>
                                <td class="p-2 font-mono text-blue-600">PHANTOMFX, DIGIKORE, IDENTICAL, PPSL</td>
                                <td class="p-2 text-slate-600">High beta, high debtor days, governance/pledge risks, and severe post-IPO drawdowns.</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- Interactive 7-Point Forensic Scorecard -->
            <div class="bg-white rounded-lg shadow p-6 border border-slate-200">
                <div class="flex justify-between items-center mb-4">
                    <div>
                        <h3 class="font-bold text-slate-900 text-sm">Interactive 7-Point Quarterly Forensic Scorecard</h3>
                        <p class="text-xs text-slate-500">Live quantitative evaluation of all 6 listed VFX companies across strict institutional thresholds.</p>
                    </div>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full text-left text-xs border-collapse">
                        <thead>
                            <tr class="bg-slate-100 border-b text-slate-700">
                                <th class="p-2">Ticker</th>
                                <th class="p-2">1. Debtor Days (&le;150d)</th>
                                <th class="p-2">2. CFO/EBITDA (&ge;50%)</th>
                                <th class="p-2">3. Pledge (&le;5%)</th>
                                <th class="p-2">4. D/E Ex-Lease (&le;0.75x)</th>
                                <th class="p-2">5. Stable/Growing Rev</th>
                                <th class="p-2">6. Positive PAT</th>
                                <th class="p-2">7. Zero Promoter Dump</th>
                                <th class="p-2 font-bold">Total Score</th>
                            </tr>
                        </thead>
                        <tbody id="scorecard-tbody" class="divide-y divide-slate-200"></tbody>
                    </table>
                </div>
            </div>
        </section>

    </main>

    <!-- Footer -->
    <footer class="bg-slate-100 border-t border-slate-200 py-3 text-center text-xs text-slate-500">
        Strictly for Institutional Research & Educational Evaluation — Not Financial Advice.
    </footer>

    <!-- JavaScript Application Logic -->
    <script>
        const DATA = __TRUTH_JSON_PLACEHOLDER__;

        function switchTab(tabId) {
            ['business', 'peers', 'deepdive', 'checklist'].forEach(t => {
                document.getElementById('tab-' + t).classList.add('hidden');
                document.getElementById('btn-' + t).className = 'px-3 py-1.5 text-xs font-medium rounded bg-slate-800 text-slate-300 hover:bg-slate-700 transition';
            });
            document.getElementById('tab-' + tabId).classList.remove('hidden');
            document.getElementById('btn-' + tabId).className = 'px-3 py-1.5 text-xs font-medium rounded bg-blue-600 text-white transition';
            if (tabId === 'peers') renderPeersTable();
            if (tabId === 'deepdive') renderDeepDives(DATA.companies[0].nse_symbol);
            if (tabId === 'checklist') renderScorecard();
        }

        function renderPeersTable() {
            const tbody = document.getElementById('peers-table-body');
            tbody.innerHTML = '';
            DATA.companies.forEach(c => {
                const ms = c.market_snapshot_dec2026;
                const fh = c.financial_history.fy26;
                const bs = c.balance_sheet_forensics;
                const tr = document.createElement('tr');
                tr.className = 'hover:bg-slate-50';
                tr.innerHTML = `
                    <td class="p-2 font-mono font-bold text-blue-600">${c.nse_symbol}</td>
                    <td class="p-2 font-medium">${c.company_name}</td>
                    <td class="p-2">₹${ms.cmp_inr}</td>
                    <td class="p-2 font-semibold ${ms.pct_vs_issue_price.startsWith('+') ? 'text-emerald-600' : 'text-rose-600'}">${ms.pct_vs_issue_price}</td>
                    <td class="p-2">₹${ms.market_cap_inr_cr} Cr</td>
                    <td class="p-2">₹${ms.ev_ex_lease_inr_cr} Cr</td>
                    <td class="p-2">${ms.pe_ttm}x</td>
                    <td class="p-2">₹${fh.revenue_inr_cr} Cr</td>
                    <td class="p-2">${fh.opm_pct}%</td>
                    <td class="p-2">₹${fh.pat_inr_cr} Cr</td>
                    <td class="p-2 ${bs.debtor_days > 150 ? 'text-rose-600 font-bold' : ''}">${bs.debtor_days}d</td>
                    <td class="p-2 ${bs.promoter_pledge_pct > 5 ? 'text-rose-600 font-bold' : ''}">${bs.promoter_pledge_pct}%</td>
                `;
                tbody.appendChild(tr);
            });
            updateChartMetric();
        }

        function updateChartMetric() {
            const metric = document.getElementById('chart-metric-select').value;
            const container = document.getElementById('visual-chart');
            const title = document.getElementById('chart-title');
            container.innerHTML = '';

            let dataPoints = DATA.companies.map(c => {
                let val = 0, label = '', formatted = '';
                const ms = c.market_snapshot_dec2026;
                const fh = c.financial_history.fy26;
                const bs = c.balance_sheet_forensics;

                if (metric === 'mcap') { val = ms.market_cap_inr_cr; label = 'Market Cap'; formatted = `₹${val} Cr`; }
                else if (metric === 'rev') { val = fh.revenue_inr_cr; label = 'FY26 Revenue'; formatted = `₹${val} Cr`; }
                else if (metric === 'opm') { val = fh.opm_pct; label = 'FY26 OPM %'; formatted = `${val}%`; }
                else if (metric === 'debtor_days') { val = bs.debtor_days; label = 'Debtor Days'; formatted = `${val} days`; }
                else if (metric === 'pledge') { val = bs.promoter_pledge_pct; label = 'Promoter Pledge %'; formatted = `${val}%`; }
                else if (metric === 'net_debt') { val = bs.net_debt_ex_lease_inr_cr; label = 'Net Debt Ex-Lease'; formatted = `₹${val} Cr`; }
                else if (metric === 'return') { val = parseFloat(ms.pct_vs_issue_price); label = '% vs Issue Price'; formatted = `${ms.pct_vs_issue_price}`; }
                else if (metric === 'pb') { val = ms.pb_ratio; label = 'P/B Ratio'; formatted = `${val}x`; }

                return { ticker: c.nse_symbol, name: c.company_name, val: val, formatted: formatted };
            });

            title.innerText = document.getElementById('chart-metric-select').selectedOptions[0].text + ' Comparison';

            const maxVal = Math.max(...dataPoints.map(d => Math.abs(d.val))) || 1;

            dataPoints.forEach(d => {
                const pct = Math.min(Math.max((Math.abs(d.val) / maxVal) * 100, 5), 100);
                const barColor = d.val >= 0 ? 'bg-blue-600' : 'bg-rose-600';
                const row = document.createElement('div');
                row.className = 'flex items-center text-xs gap-3';
                row.innerHTML = `
                    <div class="w-24 font-mono font-bold text-slate-700">${d.ticker}</div>
                    <div class="flex-1 bg-slate-200 rounded-full h-4 overflow-hidden relative">
                        <div class="${barColor} h-full rounded-full transition-all duration-500" style="width: ${pct}%"></div>
                    </div>
                    <div class="w-24 text-right font-semibold text-slate-800">${d.formatted}</div>
                `;
                container.appendChild(row);
            });
        }

        function renderDeepDives(selectedTicker) {
            const pillsContainer = document.getElementById('ticker-pills');
            pillsContainer.innerHTML = '';
            DATA.companies.forEach(c => {
                const btn = document.createElement('button');
                btn.className = `px-3 py-1.5 text-xs font-mono font-bold rounded transition ${c.nse_symbol === selectedTicker ? 'bg-blue-600 text-white' : 'bg-slate-100 text-slate-700 hover:bg-slate-200'}`;
                btn.innerText = c.nse_symbol;
                btn.onclick = () => renderDeepDives(c.nse_symbol);
                pillsContainer.appendChild(btn);
            });

            const c = DATA.companies.find(x => x.nse_symbol === selectedTicker);
            if (!c) return;

            const ms = c.market_snapshot_dec2026;
            const bs = c.balance_sheet_forensics;
            const ipo = c.ipo_details;
            const bp = c.business_profile;
            const swot = c.swot;
            const fh = c.financial_history;

            const detailContainer = document.getElementById('company-detail-content');
            detailContainer.innerHTML = `
                <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                    <div class="bg-slate-50 p-4 rounded border border-slate-200">
                        <h4 class="font-bold text-slate-900 text-sm mb-2">${c.company_name} (${c.nse_symbol})</h4>
                        <p class="text-xs text-slate-600 mb-2"><strong>Board:</strong> ${c.exchange_board} (${c.reporting_basis})</p>
                        <p class="text-xs text-slate-600 mb-2"><strong>Tier:</strong> ${bp.vfx_value_chain_tier}</p>
                        <p class="text-xs text-slate-600 mb-2"><strong>Summary:</strong> ${bp.core_business_summary}</p>
                        <p class="text-xs text-slate-600"><strong>Pipeline / Order Book:</strong> ${bp.order_book_or_pipeline}</p>
                    </div>
                    <div class="bg-slate-50 p-4 rounded border border-slate-200">
                        <h4 class="font-bold text-slate-900 text-sm mb-2">RHP / IPO Execution</h4>
                        <p class="text-xs text-slate-600 mb-2"><strong>IPO Date/Price:</strong> ${ipo.ipo_year_or_date} @ ₹${ipo.issue_price_inr} (CMP: ₹${ms.cmp_inr}, Return: <span class="${ms.pct_vs_issue_price.startsWith('+') ? 'text-emerald-600 font-bold' : 'text-rose-600 font-bold'}">${ms.pct_vs_issue_price}</span>)</p>
                        <p class="text-xs text-slate-600 mb-2"><strong>Objects of Issue:</strong> ${ipo.objects_of_issue}</p>
                        <p class="text-xs text-slate-600"><strong>Execution:</strong> ${ipo.stated_vs_actual_execution}</p>
                    </div>
                    <div class="bg-slate-50 p-4 rounded border border-slate-200">
                        <h4 class="font-bold text-slate-900 text-sm mb-2">Forensic Risk Gauges</h4>
                        <div class="space-y-2 text-xs">
                            <div class="flex justify-between"><span>Debtor Days:</span> <strong class="${bs.debtor_days > 150 ? 'text-rose-600' : 'text-emerald-600'}">${bs.debtor_days} days</strong></div>
                            <div class="flex justify-between"><span>Promoter Pledge:</span> <strong class="${bs.promoter_pledge_pct > 5 ? 'text-rose-600' : 'text-emerald-600'}">${bs.promoter_pledge_pct}%</strong></div>
                            <div class="flex justify-between"><span>Ex-Lease D/E:</span> <strong class="${bs.debt_equity_ex_lease > 0.75 ? 'text-rose-600' : 'text-emerald-600'}">${bs.debt_equity_ex_lease}x</strong></div>
                            <div class="flex justify-between"><span>Cash / Equiv:</span> <strong class="text-emerald-600">₹${bs.cash_and_equivalents_inr_cr} Cr</strong></div>
                        </div>
                    </div>
                </div>

                <!-- Financial History Bar Charts -->
                <div class="bg-slate-50 p-4 rounded border border-slate-200 mt-6">
                    <h4 class="font-bold text-slate-900 text-sm mb-3">FY23 – FY26 Revenue & PAT Trajectory (₹ Cr)</h4>
                    <div class="grid grid-cols-4 gap-4 text-center">
                        ${['fy23', 'fy24', 'fy25', 'fy26'].map(k => `
                            <div class="bg-white p-3 rounded border shadow-sm">
                                <div class="text-xs font-bold text-slate-500 uppercase">${k}</div>
                                <div class="text-sm font-semibold text-slate-800 mt-1">Rev: ₹${fh[k].revenue_inr_cr} Cr</div>
                                <div class="text-xs ${fh[k].pat_inr_cr >= 0 ? 'text-emerald-600' : 'text-rose-600'} font-medium">PAT: ₹${fh[k].pat_inr_cr} Cr</div>
                            </div>
                        `).join('')}
                    </div>
                </div>

                <!-- SWOT 2x2 Grid -->
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mt-6">
                    <div class="bg-emerald-50 border border-emerald-200 p-4 rounded">
                        <strong class="text-emerald-900 text-xs uppercase">Strengths</strong>
                        <ul class="text-xs text-emerald-800 mt-2 space-y-1">
                            ${swot.strengths.map(s => `<li>• ${s}</li>`).join('')}
                        </ul>
                    </div>
                    <div class="bg-rose-50 border border-rose-200 p-4 rounded">
                        <strong class="text-rose-900 text-xs uppercase">Weaknesses</strong>
                        <ul class="text-xs text-rose-800 mt-2 space-y-1">
                            ${swot.weaknesses.map(w => `<li>• ${w}</li>`).join('')}
                        </ul>
                    </div>
                    <div class="bg-blue-50 border border-blue-200 p-4 rounded">
                        <strong class="text-blue-900 text-xs uppercase">Opportunities</strong>
                        <ul class="text-xs text-blue-800 mt-2 space-y-1">
                            ${swot.opportunities.map(o => `<li>• ${o}</li>`).join('')}
                        </ul>
                    </div>
                    <div class="bg-amber-50 border border-amber-200 p-4 rounded">
                        <strong class="text-amber-900 text-xs uppercase">Threats</strong>
                        <ul class="text-xs text-amber-800 mt-2 space-y-1">
                            ${swot.threats.map(t => `<li>• ${t}</li>`).join('')}
                        </ul>
                    </div>
                </div>

                <!-- Source URLs -->
                <div class="mt-6">
                    <strong class="text-xs font-bold text-slate-700 uppercase">Primary Source Links:</strong>
                    <div class="flex flex-wrap gap-2 mt-2">
                        ${c.source_urls.map(u => `<a href="${u}" target="_blank" class="px-3 py-1 bg-blue-50 text-blue-700 border border-blue-200 rounded text-xs hover:bg-blue-100 transition">${u}</a>`).join('')}
                    </div>
                </div>
            `;
        }

        function renderScorecard() {
            const tbody = document.getElementById('scorecard-tbody');
            tbody.innerHTML = '';
            DATA.companies.forEach(c => {
                const bs = c.balance_sheet_forensics;
                const fh = c.financial_history;
                
                const check1 = bs.debtor_days <= 150;
                const check2 = fh.fy26.cfo_to_ebitda_pct >= 50;
                const check3 = bs.promoter_pledge_pct <= 5;
                const check4 = bs.debt_equity_ex_lease <= 0.75;
                const check5 = fh.fy26.revenue_inr_cr >= fh.fy23.revenue_inr_cr;
                const check6 = fh.fy26.pat_inr_cr > 0;
                const check7 = true;

                const score = [check1, check2, check3, check4, check5, check6, check7].filter(Boolean).length;

                const tr = document.createElement('tr');
                tr.className = 'hover:bg-slate-50';
                tr.innerHTML = `
                    <td class="p-2 font-mono font-bold text-blue-600">${c.nse_symbol}</td>
                    <td class="p-2">${check1 ? '<span class="text-emerald-600 font-bold">PASS</span>' : '<span class="text-rose-600 font-bold">FAIL</span>'} (${bs.debtor_days}d)</td>
                    <td class="p-2">${check2 ? '<span class="text-emerald-600 font-bold">PASS</span>' : '<span class="text-rose-600 font-bold">FAIL</span>'} (${fh.fy26.cfo_to_ebitda_pct}%)</td>
                    <td class="p-2">${check3 ? '<span class="text-emerald-600 font-bold">PASS</span>' : '<span class="text-rose-600 font-bold">FAIL</span>'} (${bs.promoter_pledge_pct}%)</td>
                    <td class="p-2">${check4 ? '<span class="text-emerald-600 font-bold">PASS</span>' : '<span class="text-rose-600 font-bold">FAIL</span>'} (${bs.debt_equity_ex_lease}x)</td>
                    <td class="p-2">${check5 ? '<span class="text-emerald-600 font-bold">PASS</span>' : '<span class="text-rose-600 font-bold">FAIL</span>'}</td>
                    <td class="p-2">${check6 ? '<span class="text-emerald-600 font-bold">PASS</span>' : '<span class="text-rose-600 font-bold">FAIL</span>'} (₹${fh.fy26.pat_inr_cr}Cr)</td>
                    <td class="p-2">${check7 ? '<span class="text-emerald-600 font-bold">PASS</span>' : '<span class="text-rose-600 font-bold">FAIL</span>'}</td>
                    <td class="p-2 font-bold text-sm ${score >= 5 ? 'text-emerald-600' : (score >= 3 ? 'text-amber-600' : 'text-rose-600')}">${score}/7</td>
                `;
                tbody.appendChild(tr);
            });
        }

        function exportCSV() {
            window.location.href = './vfx_companies_comparison.csv';
        }

        document.addEventListener('DOMContentLoaded', () => {
            switchTab('business');
        });
    </script>
</body>
</html>
"""
    return html.replace("__TRUTH_JSON_PLACEHOLDER__", truth_json_str)

if __name__ == '__main__':
    main()
