# AI financing web and value-chain monitor

Internship project with Conrad Gann (Blue Water Macro). **Internal only: keep this repository private.**

## What's here

- `RUNBOOK.md`: **start here to refresh or extend the analysis**: what to run, when, and what is open.
- `reports/`: the findings report (October 31) and the AI-layer memo (PDF).
- `docs/`: the AI-layer memo in markdown.
- `findings_summary.md`: the main results so far, with the numbers and the files behind them.
- `backlog.md`: open work items and open data questions, highest priority first.
- `ledger.md`: completed items, newest first, each with its date, evidence and result.
- `data_problems_v3.md`: API and data problems for Conrad, with evidence and a question for each.
- `notebooks/`: one Colab notebook per part, saved after running. Each prints every output and error, so the saved notebook is the record of the run.
- `outputs/`: charts, tables and files from each part (`outputs/part1/` to `outputs/part8/`, plus `outputs/part6c/`).
- `daily/<date>/`: the outputs of each later run of the daily tracker, by the last date of market data.

## Working rules

- When an item is done, cut it from `backlog.md` and paste it at the top of `ledger.md` with the date, the evidence (file path or link) and a one-line result. Items keep their IDs.
- API keys never go in a file or a notebook cell. Notebooks read `RISKMODELS_API_KEY` from Colab Secrets.
- Nothing here is published until Conrad decides on a public version.

## Parts

| Part | What it does | Status |
|---|---|---|
| 1 | API check, Conrad's Berkshire example, fund vs ETF replicating portfolio (quarterly) | Run 2026-10-08 |
| 2 | SA LP rebuilt daily on two clocks, options checked against EDGAR, positioning by ERM3 subsector, data-problems log | Run 2026-10-29 (one step failed; fixed in 2b) |
| 2b | Daily rebuild fixed; SA LP reconciled with the API; option notional overlay | Run 2026-10-29 |
| 3 | Previous intern's workbook checked against SEC filings | Run 2026-10-29 |
| 4 | Financing-web taxonomy v1: deals, parties, roles, SEC evidence, lease and guarantee disclosures, ERM3 mapping, network chart, Obsidian vault | Run 2026-10-29 |
| 5 | Taxonomy v1.1, daily stress monitor of the web, co-movement against random baskets, dependency on AI-lab spending | Run 2026-10-29 |
| 6 and 6b | Reported vs economic leverage and WACC for Oracle, Meta, Alphabet, Microsoft, Amazon and NVIDIA (6b fixes Oracle's lease figure) | Run 2026-10-29 |
| 6c | Quarterly leverage refresh: adds NVIDIA's commitment tables and prints the settings block for Part 8 | Run 2026-10-31 (picked up Amazon's Q3 10-Q); rerun quarterly (see `RUNBOOK.md`) |
| 7 | AI value-chain stages as factors hidden in ERM3 residuals; SA LP by stage | Run 2026-10-29 |
| 8 | Daily tracker: taxonomy v1.2, value-chain map v2, stage, stress and co-movement panels, 13F overlay, leverage panel, daily JSON and HTML dashboard | v1 run 2026-10-30 (data through 2026-10-28, outputs in `outputs/part8/`); v1.1 run 2026-10-31 (data through 2026-10-29, outputs in `daily/2026-10-29/`) |

## Running a notebook

1. Open it in Colab (File > Open notebook > GitHub, or File > Upload notebook).
2. Add `RISKMODELS_API_KEY` in Colab Secrets (key icon) and turn on notebook access.
3. Runtime > Run all.
4. Save the executed notebook back here (File > Save a copy in GitHub) and put the outputs zip's contents into `outputs/partN/`.

## Running the daily tracker (Part 8)

- Input: `outputs/part8/taxonomy_v1_2.xlsx`. Drag it into Colab's Files pane before Run all. The v1.2 additions are skipped if they are already there, so the same file can be used every day.
- First run of a week: leave the settings as they are, about 200 API calls (about $1).
- Other days: in cell 3 set `RUN_PLACEBO = False` and `FETCH_METADATA = False`, about 85 calls (about $0.45).
- Outputs: `tracker_<date>.json` (the daily file), `dashboard_<date>.html` (download it and open it in a browser; GitHub shows only the source), `tracker.xlsx`.
- After each 10-Q season, run Part 6c and paste the block it prints over `LEVERAGE_PANEL` and `LNYC_SERIES` in cell 3.
- Save each run's whole outputs folder in `daily/<date>/` (the date in the file names), and the executed notebook in `notebooks/`.
