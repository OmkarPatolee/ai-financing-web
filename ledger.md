# Ledger

Completed items, newest first. Each entry gives the date, what was done, the evidence and the result.

## 2026-10-31

- **B-39 · Part 8 v1.1 run** (data through Oct 29). All 8 steps passed. It is the first run with the Part 6c leverage panel.
  Result:
  - 41 of 69 companies under stock-specific stress, up from 39 on Oct 28. New since Oct 28: Alphabet (−10.4% stock-specific on Oct 29; 20-day z-score −2.3), Broadcom and Arm.
  - 23 deals ($543.8B) have a stressed obligor, up from $502B; Alphabet's notes (D24) and Broadcom's backstop (D39) are among them.
  - Last 20 days, stock-specific: bitcoin miners −31.9%, AI-contracted hosts −25.6%, GPU clouds −24.4%.
  - AI co-movement 0.170, against at most 0.038 for random baskets.
  - 13F books unchanged; the September 30 books are not filed yet.
  Evidence: `notebooks/Part8_Daily_tracker.ipynb` (v1.1, executed); `daily/2026-10-29/` (`dashboard_2026-10-29.html`, `tracker_2026-10-29.json`).
- **B-33 (first run) · Part 6c run: quarterly leverage refresh.** All 9 steps passed.
  Result:
  - Amazon's Q3 10-Q: leases not yet commenced $164.9B (Jun 30: $137.2B; Dec 31, 2025: $96.4B); reported debt $181.3B (Jun 30: $133.3B); Debt/EBITDA 1.1x reported vs 2.3x economic.
  - NVIDIA's tables: $45B of leases not yet commenced ($25B own use, $20B for third parties), present value $30.2B; economic debt $74.5B; Debt/EBITDA 0.2x vs 0.4x. Its $36B of AI-cloud agreements are shown but counted as purchase commitments.
  - Oracle, Meta, Microsoft and Alphabet are unchanged (no new filings); Oracle's WACC change is now +107 bp.
  - Leases not yet commenced at the five large cloud companies total $1.30T.
  Evidence: `notebooks/Part6c_Economic_leverage_refresh.ipynb`, `outputs/part6c/` (`part8_settings_block.py`).
- **Part 8 v1.1.** The leverage panel and lease series were replaced with the Part 6c block (`LEVERAGE_ASOF = "2026-10-31"`); the dashboard and findings show the refresh date; the daily JSON has `leverage_panel` with `as_of`.
  Evidence: `notebooks/Part8_Daily_tracker.ipynb` (run as B-39).
- **B-36 (v2) · Findings report refreshed.** Part 6c figures, a refresh-schedule table and the runbook reference were added; it replaces the October 30 version.
  Evidence: `reports/AI_Financing_Web_Findings_Report_2026-10-31.pdf`.
- **Runbook updated** (`RUNBOOK.md`): refresh dates after the Oct 31 run, and a section for an AI agent working from the repository.

## 2026-10-30

- **B-37 · Runbook written.** What to run and when (Part 8 weekly, 13F after each deadline, Part 6c quarterly), how to add deals and companies, known issues, open items, and a section for an AI agent working from the repository.
  Evidence: `RUNBOOK.md`.
- **B-32 · Memo on an AI value-chain layer for ERM3.** Recommends piloting a layer for five stages (hosts, GPU clouds, equipment, memory, power), not for GPUs or hyperscalers; reassigning clear misfits now; acceptance tests and decisions for Conrad (Q-11).
  Evidence: `reports/Memo_AI_value_chain_layer_for_ERM3_2026-10-30.pdf`, `docs/memo_ai_layer.md`.
- **B-33 (code) · Part 6c, the quarterly leverage refresh.** Reads NVIDIA's commitment tables ($25B own and $20B third-party leases not commenced, discounted on its own schedule; $36B AI-cloud agreements shown), and prints a ready-to-paste settings block for Part 8. Tested against NVIDIA's real table text; the first live run is B-33.
  Evidence: `notebooks/Part6c_Economic_leverage_refresh.ipynb`.
