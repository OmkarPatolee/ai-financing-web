# AI financing web and value-chain monitor

Internship project with Conrad Gann (Blue Water Macro). **Internal only: keep this repository private.**

## What's here

- `backlog.md`: open work items and open data questions, highest priority first.
- `ledger.md`: completed items, newest first, each with its date, evidence and result.
- `notebooks/`: one Colab notebook per part. Each prints every output and error, so the saved notebook is the record of the run.
- `outputs/`: charts and tables from each part (`outputs/part1/`, `outputs/part2/`, ...).

## Working rules

- When an item is done, cut it from `backlog.md` and paste it at the top of `ledger.md` with the date, the evidence (file path or link) and a one-line result. Items keep their IDs.
- API keys never go in a file or a notebook cell. Notebooks read `RISKMODELS_API_KEY` from Colab Secrets.
- Nothing here is published until Conrad decides on a public version.

## Running a notebook

1. Open it in Colab (File > Open notebook > GitHub, or File > Upload notebook).
2. Add `RISKMODELS_API_KEY` in Colab Secrets (key icon) and turn on notebook access.
3. Runtime > Run all.
4. Save the executed notebook back here (File > Save a copy in GitHub) and upload the outputs zip into `outputs/partN/`.

## Parts

| Part | What it does | Status |
|---|---|---|
| 1 | API check, Conrad's Berkshire example, fund vs ETF replicating portfolio (quarterly) | Run 2026-10-08 |
| 2 | SA LP rebuilt daily on two clocks, options checked against EDGAR, positioning by ERM3 subsector, data-problems log | Written, not yet run (B-13) |
| 3 | Previous intern's workbook verified against SEC filings; taxonomy extended | Planned (B-16, B-17) |
