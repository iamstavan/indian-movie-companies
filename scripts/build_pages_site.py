#!/usr/bin/env python3
"""Build a fully standalone GitHub Pages index.html from master JSON (zero external CDN deps)."""

import json
import os
import re
import subprocess
import tempfile

BASE_DIR = "/home/antigravity/indian_movie_companies"
MASTER_JSON = os.path.join(BASE_DIR, "output", "indian_movie_companies_master.json")
OUT_HTML = os.path.join(BASE_DIR, "index.html")
NOJEKYLL = os.path.join(BASE_DIR, ".nojekyll")

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Indian Movie-Business Companies Explorer</title>
  <meta name="description" content="Interactive directory of 918 verified listed and unlisted Indian movie-business companies across production, distribution, exhibition, animation/VFX, music rights, post-production, and foreign subsidiaries (Dec 2026)." />
  <style>
    :root {
      --bg: #f6f7f9;
      --card: #ffffff;
      --card-subtle: #f1f3f6;
      --border: #e2e6ec;
      --border-soft: #edf0f4;
      --fg: #111827;
      --muted: #5b6472;
      --placeholder: #8a94a6;
      --primary: #1d4ed8;
      --primary-fg: #ffffff;
      --link: #1d4ed8;
      --success: #0f766e;
      --warning: #b45309;
      --error: #b91c1c;
      --chart-1: #0f766e;
      --chart-2: #0369a1;
      --chart-3: #b45309;
      --chart-4: #6d28d9;
      --chart-5: #475569;
      --chart-6: #be123c;
      --shadow: 0 1px 3px rgba(16, 24, 40, 0.06);
      --drawer-shadow: -8px 0 32px rgba(16, 24, 40, 0.16);
      --backdrop: rgba(15, 23, 42, 0.42);
    }

    @media (prefers-color-scheme: dark) {
      :root:not([data-theme="light"]) {
        --bg: #0b0f17;
        --card: #121826;
        --card-subtle: #182033;
        --border: #273248;
        --border-soft: #1d2638;
        --fg: #e5e9f0;
        --muted: #98a2b3;
        --placeholder: #667085;
        --primary: #3b82f6;
        --primary-fg: #ffffff;
        --link: #60a5fa;
        --success: #34d399;
        --warning: #fbbf24;
        --error: #f87171;
        --chart-1: #34d399;
        --chart-2: #38bdf8;
        --chart-3: #fbbf24;
        --chart-4: #a78bfa;
        --chart-5: #94a3b8;
        --chart-6: #fb7185;
        --shadow: 0 1px 3px rgba(0, 0, 0, 0.35);
        --drawer-shadow: -8px 0 32px rgba(0, 0, 0, 0.55);
        --backdrop: rgba(2, 6, 23, 0.65);
      }
    }

    :root[data-theme="dark"] {
      --bg: #0b0f17;
      --card: #121826;
      --card-subtle: #182033;
      --border: #273248;
      --border-soft: #1d2638;
      --fg: #e5e9f0;
      --muted: #98a2b3;
      --placeholder: #667085;
      --primary: #3b82f6;
      --primary-fg: #ffffff;
      --link: #60a5fa;
      --success: #34d399;
      --warning: #fbbf24;
      --error: #f87171;
      --chart-1: #34d399;
      --chart-2: #38bdf8;
      --chart-3: #fbbf24;
      --chart-4: #a78bfa;
      --chart-5: #94a3b8;
      --chart-6: #fb7185;
      --shadow: 0 1px 3px rgba(0, 0, 0, 0.35);
      --drawer-shadow: -8px 0 32px rgba(0, 0, 0, 0.55);
      --backdrop: rgba(2, 6, 23, 0.65);
    }

    *, *::before, *::after { box-sizing: border-box; }
    html, body { margin: 0; padding: 0; background: var(--bg); color: var(--fg); }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, "Helvetica Neue", Arial, sans-serif;
      font-size: 14px;
      line-height: 1.45;
      -webkit-font-smoothing: antialiased;
    }
    a { color: var(--link); text-decoration: none; }
    a:hover { text-decoration: underline; }
    button, input, select { font-family: inherit; }

    .container { max-width: 1440px; margin: 0 auto; padding: 20px 20px 40px; display: flex; flex-direction: column; gap: 18px; }
    .header { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 14px; padding-bottom: 16px; border-bottom: 1px solid var(--border); }
    .header-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 12px; color: var(--muted); }
    .pill { display: inline-flex; align-items: center; padding: 2px 8px; border-radius: 999px; background: var(--card); border: 1px solid var(--border); font-weight: 500; font-size: 12px; }
    .header h1 { margin: 6px 0 4px; font-size: 24px; font-weight: 700; letter-spacing: -0.02em; line-height: 1.2; }
    .header p { margin: 0; font-size: 13px; color: var(--muted); max-width: 780px; }
    .actions { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }

    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      padding: 8px 13px; border-radius: 8px; font-size: 12px; font-weight: 600;
      border: 1px solid var(--border); background: var(--card); color: var(--fg);
      cursor: pointer; transition: opacity 0.15s ease, background 0.15s ease; text-decoration: none;
    }
    .btn:hover { opacity: 0.88; text-decoration: none; }
    .btn-primary { background: var(--primary); border-color: var(--primary); color: var(--primary-fg); }
    .btn:disabled { opacity: 0.4; cursor: not-allowed; }
    .btn-sm { padding: 5px 10px; }

    .kpi-grid { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 12px; }
    @media (max-width: 1120px) { .kpi-grid { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
    @media (max-width: 640px) { .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    .kpi-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 12px 14px; box-shadow: var(--shadow); min-width: 0; }
    .kpi-label { font-size: 12px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .kpi-val { font-size: 20px; font-weight: 700; font-variant-numeric: tabular-nums; margin-top: 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .kpi-sub { font-size: 12px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

    .tabs { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 2px; white-space: nowrap; }
    .tab-btn {
      padding: 7px 13px; border-radius: 8px; font-size: 12px; font-weight: 600;
      border: 1px solid var(--border); background: var(--card); color: var(--fg);
      cursor: pointer; transition: opacity 0.15s ease;
    }
    .tab-btn:hover { opacity: 0.85; }
    .tab-btn.active { background: var(--primary); border-color: var(--primary); color: var(--primary-fg); }

    .card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; box-shadow: var(--shadow); }
    .filters-card { padding: 14px 16px; display: flex; flex-direction: column; gap: 12px; }
    .search-row { display: flex; gap: 10px; align-items: center; }
    .search-input {
      flex: 1; min-width: 0; padding: 9px 12px; border-radius: 8px; font-size: 13px;
      background: var(--bg); border: 1px solid var(--border); color: var(--fg); outline: none;
    }
    .search-input::placeholder { color: var(--placeholder); }
    .search-input:focus { border-color: var(--primary); box-shadow: 0 0 0 2px color-mix(in srgb, var(--primary) 22%, transparent); }
    .result-badge { font-size: 12px; font-weight: 600; color: var(--fg); font-variant-numeric: tabular-nums; white-space: nowrap; }

    .filters-grid { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 10px; }
    @media (max-width: 1080px) { .filters-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
    @media (max-width: 640px) {
      .filters-grid { grid-template-columns: 1fr; display: none; }
      .filters-grid.open { display: grid; }
    }
    .mobile-only { display: none; }
    @media (max-width: 640px) { .mobile-only { display: inline-flex; } .desktop-only { display: none; } }

    .field { display: flex; flex-direction: column; gap: 4px; min-width: 0; }
    .field span { font-size: 12px; color: var(--muted); }
    .field select {
      width: 100%; padding: 7px 9px; border-radius: 8px; font-size: 12px;
      background: var(--bg); border: 1px solid var(--border); color: var(--fg);
    }

    .charts-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
    @media (max-width: 960px) { .charts-grid { grid-template-columns: 1fr; } }
    .chart-card { padding: 14px 16px; display: flex; flex-direction: column; gap: 10px; }
    .chart-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .chart-head h2 { margin: 0; font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); }
    .chart-head span { font-size: 12px; color: var(--muted); }
    .bar-list { display: flex; flex-direction: column; gap: 7px; }
    .bar-btn { display: block; width: 100%; text-align: left; background: none; border: none; padding: 0; cursor: pointer; color: inherit; }
    .bar-meta { display: flex; justify-content: space-between; gap: 8px; font-size: 12px; margin-bottom: 3px; }
    .bar-label { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .bar-btn:hover .bar-label { text-decoration: underline; }
    .bar-count { color: var(--muted); font-variant-numeric: tabular-nums; flex-shrink: 0; }
    .bar-track { width: 100%; height: 8px; border-radius: 4px; background: var(--card-subtle); overflow: hidden; }
    .bar-fill { height: 100%; border-radius: 4px; transition: width 0.2s ease; }

    .table-card { overflow: hidden; }
    .table-wrap { overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; text-align: left; min-width: 840px; }
    thead tr { border-bottom: 1px solid var(--border); background: var(--card-subtle); }
    th { padding: 10px 12px; font-size: 12px; font-weight: 600; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; white-space: nowrap; }
    th.num, td.num { text-align: right; font-variant-numeric: tabular-nums; }
    th.sortable { cursor: pointer; user-select: none; }
    th.sortable:hover { color: var(--fg); }
    tbody tr { border-bottom: 1px solid var(--border-soft); cursor: pointer; transition: background 0.12s ease; }
    tbody tr:last-child { border-bottom: none; }
    tbody tr:hover { background: color-mix(in srgb, var(--primary) 7%, transparent); }
    td { padding: 10px 12px; font-size: 12px; vertical-align: top; }
    .co-name { font-weight: 600; color: var(--fg); line-height: 1.35; }
    .co-brand { font-size: 12px; color: var(--muted); max-width: 280px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 12px; }
    .muted { color: var(--muted); }
    .empty-row { padding: 36px 16px; text-align: center; color: var(--muted); font-size: 13px; }

    .badge { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 12px; font-weight: 600; white-space: nowrap; border: 1px solid transparent; }
    .b-t1 { background: color-mix(in srgb, var(--success) 14%, transparent); color: var(--success); border-color: color-mix(in srgb, var(--success) 34%, transparent); }
    .b-t2 { background: color-mix(in srgb, var(--chart-2) 14%, transparent); color: var(--chart-2); border-color: color-mix(in srgb, var(--chart-2) 34%, transparent); }
    .b-t3 { background: color-mix(in srgb, var(--chart-4) 14%, transparent); color: var(--chart-4); border-color: color-mix(in srgb, var(--chart-4) 34%, transparent); }
    .b-t4 { background: color-mix(in srgb, var(--warning) 14%, transparent); color: var(--warning); border-color: color-mix(in srgb, var(--warning) 34%, transparent); }
    .b-t5 { background: color-mix(in srgb, var(--muted) 12%, transparent); color: var(--muted); border-color: color-mix(in srgb, var(--muted) 28%, transparent); }
    .b-t6 { background: color-mix(in srgb, var(--chart-6) 14%, transparent); color: var(--chart-6); border-color: color-mix(in srgb, var(--chart-6) 34%, transparent); }

    .st-active { color: var(--success); font-weight: 600; }
    .st-risk { color: var(--error); font-weight: 600; }
    .st-warn { color: var(--warning); font-weight: 600; }

    .pager { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; padding: 12px 16px; border-top: 1px solid var(--border); font-size: 12px; color: var(--muted); }
    .pager-group { display: flex; align-items: center; gap: 8px; }
    .pager select { padding: 4px 8px; border-radius: 6px; border: 1px solid var(--border); background: var(--bg); color: var(--fg); font-size: 12px; }

    footer { font-size: 12px; color: var(--muted); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px; padding-top: 4px; }

    /* Drawer */
    .drawer-overlay { position: fixed; inset: 0; z-index: 50; display: none; }
    .drawer-overlay.open { display: block; }
    .drawer-backdrop { position: absolute; inset: 0; background: var(--backdrop); }
    .drawer {
      position: absolute; top: 0; right: 0; bottom: 0; width: 100%; max-width: 560px;
      background: var(--card); border-left: 1px solid var(--border); box-shadow: var(--drawer-shadow);
      display: flex; flex-direction: column; overflow: hidden;
    }
    .drawer-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; padding: 16px 20px; border-bottom: 1px solid var(--border); }
    .drawer-head h2 { margin: 6px 0 2px; font-size: 18px; line-height: 1.3; }
    .drawer-head p { margin: 0; font-size: 12px; color: var(--muted); }
    .drawer-body { flex: 1; overflow-y: auto; padding: 16px 20px 28px; display: flex; flex-direction: column; gap: 16px; font-size: 12px; }
    .kv-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
    @media (max-width: 480px) { .kv-grid { grid-template-columns: 1fr; } }
    .kv-box { background: var(--bg); border: 1px solid var(--border-soft); border-radius: 8px; padding: 9px 11px; min-width: 0; }
    .kv-k { font-size: 12px; color: var(--muted); }
    .kv-v { font-size: 12px; font-weight: 600; color: var(--fg); word-break: break-word; margin-top: 2px; }
    .sec-title { font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); margin-bottom: 5px; }
    .note-box { background: var(--bg); border: 1px solid var(--border-soft); border-radius: 8px; padding: 10px 12px; line-height: 1.5; }
    .src-link { display: block; word-break: break-all; margin-bottom: 4px; }
  </style>
</head>
<body>
  <div class="container">
    <header class="header">
      <div>
        <div class="header-meta">
          <span class="pill">Data as of Dec 25, 2026</span>
          <span>Listed First &amp; Preferred · Verified Multi-Wave Directory</span>
        </div>
        <h1>Indian Movie-Business Companies Explorer</h1>
        <p>Searchable database of Indian production houses, distributors, multiplex chains, animation &amp; VFX studios, music labels, post-production facilities, digital cinema tech, and foreign-listed studio subsidiaries.</p>
      </div>
      <div class="actions">
        <a class="btn" href="https://github.com/iamstavan/indian-movie-companies" target="_blank" rel="noopener noreferrer">GitHub Repo</a>
        <a class="btn" href="output/all_indian_movie_companies.csv" download>Full CSV</a>
        <button id="btn-theme" type="button" class="btn" aria-label="Toggle color theme">Theme</button>
        <button id="btn-export" type="button" class="btn btn-primary">Export Filtered CSV</button>
        <button id="btn-reset" type="button" class="btn">Reset</button>
      </div>
    </header>

    <section id="kpi-grid" class="kpi-grid"></section>
    <nav id="tab-strip" class="tabs" aria-label="Listing view tabs"></nav>

    <section class="card filters-card">
      <div class="search-row">
        <input id="search-input" class="search-input" type="search" placeholder="Search company, brand, NSE symbol, BSE code, ISIN, parent, film, city..." />
        <button id="btn-toggle-filters" type="button" class="btn btn-sm mobile-only">Filters</button>
        <span id="result-count" class="result-badge desktop-only">0 companies</span>
      </div>
      <div id="filters-panel" class="filters-grid">
        <label class="field"><span>Listing Tier</span><select id="filter-tier"></select></label>
        <label class="field"><span>Exchange</span><select id="filter-exchange"></select></label>
        <label class="field"><span>Primary Vertical</span><select id="filter-vertical"></select></label>
        <label class="field"><span>Film Industry / Language</span><select id="filter-industry"></select></label>
        <label class="field"><span>Trading Status</span><select id="filter-status"></select></label>
        <label class="field">
          <span>Sort Order</span>
          <select id="sort-select">
            <option value="default">Listed First (Default)</option>
            <option value="mcap_desc">Market Cap: High → Low</option>
            <option value="mcap_asc">Market Cap: Low → High</option>
            <option value="name_asc">Company Name: A → Z</option>
            <option value="vertical_asc">Primary Vertical: A → Z</option>
          </select>
        </label>
      </div>
      <div class="mobile-only" style="justify-content:space-between;width:100%;font-size:12px;color:var(--muted);">
        <span id="result-count-mobile" class="result-badge">0 companies</span>
        <span>Tap any row for full profile</span>
      </div>
    </section>

    <section class="charts-grid">
      <div class="card chart-card">
        <div class="chart-head"><h2>Breakdown by Primary Vertical</h2><span>Click bar to filter</span></div>
        <div id="chart-verticals" class="bar-list"></div>
      </div>
      <div class="card chart-card">
        <div class="chart-head"><h2>Breakdown by Listing Tier</h2><span>Click bar to filter</span></div>
        <div id="chart-tiers" class="bar-list"></div>
      </div>
    </section>

    <section class="card table-card">
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Company / Brand</th>
              <th>Tier</th>
              <th>Exchange / Ticker</th>
              <th id="th-mcap" class="num sortable">MCap (₹ Cr) ↕</th>
              <th>Vertical</th>
              <th>Industries</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody id="table-body"></tbody>
        </table>
      </div>
      <div class="pager">
        <div class="pager-group">
          <span>Rows per page:</span>
          <select id="page-size">
            <option value="50">50</option>
            <option value="100">100</option>
            <option value="250">250</option>
            <option value="9999">All</option>
          </select>
          <span id="page-info"></span>
        </div>
        <div class="pager-group">
          <button id="btn-prev" type="button" class="btn btn-sm">Prev</button>
          <span id="page-num" style="color:var(--fg);font-variant-numeric:tabular-nums;">Page 1</span>
          <button id="btn-next" type="button" class="btn btn-sm">Next</button>
        </div>
      </div>
    </section>

    <footer>
      <span>Sources: NSE Mainboard &amp; Emerge CSVs, Screener.in, BSE filings, SEBI/NCLT orders, Wikipedia, DRHPs &amp; Dec 2026 disclosures.</span>
      <span>Market caps reflect Dec 2026 snapshots; packaging/polymer film firms excluded.</span>
    </footer>
  </div>

  <div id="drawer-overlay" class="drawer-overlay" role="dialog" aria-modal="true" aria-labelledby="d-name">
    <div id="drawer-backdrop" class="drawer-backdrop"></div>
    <aside class="drawer">
      <div class="drawer-head">
        <div style="min-width:0;">
          <div id="d-tier-badge"></div>
          <h2 id="d-name"></h2>
          <p id="d-brand"></p>
        </div>
        <button id="btn-close-drawer" type="button" class="btn btn-sm">Close ✕</button>
      </div>
      <div id="d-content" class="drawer-body"></div>
    </aside>
  </div>

  <script>
    const COMPANIES = /*__COMPANIES_JSON__*/[];

    const TIER_META = {
      '1_pure_play_mainboard': { short: 'T1 Mainboard', label: 'Tier 1: Pure-Play Mainboard', order: 1, badge: 'b-t1', color: 'var(--chart-1)' },
      '2_pure_play_sme': { short: 'T2 SME', label: 'Tier 2: Pure-Play SME', order: 2, badge: 'b-t2', color: 'var(--chart-2)' },
      '3_listed_parent_conglomerate': { short: 'T3 Parent', label: 'Tier 3: Listed Parent / Conglomerate', order: 3, badge: 'b-t3', color: 'var(--chart-4)' },
      '4_listed_suspended_delisted_insolvent': { short: 'T4 Historical', label: 'Tier 4: Suspended / Delisted / CIRP / Merged', order: 4, badge: 'b-t4', color: 'var(--chart-3)' },
      '5_unlisted_indian': { short: 'T5 Unlisted', label: 'Tier 5: Unlisted Indian', order: 5, badge: 'b-t5', color: 'var(--chart-5)' },
      '6_foreign_listed_indian_subsidiary': { short: 'T6 Foreign Sub', label: 'Tier 6: Foreign-Listed Subsidiary', order: 6, badge: 'b-t6', color: 'var(--chart-6)' }
    };

    const TABS = [
      { id: 'listed_first', label: 'Listed First (All)' },
      { id: 'listed_active', label: 'Active Listed (T1–T3)' },
      { id: 'listed_hist', label: 'Historical Listed (T4)' },
      { id: 'unlisted', label: 'Unlisted Indian (T5)' },
      { id: 'foreign', label: 'Foreign Subsidiaries (T6)' }
    ];

    const state = {
      tab: 'listed_first', q: '', tier: '', exchange: '', vertical: '', industry: '', status: '',
      sort: 'default', page: 1, pageSize: 50
    };

    function esc(s) {
      return String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }

    function fmtMcap(v) {
      if (v === null || v === undefined || v === '') return '—';
      const n = Number(v);
      if (Number.isNaN(n)) return '—';
      if (n >= 1000) return '₹' + n.toLocaleString('en-IN', { maximumFractionDigits: 0 });
      if (n >= 10) return '₹' + n.toLocaleString('en-IN', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
      return '₹' + n.toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }

    function statusClass(s) {
      if (s === 'Active') return 'st-active';
      if (s === 'Insolvent/CIRP' || s === 'Suspended' || s === 'Delisted' || s === 'Defunct') return 'st-risk';
      if (s === 'Merged' || s === 'Acquired') return 'st-warn';
      return 'muted';
    }

    function populateSelect(id, labelAll, values, formatter) {
      const el = document.getElementById(id);
      el.innerHTML = `<option value="">${esc(labelAll)}</option>` +
        values.map(v => `<option value="${esc(v)}">${esc(formatter ? formatter(v) : v)}</option>`).join('');
    }

    function initTheme() {
      const saved = localStorage.getItem('imce-theme');
      if (saved === 'light' || saved === 'dark') {
        document.documentElement.setAttribute('data-theme', saved);
      }
      document.getElementById('btn-theme').addEventListener('click', () => {
        const cur = document.documentElement.getAttribute('data-theme');
        const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
        const next = cur ? (cur === 'dark' ? 'light' : 'dark') : (prefersDark ? 'light' : 'dark');
        document.documentElement.setAttribute('data-theme', next);
        localStorage.setItem('imce-theme', next);
      });
    }

    function initControls() {
      initTheme();
      const tiers = Object.keys(TIER_META);
      const exchanges = Array.from(new Set(COMPANIES.flatMap(c => c.exchanges || []))).sort();
      const verticals = Array.from(new Set(COMPANIES.map(c => c.primary_vertical))).sort();
      const industries = Array.from(new Set(COMPANIES.flatMap(c => c.film_industries || []))).sort();
      const statuses = Array.from(new Set(COMPANIES.map(c => c.trading_status))).sort();

      populateSelect('filter-tier', 'All Tiers', tiers, t => TIER_META[t].label);
      populateSelect('filter-exchange', 'All Exchanges', exchanges);
      populateSelect('filter-vertical', 'All Verticals', verticals);
      populateSelect('filter-industry', 'All Industries', industries);
      populateSelect('filter-status', 'All Statuses', statuses);

      const tCount = k => COMPANIES.filter(c => c.listing_tier === k).length;
      const purePlayMcap = COMPANIES
        .filter(c => c.listing_tier === '1_pure_play_mainboard' || c.listing_tier === '2_pure_play_sme')
        .reduce((acc, c) => acc + (typeof c.market_cap_inr_cr === 'number' ? c.market_cap_inr_cr : 0), 0);
      const kpis = [
        { label: 'Total Verified', value: COMPANIES.length.toLocaleString('en-IN'), sub: 'All 6 tiers' },
        { label: 'Active Listed', value: (tCount('1_pure_play_mainboard') + tCount('2_pure_play_sme') + tCount('3_listed_parent_conglomerate')).toLocaleString('en-IN'), sub: 'Tiers 1–3' },
        { label: 'T1 Mainboard', value: tCount('1_pure_play_mainboard').toLocaleString('en-IN'), sub: 'Pure-play NSE/BSE' },
        { label: 'T2 SME Listed', value: tCount('2_pure_play_sme').toLocaleString('en-IN'), sub: 'Emerge & BSE SME' },
        { label: 'T4 Historical', value: tCount('4_listed_suspended_delisted_insolvent').toLocaleString('en-IN'), sub: 'Susp/Delist/CIRP' },
        { label: 'T5 Unlisted', value: tCount('5_unlisted_indian').toLocaleString('en-IN'), sub: 'Private Indian' },
        { label: 'Pure-Play MCap', value: '₹' + Math.round(purePlayMcap).toLocaleString('en-IN') + ' Cr', sub: 'T1 + T2 Dec 2026' }
      ];
      document.getElementById('kpi-grid').innerHTML = kpis.map(k => `
        <div class="kpi-card">
          <div class="kpi-label">${esc(k.label)}</div>
          <div class="kpi-val">${esc(k.value)}</div>
          <div class="kpi-sub">${esc(k.sub)}</div>
        </div>
      `).join('');

      renderTabs();
      bindEvents();
      render();
    }

    function renderTabs() {
      const strip = document.getElementById('tab-strip');
      strip.innerHTML = TABS.map(t => `<button type="button" data-tab="${t.id}" class="tab-btn ${state.tab === t.id ? 'active' : ''}">${esc(t.label)}</button>`).join('');
      strip.querySelectorAll('button').forEach(btn => {
        btn.addEventListener('click', () => {
          state.tab = btn.dataset.tab;
          state.tier = '';
          document.getElementById('filter-tier').value = '';
          state.page = 1;
          renderTabs();
          render();
        });
      });
    }

    function bindEvents() {
      document.getElementById('search-input').addEventListener('input', e => {
        state.q = e.target.value.trim().toLowerCase();
        state.page = 1;
        render();
      });
      [['filter-tier', 'tier'], ['filter-exchange', 'exchange'], ['filter-vertical', 'vertical'], ['filter-industry', 'industry'], ['filter-status', 'status']].forEach(([id, key]) => {
        document.getElementById(id).addEventListener('change', e => {
          state[key] = e.target.value;
          state.page = 1;
          render();
        });
      });
      document.getElementById('sort-select').addEventListener('change', e => {
        state.sort = e.target.value;
        state.page = 1;
        render();
      });
      document.getElementById('th-mcap').addEventListener('click', () => {
        state.sort = state.sort === 'mcap_desc' ? 'mcap_asc' : 'mcap_desc';
        document.getElementById('sort-select').value = state.sort;
        state.page = 1;
        render();
      });
      document.getElementById('page-size').addEventListener('change', e => {
        state.pageSize = Number(e.target.value);
        state.page = 1;
        render();
      });
      document.getElementById('btn-prev').addEventListener('click', () => {
        if (state.page > 1) { state.page--; render(); }
      });
      document.getElementById('btn-next').addEventListener('click', () => {
        state.page++; render();
      });
      document.getElementById('btn-reset').addEventListener('click', () => {
        state.tab = 'listed_first'; state.q = ''; state.tier = ''; state.exchange = '';
        state.vertical = ''; state.industry = ''; state.status = ''; state.sort = 'default'; state.page = 1;
        document.getElementById('search-input').value = '';
        ['filter-tier', 'filter-exchange', 'filter-vertical', 'filter-industry', 'filter-status'].forEach(id => {
          document.getElementById(id).value = '';
        });
        document.getElementById('sort-select').value = 'default';
        renderTabs();
        render();
      });
      document.getElementById('btn-export').addEventListener('click', exportCsv);
      document.getElementById('btn-close-drawer').addEventListener('click', closeDrawer);
      document.getElementById('drawer-backdrop').addEventListener('click', closeDrawer);
      document.getElementById('btn-toggle-filters').addEventListener('click', () => {
        document.getElementById('filters-panel').classList.toggle('open');
      });
      document.addEventListener('keydown', e => {
        if (e.key === 'Escape') closeDrawer();
      });
    }

    function getFiltered() {
      return COMPANIES.filter(c => {
        if (state.tab === 'listed_active' && !['1_pure_play_mainboard', '2_pure_play_sme', '3_listed_parent_conglomerate'].includes(c.listing_tier)) return false;
        if (state.tab === 'listed_hist' && c.listing_tier !== '4_listed_suspended_delisted_insolvent') return false;
        if (state.tab === 'unlisted' && c.listing_tier !== '5_unlisted_indian') return false;
        if (state.tab === 'foreign' && c.listing_tier !== '6_foreign_listed_indian_subsidiary') return false;
        if (state.tier && c.listing_tier !== state.tier) return false;
        if (state.exchange && !(c.exchanges || []).includes(state.exchange)) return false;
        if (state.vertical && c.primary_vertical !== state.vertical) return false;
        if (state.industry && !(c.film_industries || []).includes(state.industry)) return false;
        if (state.status && c.trading_status !== state.status) return false;
        if (state.q) {
          const hay = [
            c.company_name, c.brand_or_dba, c.nse_symbol, c.bse_code, c.isin,
            c.parent_or_group, c.hq_city, c.primary_vertical, c.business_summary,
            c.notable_credits_or_scale, (c.key_subsidiaries_or_brands || []).join(' '),
            (c.film_industries || []).join(' ')
          ].join(' ').toLowerCase();
          if (!hay.includes(state.q)) return false;
        }
        return true;
      }).sort((a, b) => {
        if (state.sort === 'mcap_desc') {
          const av = typeof a.market_cap_inr_cr === 'number' ? a.market_cap_inr_cr : -1;
          const bv = typeof b.market_cap_inr_cr === 'number' ? b.market_cap_inr_cr : -1;
          return bv - av || a.company_name.localeCompare(b.company_name);
        }
        if (state.sort === 'mcap_asc') {
          const av = typeof a.market_cap_inr_cr === 'number' ? a.market_cap_inr_cr : Number.POSITIVE_INFINITY;
          const bv = typeof b.market_cap_inr_cr === 'number' ? b.market_cap_inr_cr : Number.POSITIVE_INFINITY;
          return av - bv || a.company_name.localeCompare(b.company_name);
        }
        if (state.sort === 'name_asc') return a.company_name.localeCompare(b.company_name);
        if (state.sort === 'vertical_asc') return a.primary_vertical.localeCompare(b.primary_vertical) || a.company_name.localeCompare(b.company_name);
        const ao = TIER_META[a.listing_tier].order;
        const bo = TIER_META[b.listing_tier].order;
        if (ao !== bo) return ao - bo;
        if (ao <= 3) {
          const av = typeof a.market_cap_inr_cr === 'number' ? a.market_cap_inr_cr : -1;
          const bv = typeof b.market_cap_inr_cr === 'number' ? b.market_cap_inr_cr : -1;
          return bv - av || a.company_name.localeCompare(b.company_name);
        }
        return a.company_name.localeCompare(b.company_name);
      });
    }

    function renderBars(containerId, countsMap, total, colorFn, onClickKey) {
      const entries = Object.entries(countsMap).sort((a, b) => b[1] - a[1]);
      const maxVal = entries.length ? entries[0][1] : 1;
      const el = document.getElementById(containerId);
      if (!entries.length) {
        el.innerHTML = `<div class="muted" style="font-size:12px;padding:6px 0;">No matching records.</div>`;
        return;
      }
      el.innerHTML = entries.map(([k, v], i) => {
        const pct = Math.max(2, Math.round((v / maxVal) * 100));
        const share = total ? Math.round((v / total) * 100) : 0;
        const label = onClickKey === 'tier' ? (TIER_META[k] ? TIER_META[k].label : k) : k;
        return `
          <button type="button" data-bar-key="${esc(k)}" class="bar-btn">
            <div class="bar-meta">
              <span class="bar-label">${esc(label)}</span>
              <span class="bar-count">${v} (${share}%)</span>
            </div>
            <div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${colorFn(k, i)}"></div></div>
          </button>`;
      }).join('');
      el.querySelectorAll('button').forEach(btn => {
        btn.addEventListener('click', () => {
          const val = btn.dataset.barKey;
          if (onClickKey === 'vertical') {
            state.vertical = state.vertical === val ? '' : val;
            document.getElementById('filter-vertical').value = state.vertical;
          } else {
            state.tier = state.tier === val ? '' : val;
            document.getElementById('filter-tier').value = state.tier;
          }
          state.page = 1;
          render();
        });
      });
    }

    let lastFiltered = [];

    function render() {
      const filtered = getFiltered();
      lastFiltered = filtered;
      const countText = `${filtered.length.toLocaleString('en-IN')} compan${filtered.length === 1 ? 'y' : 'ies'}`;
      document.getElementById('result-count').textContent = countText;
      document.getElementById('result-count-mobile').textContent = countText;

      const vCounts = {}, tCounts = {};
      filtered.forEach(c => {
        vCounts[c.primary_vertical] = (vCounts[c.primary_vertical] || 0) + 1;
        tCounts[c.listing_tier] = (tCounts[c.listing_tier] || 0) + 1;
      });
      const palette = ['var(--chart-1)', 'var(--chart-2)', 'var(--chart-3)', 'var(--chart-4)', 'var(--chart-5)', 'var(--chart-6)'];
      renderBars('chart-verticals', vCounts, filtered.length, (_, i) => palette[i % palette.length], 'vertical');
      renderBars('chart-tiers', tCounts, filtered.length, k => (TIER_META[k] ? TIER_META[k].color : 'var(--chart-1)'), 'tier');

      const totalPages = Math.max(1, Math.ceil(filtered.length / state.pageSize));
      if (state.page > totalPages) state.page = totalPages;
      const start = (state.page - 1) * state.pageSize;
      const slice = filtered.slice(start, start + state.pageSize);

      document.getElementById('page-info').textContent = filtered.length
        ? `Showing ${start + 1}–${Math.min(start + state.pageSize, filtered.length)} of ${filtered.length}`
        : 'Showing 0';
      document.getElementById('page-num').textContent = `Page ${state.page} / ${totalPages}`;
      document.getElementById('btn-prev').disabled = state.page <= 1;
      document.getElementById('btn-next').disabled = state.page >= totalPages;

      const tbody = document.getElementById('table-body');
      if (!slice.length) {
        tbody.innerHTML = `<tr><td colspan="7" class="empty-row">No companies match the current filters.</td></tr>`;
        return;
      }

      tbody.innerHTML = slice.map((c, idx) => {
        const tm = TIER_META[c.listing_tier];
        const exch = (c.exchanges && c.exchanges.length) ? c.exchanges.join('/') : '—';
        const codes = [c.nse_symbol, c.bse_code].filter(Boolean).join(' · ');
        const inds = (c.film_industries || []).slice(0, 3).join(', ') + ((c.film_industries || []).length > 3 ? ` +${c.film_industries.length - 3}` : '');
        const brandLine = c.brand_or_dba && c.brand_or_dba.toLowerCase() !== c.company_name.toLowerCase()
          ? `<div class="co-brand">${esc(c.brand_or_dba)}</div>` : '';
        return `
          <tr data-row-idx="${start + idx}">
            <td style="min-width:210px;"><div class="co-name">${esc(c.company_name)}</div>${brandLine}</td>
            <td style="white-space:nowrap;"><span class="badge ${tm.badge}">${esc(tm.short)}</span></td>
            <td style="white-space:nowrap;"><div>${esc(exch)}</div>${codes ? `<div class="mono muted">${esc(codes)}</div>` : ''}</td>
            <td class="num" style="white-space:nowrap;font-weight:600;">${esc(fmtMcap(c.market_cap_inr_cr))}</td>
            <td style="max-width:200px;">${esc(c.primary_vertical)}</td>
            <td class="muted" style="max-width:170px;">${esc(inds)}</td>
            <td style="white-space:nowrap;" class="${statusClass(c.trading_status)}">${esc(c.trading_status)}</td>
          </tr>`;
      }).join('');

      tbody.querySelectorAll('tr').forEach(tr => {
        tr.addEventListener('click', () => {
          const item = filtered[Number(tr.dataset.rowIdx)];
          if (item) openDrawer(item);
        });
      });
    }

    function openDrawer(c) {
      const tm = TIER_META[c.listing_tier];
      document.getElementById('d-tier-badge').innerHTML = `<span class="badge ${tm.badge}">${esc(tm.label)}</span>`;
      document.getElementById('d-name').textContent = c.company_name;
      document.getElementById('d-brand').textContent = c.brand_or_dba ? `Brand / DBA: ${c.brand_or_dba}` : (c.hq_city || '');

      const kv = (k, v, mono = false) => `
        <div class="kv-box">
          <div class="kv-k">${esc(k)}</div>
          <div class="kv-v ${mono ? 'mono' : ''}">${v}</div>
        </div>`;

      const sources = (c.source_urls || []).map((u, i) =>
        `<a class="src-link" href="${esc(u)}" target="_blank" rel="noopener noreferrer">Source ${i + 1}: ${esc(u)}</a>`
      ).join('');
      const websiteHtml = c.website
        ? `<a href="${esc(c.website)}" target="_blank" rel="noopener noreferrer" style="word-break:break-all;">${esc(c.website)}</a>` : '—';

      document.getElementById('d-content').innerHTML = `
        <div class="kv-grid">
          ${kv('Exchanges', esc((c.exchanges || []).join(', ') || 'Unlisted'))}
          ${kv('Trading Status', `<span class="${statusClass(c.trading_status)}">${esc(c.trading_status)}</span>`)}
          ${kv('NSE Symbol', esc(c.nse_symbol || '—'), true)}
          ${kv('BSE Scrip Code', esc(c.bse_code || '—'), true)}
          ${kv('ISIN', esc(c.isin || '—'), true)}
          ${kv('Market Cap (₹ Cr)', esc(fmtMcap(c.market_cap_inr_cr) + (c.market_cap_as_of ? ` (${c.market_cap_as_of})` : '')))}
          ${kv('HQ City', esc(c.hq_city || '—'))}
          ${kv('Parent / Group', esc(c.parent_or_group || 'Independent'))}
        </div>
        <div>
          <div class="sec-title">Verticals &amp; Industries</div>
          <div><strong>Primary:</strong> ${esc(c.primary_vertical)}</div>
          ${(c.secondary_verticals || []).length ? `<div><strong>Secondary:</strong> ${esc(c.secondary_verticals.join(', '))}</div>` : ''}
          <div><strong>Film Industries:</strong> ${esc((c.film_industries || []).join(', '))}</div>
          ${(c.key_subsidiaries_or_brands || []).length ? `<div><strong>Key Brands / Subsidiaries:</strong> ${esc(c.key_subsidiaries_or_brands.join(', '))}</div>` : ''}
        </div>
        <div>
          <div class="sec-title">Business Summary</div>
          <div style="line-height:1.5;">${esc(c.business_summary || '—')}</div>
        </div>
        <div>
          <div class="sec-title">Notable Credits / Scale</div>
          <div style="line-height:1.5;">${esc(c.notable_credits_or_scale || '—')}</div>
        </div>
        ${c.notes ? `<div><div class="sec-title">Corporate Actions &amp; Audit Notes</div><div class="note-box">${esc(c.notes)}</div></div>` : ''}
        <div><div class="sec-title">Website</div><div>${websiteHtml}</div></div>
        <div><div class="sec-title">Verification Sources (${(c.source_urls || []).length})</div><div>${sources || '—'}</div></div>
      `;
      document.getElementById('drawer-overlay').classList.add('open');
    }

    function closeDrawer() {
      document.getElementById('drawer-overlay').classList.remove('open');
    }

    function exportCsv() {
      const cols = ['listing_tier','company_name','brand_or_dba','exchanges','nse_symbol','bse_code','isin','market_cap_inr_cr','market_cap_as_of','trading_status','primary_vertical','secondary_verticals','film_industries','hq_city','parent_or_group','key_subsidiaries_or_brands','business_summary','notable_credits_or_scale','website','source_urls','notes'];
      const csvCell = v => {
        const s = Array.isArray(v) ? v.join('; ') : (v === null || v === undefined ? '' : String(v));
        return '"' + s.replace(/"/g, '""') + '"';
      };
      const lines = [cols.join(',')].concat(lastFiltered.map(c => cols.map(k => csvCell(c[k])).join(',')));
      const blob = new Blob([lines.join('\n')], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `indian_movie_companies_filtered_${lastFiltered.length}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }

    initControls();
  </script>
</body>
</html>
"""


def main():
    with open(MASTER_JSON, "r", encoding="utf-8") as f:
        master = json.load(f)
    companies = master["companies"]
    payload = (
        json.dumps(companies, ensure_ascii=False, separators=(",", ":"))
        .replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )
    html_out = HTML_TEMPLATE.replace("/*__COMPANIES_JSON__*/[]", payload, 1)
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html_out)
    with open(NOJEKYLL, "w", encoding="utf-8") as f:
        f.write("")

    # Verify JS syntax with node --check and JSON count
    m = re.search(r"<script>(.*?)</script>", html_out, re.S)
    assert m, "No inline script found"
    js_code = m.group(1)
    jm = re.search(r"const COMPANIES = (\[.*?\]);\n", js_code, re.S)
    assert jm, "COMPANIES array not found"
    parsed = json.loads(jm.group(1).replace("<\\/", "</"))
    assert len(parsed) == len(companies), f"Count mismatch: {len(parsed)} != {len(companies)}"

    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
        tf.write(js_code)
        tmp_js = tf.name
    try:
        res = subprocess.run(["node", "--check", tmp_js], capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"node --check failed:\n{res.stderr}")
    finally:
        os.unlink(tmp_js)

    print(f"Built standalone GitHub Pages site: {OUT_HTML} ({os.path.getsize(OUT_HTML):,} bytes, {len(parsed)} companies, node --check OK)")


if __name__ == "__main__":
    main()