- **B-36 · Findings report for Conrad (17-page PDF).** Executive summary, sections on hidden leverage, guarantees, stress, the AI factor, SA LP, positioning, API issues, decisions and next steps; appendices with method notes and an evidence map.
  Evidence: `reports/AI_Financing_Web_Findings_Report_2026-10-30.pdf`.
- **B-28 · Part 8 run: the daily tracker, v1** (data through Oct 28). All 8 steps passed; 201 API calls.
  Result:
  - Taxonomy v1.2: 51 entities, 45 deals, 130 links. New: NVIDIA's $105B guarantee for an OpenAI affiliate's leases at SB Energy's PORTS campus (4.25 GW), its $36B of AI-cloud agreements, $20B of third-party data-center leases and $3.5B of AI-cloud guarantees, and AMD's $4.1B of lease guarantees. 31 of 45 deals are now confirmed in a party's own filing.
  - Value-chain map v2: 69 companies in 14 stages. ERM3 files 6 of the 8 AI-contracted hosts under IYG (financials), the GPU clouds under IGV (software), three memory names under RSPT and Babcock & Wilcox under XHB (homebuilders).
  - Stock-specific returns, last 20 trading days: bitcoin miners −31%, GPU clouds −24%, AI-contracted hosts −23%; hyperscalers −3%, GPUs −1%.
  - 39 of 69 companies under stress; $502B of deals have a stressed obligor (peak about $940B in July 2026).
  - AI co-movement 0.17 against at most 0.04 for random baskets (peak 0.22 on Oct 2).
  - 13F, June 30 books, share in AI stages: SA LP 90%, Altimeter 78%, Tiger Global 70%, Coatue 68%, Whale Rock 48%, D1 2%.
  Evidence: `notebooks/Part8_Daily_tracker.ipynb`; `outputs/part8/` (`dashboard_2026-10-28.html`, `tracker_2026-10-28.json`, `tracker.xlsx`, `taxonomy_v1_2.xlsx`, `value_chain_map_v2.csv`).
  First versions of B-20 (daily file), B-21 (13F overlays) and B-22 (dashboard); the Dagster and Next.js versions stay in the backlog.

## 2026-10-29

- **B-27 · Part 7 run: AI value-chain stages as factors inside ERM3 residuals.**
  Result: how much of a company's stock-specific return the rest of its stage explains (random baskets: 0.03 at most): data-center hosts 0.52, GPU clouds 0.50, semiconductor equipment 0.43, memory 0.42, power and cooling 0.34; GPUs 0.01 and hyperscalers 0.00, whose shared moves are already in ERM3's ETFs. The factor is strengthening: 0.18 in Q3 2025, 0.37 in Q3 2026. Hosts form their own group (0.52) more than they track bitcoin (0.21) or the GPU clouds (0.14). Stage returns since Jan 2025: memory +600%, power +82%, networking +71%, GPU clouds +63%, hosts +8%, hyperscalers +2%. Private-credit managers are −45% but uncorrelated day to day with every AI stage. SA LP: 56% of the June book is memory; stage factors explain 83% of its stock-specific variance (89% over the last six months).
  Evidence: `notebooks/Part7_AI_value_chain_classification.ipynb`, `outputs/part7/`.
- **B-26 · Part 6b run: economic leverage and WACC, fixed.**
  Result: Oracle's additional lease commitments $248B, $261B, $260B and $288B (Nov 2025 to Aug 2026). Base case, Debt/EBITDA reported vs economic: Oracle 3.9x vs 10.1x (synthetic rating A vs B−, CCC in the severe case), Meta 0.8x vs 3.4x (AAA vs AA), Microsoft 0.5x vs 1.9x, Amazon 0.9x vs 2.1x, Alphabet 0.7x vs 1.3x, NVIDIA 0.2x vs 0.2x. WACC changes by +104 bp for Oracle and −5 to −24 bp for the others. NVIDIA's $108.5B guarantee is $105.0B for SB Energy (OpenAI) plus $3.5B for AI-cloud partners. `get_fundamentals` has its own WACC: 8.2–9.2% for Microsoft, Meta, Amazon and Alphabet, 13.6% for NVIDIA, empty for Oracle.
  Evidence: `notebooks/Part6b_Economic_leverage_fixed.ipynb`, `outputs/part6b/`.
