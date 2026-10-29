# Ledger

Completed items, newest first. Each entry gives the date, what was done, the evidence and the result.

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