- **B-25 · Part 6 run: economic leverage, first pass.** Ran cleanly but missed Oracle's lease commitments, which use different wording; replaced by B-26.
  Evidence: `notebooks/Part6_Economic_leverage_and_WACC.ipynb`, `outputs/part6/`.
- **B-24 · Part 5 run: taxonomy v1.1 and the daily stress monitor.**
  Result: added Broadcom's ~$29B backstop of a customer's AI-rack leases, Core Scientific's leases to CoreWeave and Hut 8's River Bend lease value. On Oct 28, 13 of the 28 listed companies in the web were under stock-specific stress, including all 9 GPU clouds and hosts (46–75% below their one-year high) and Oracle (−51%). $502B of deals had a stressed obligor, against $24B in Q3 2025. Co-movement was above random baskets on every date since April 2025, highest in Aug–Oct 2026 (0.25–0.28). Private-credit managers −45% stock-specific since January 2025.
  Evidence: `notebooks/Part5_Track_the_web_daily.ipynb`, `outputs/part5/`.
- **B-16 · Part 4 run: financing-web taxonomy v1.**
  Result: 46 entities, 38 deals, 114 links; all 28 listed companies are in ERM3. Leases signed but not yet commenced at Microsoft, Meta, Amazon and Alphabet: $414B at Dec 2025, $988B at the latest filings. Meta's data-center ventures: maximum exposure $68.4B, including $41.5B of residual value guarantees. OpenAI is the customer or end user on about $766B of contracts and leases. The Hyperion bonds appear in fund holdings reports of insurer-linked funds.
  Evidence: `notebooks/Part4_Financing_web_taxonomy.ipynb`, `outputs/part4/` (`taxonomy_v1.xlsx`, `obsidian_vault.zip`, network chart).
- **B-17 · Part 3 run: previous intern's workbook checked against SEC filings.**
  Result: 4 rows verified, 13 filled from filings, 3 differ. Microsoft's finance leases are $66.6B, not $5.6B; Oracle's $43B is debt raised in FY2026, not debt outstanding. NVIDIA tags $108.5B of guarantee exposure; Alphabet's leases not yet commenced rose from $85.2B to $130.5B; Oracle guaranteed $3.3B of a landlord's borrowing.
  Evidence: `notebooks/Part3_Workbook_vs_SEC_filings.ipynb`, `outputs/part3/workbook_verification.xlsx`.
- **B-23 · Part 2b run: daily rebuild fixed.** All 14 steps passed.
  Result: Berkshire rebuilt within 0.6 points a quarter of the API; SA LP misses by 22.7 points a quarter, all in the stock-specific layer (P-02). SA LP on the report-date clock +217% vs +115% for the ETF replica; on the filing-date clock +87% vs +80%. From Oct 1 to 28 the June book fell 15.3% against 6.1% for the ETF replica.
  Evidence: `notebooks/Part2b_SA_LP_daily_rebuild_fixed.ipynb`, `outputs/part2b/`.
- **B-13 · Part 2 run.**
  Result: the API's 13F books are stock-only, and `mapped_share` is the stock book divided by the filing's total value (P-01). SA LP's options were over 25% of reported value in 5 of 7 quarters; at March 31, 2026, put notional was $8.46B against a $3.86B stock book (P-03). One step failed on an empty table for `KEEL#1` (P-09), fixed in 2b. Data-problems log v2 sent (P-01 to P-13).
  Evidence: `notebooks/Part2_SA_LP_daily_rebuild_data_checks.ipynb`, `outputs/part2/`.
- **B-14 · Abijit's answer on the taxonomy.** No taxonomy existed; he had only the workbook and the research PDF. The taxonomy was built from scratch (B-16).

## 2026-10-27

- **B-12 · Repository set up** (private), with `backlog.md`, `ledger.md`, both notebooks and the Part 1 outputs.
  Evidence: this repository.
- **B-11 · Read the weekly briefing Conrad shared** (Blaine Rollins, "Coffee is for Closers", Oct 20).
  Result: stress in the AI build-out is showing first in the levered builders. Neocloud stocks lost about a third of their value in October, CoreWeave's high-yield bonds traded near 15%, Microsoft pulled out of an Nscale site, and two neocloud IPOs were halted, while hyperscalers still raise capital easily. Morgan Stanley adds $195B of lease-financed capex in 2027. Added a dated events log to the taxonomy work (B-16), the new Q3 10-Qs to the workbook check (B-17) and the credit-data question (Q-07).

## 2026-10-19

- **B-10 · Missed the weekly call (ill); sent the full week-1 update by email**, with the two fund vs ETF charts, the open data questions and the week-2 plan.

## 2026-10-17

- **B-09 · Week-1 update to Conrad (WhatsApp).** He replied suggesting `backlog.md` and `ledger.md` in the repo, with items moving from one to the other as they're done.

## 2026-10-08

- **B-08 · Part 2 notebook written.** Daily rebuild of fund vs ETF replica on two clocks, EDGAR options check, positioning by ERM3 subsector, data-problems log. Tested offline against a stand-in for the API and EDGAR; the live run is B-13.
  Evidence: `notebooks/Part2_SA_LP_daily_rebuild_data_checks.ipynb`
- **B-07 · Previous intern's workbook reviewed** (`AI_Infra_Financing_Operations_Workbook.xlsx`).
  Result: the structure (IDs, categories, inclusion weights, open items) is sound, but each row belongs to one of six companies and counterparties are generic ("Banks", "Insurers"), so it can't yet be graphed or joined to ERM3. The summary totals aren't usable yet: Oracle's $43B is debt raised in FY2026 but is counted as debt outstanding; Microsoft's reported debt is only $5.6B of finance leases; Meta and NVIDIA show zero; future leases are counted undiscounted. Nothing is verified yet. Alphabet is keyed GOOGL while the SDK uses GOOG; dates are free text. Feeds B-16 and B-17.
- **B-06 · SA LP's latest 13F book pulled** (June 30, filed Aug 14).
  Result: $20.2B, 23 names. SanDisk 28.1% and Micron 27.6% (56% in memory), then Bloom Energy 9.4%, TSMC 6.3%, Nebius 6.1%, CoreWeave 3.7%. 37% is in names Burry says he's short (MU, NBIS, CRWV); 14% is in companies on the Ares chart (NBIS, CRWV, APLD, IREN).
  Evidence: `outputs/part1/sa_lp_holdings_latest.csv`
- **B-05 · Fund vs ETF replicating portfolio chart** (Oct 5 action item), quarterly method.
  Result: Berkshire's 13F book +300% vs +400% for the ETF replica, Q3 2013 to Q2 2026. Situational Awareness LP +112.6% vs +56.4%, Q1 2025 to Q2 2026, ahead in 4 of 6 quarters, tracking error 37% a year. Caveats are in Q-01 to Q-04; the daily rebuild is B-13.
  Evidence: `outputs/part1/sa_lp_fund_vs_etf.png`, `outputs/part1/berkshire_fund_vs_etf.png` and the matching CSVs.
- **B-04 · Conrad's Berkshire example reproduced.**
  Result: market +419.0%, sector −5.8%, subsector +1.0%, stock-specific −21.4%, against +419%, −6%, +1%, −21% in his email.
  Evidence: `outputs/part1/berkshire_layers.png`, `outputs/part1/berkshire_quarterly_layers.csv`
- **B-03 · Learned the API** (Oct 5 action item).
  Result: riskmodels-py 0.5.0; 78 methods listed with their parameters; 13F filer, holdings and portfolio endpoints confirmed working.
  Evidence: `notebooks/Part1_RiskModels_API_and_Fund_vs_ETF.ipynb`, `outputs/part1/api_surface.csv`, `outputs/part1/api_discover.md`
- **B-02 · API access set up.** Key stored in Colab Secrets; never written to a file or cell.

## 2026-10-07

- **B-01 · Read the project emails** (Oct 5 action item): the summer project brief, the 13F filer data note and the Ares/Burry financing web.

## 2026-10-05

- Kickoff call with Conrad. Action items: read the project email, ask Abijit about the taxonomy map, extend the taxonomy, chart fund vs ETF replicating portfolio, learn the API.
