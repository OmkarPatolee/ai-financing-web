# Runbook: refreshing and extending the AI financing web monitor

This file is for anyone who needs to refresh or extend the analysis: Conrad, a colleague, or an AI agent working from this repository. It explains what exists, what to run and when, and what is still open. Read it together with `README.md`, `findings_summary.md` and the two PDFs in `reports/`.

## 1. What the project is

A monitor of the AI build-out for Conrad Gann (Blue Water Macro), built on the RiskModels ERM3 API, SEC filings and 13F data. It has four parts:

- **A taxonomy of the AI financing web:** who finances whom, who must pay, who guarantees. It lives in `outputs/part8/taxonomy_v1_2.xlsx`: 51 entities, 45 deals and 130 links, each with a source.
- **A value-chain map:** 69 listed companies in 14 stages, in `outputs/part8/value_chain_map_v2.csv`.
- **Reported vs economic leverage** for Oracle, Meta, Alphabet, Microsoft, Amazon and NVIDIA. Signed leases that haven't started, guarantees and backstops are read from the 10-Q/10-K text.
- **A daily tracker:** stage factors, stress, co-movement, deals behind stressed companies, 13F positioning and the leverage panel, written to one JSON file and one HTML dashboard per run.

The results so far are in `reports/AI_Financing_Web_Findings_Report_2026-10-31.pdf`. The proposal for an AI layer in ERM3 is in `reports/Memo_AI_value_chain_layer_for_ERM3_2026-10-30.pdf`.

## 2. Access you need

- **GitHub:** ask Conrad to add you as a collaborator on this private repository.
- **RiskModels API key:** ask Conrad. In Colab, open the key icon (Secrets), add `RISKMODELS_API_KEY` and turn on notebook access. Never paste the key into a cell or a file.
- **SEC:** no key, but the SEC requires a contact in every request. In each notebook that calls the SEC (Parts 2 to 6c), set `SEC_USER_AGENT` in the settings cell to your own name and email before running.

## 3. Routine refresh: what to run, and when

| What | Notebook | When | Input to upload | Cost and time |
|---|---|---|---|---|
| Daily tracker | `Part8_Daily_tracker.ipynb` | Every Monday before the call with Conrad; daily during a selloff | `outputs/part8/taxonomy_v1_2.xlsx` (or the newest `taxonomy_*.xlsx`) | First run of the week about $1, other days about $0.45 (see below); about 12 minutes |
| 13F positioning | the same Part 8 run | A few days after each 13F deadline: run on or after Nov 17, 2026, Feb 17, May 18 and Aug 17, 2027 | as above | as above |
| Leverage refresh | `Part6c_Economic_leverage_refresh.ipynb` | Once a quarter, after Oracle (the last of the six) has filed: around Dec 21, 2026, Mar 22, Jun 21 and Sep 20, 2027. Last run: Oct 31, 2026 (picked up Amazon's Q3 10-Q) | none | about $0.10; about 2 minutes |
| Classification check | `Part7_AI_value_chain_classification.ipynb` | Twice a year, or before a decision on the AI layer | none | about $0.60; about 8 minutes |

**Running the daily tracker**
1. Open `notebooks/Part8_Daily_tracker.ipynb` in Colab and drag the taxonomy file into the Files pane.
2. For runs after the first of the week, in cell 3 set `RUN_PLACEBO = False` and `FETCH_METADATA = False`. Leave them `True` for the first run of the week.
3. Choose Runtime > Run all. The outputs zip downloads at the end.
4. Unzip the outputs and put the whole folder in `daily/<date>/`, where `<date>` is the date in the file names (the last day of market data). Replace `notebooks/Part8_Daily_tracker.ipynb` with the executed notebook. To read the dashboard, download the HTML file and open it in a browser.

**Running the leverage refresh**
1. Run `Part6c` in Colab (Runtime > Run all). It always reads each company's latest four filings.
2. Check cell 5: each company should show a lease figure for its newest filing. If a figure is missing, the wording changed; the cell prints the surrounding text, so you can add a pattern to `LNYC_PATTERNS`.
3. At the end, the notebook prints a block that starts `LEVERAGE_PANEL = pd.DataFrame([`, also saved as `part8_settings_block.py`. Paste it over the `LEVERAGE_PANEL` and `LNYC_SERIES` lines in Part 8's cell 3, set `LEVERAGE_ASOF` to the run date, and save Part 8 to the repo. The dashboard then shows the new figures. (Part 8 v1.1 already carries the October 31 block.)
4. Save the executed notebook to `notebooks/` and the outputs to `outputs/part6c/`, then add a ledger line.

**Filing calendar behind those dates** (approximate; check each company's investor-relations page)
- **Oracle:** fiscal quarters end in Feb, May, Aug and Nov; 10-Qs follow within about three weeks.
- **NVIDIA:** fiscal year ends in late January; 10-Qs in late May, Aug and Nov, and the 10-K in late February.
- **Microsoft:** fiscal year ends June 30; 10-Qs in late Jan, Apr and Oct, and the 10-K in late July.
- **Meta, Alphabet and Amazon:** calendar year; 10-Qs in late Apr, Jul and Oct, and 10-Ks in late Jan or early Feb.
- **13F filings:** due 45 days after each quarter end (Feb 14, May 15, Aug 14, Nov 14), or the next business day if that falls on a weekend or holiday.

## 4. Keeping the data current

**Adding a deal.** Open the newest `taxonomy_*.xlsx` and save it as the next version (for example `taxonomy_v1_3.xlsx`); the tracker always loads the newest file whose name contains "taxonomy". Then:
1. Add a row to `deals`: next free `deal_id`, name, `bucket` from the `codes` sheet, `size_bn`, date, use of proceeds, and a source with its date.
2. Add one row to `links` for each party, using a `role` from the `codes` sheet.
3. Add any new company to `entities`, with its type, whether it is listed, its ticker and its CIK.
4. Add news about the deal (a delay, a downgrade, a withdrawal) to `events`.

Every row needs a source. Mark a deal verified only when a party to it mentions it in its own SEC filing.

**Adding a company to the value-chain map.** Edit `VALUE_CHAIN` in Part 8's cell 3. Rerun Part 7 if you add a new stage, to check that the stage actually moves together.

## 5. How the notebooks fit together

| Part | Purpose | Rerun? |
|---|---|---|
| 1 | API check, Conrad's Berkshire example, fund vs ETF replica (quarterly) | No (reference) |
| 2, 2b | SA LP rebuilt daily, options against EDGAR, API reconciliation | Only to revisit the SA LP questions (P-02) |
| 3 | Previous intern's workbook checked against SEC filings | No (superseded by 6c) |
| 4 | Taxonomy v1, disclosure windows, ERM3 mapping, network chart, Obsidian vault | No (the taxonomy now lives in the xlsx) |
| 5 | Taxonomy v1.1, first stress monitor, dependency on AI-lab spending | No (superseded by 8) |
| 6, 6b | Economic leverage, first pass and fix | No (superseded by 6c) |
| 6c | Leverage refresh; prints the Part 8 settings block | Quarterly (last run Oct 31, 2026) |
| 7 | Stage test against random baskets; SA LP by stage | Twice a year |
| 8 | Daily tracker | Weekly or daily |

Every notebook prints its own errors and keeps going, so a failed step shows up in its cell and in the run summary at the end. Thresholds (stress at a 20-day z-score of −2 or a drawdown of −30%) were fixed before looking at results. Change them only before a run, and record the change in the ledger.

## 6. Known issues and workarounds

- **Wording changes in filings.** Lease and guarantee figures are read with patterns written to each company's wording (Oracle: "additional lease commitments"; NVIDIA: tables; Amazon: a table row). When a figure goes missing, read the printed text and add a pattern.
- **SEC full-text search.** The `forms` filter dropped results that the unfiltered search finds (TeraWulf's 8-Ks), so search without it and classify the hits afterwards.
- **API issues P-01 to P-18** are in `data_problems_v3.md`. The ones that affect routine runs:
  - `get_metrics` has the sector and subsector ETFs under `hedge_levels` (P-14);
  - some symbols return empty tables instead of errors (P-09, P-18);
  - 13F books leave out options (P-01).
- **NVIDIA's leverage** only includes its own and third-party leases from Part 6c onward. Its $36B of AI-cloud agreements are shown but counted as purchase commitments.

## 7. Open items, in priority order

See `backlog.md` for detail. In short:
1. Conrad's answers to the open questions Q-01 to Q-12, especially the beta, the WACC view, the AI layer and the daily-run budget.
2. The Q3 13F refresh (B-30), on or after Nov 17, 2026.
3. The next leverage refresh with Part 6c (B-33), around December 21, 2026, then on the quarterly dates above.
4. Taxonomy gaps (B-34):
   - 11 deals have no size, so they count as $0 in the stress dollars;
   - 14 deals are not yet confirmed in a party's own filing;
   - the Ares newsletter's 32 financings still need to be checked against the taxonomy (ask Conrad for the PDF).
5. The AI-layer pilot, if Conrad approves the memo (B-38).
6. Reconcile the 14 stages with the 11 classes in Conrad's project email (B-18), then classify the wider ERM3 universe (B-19).
7. Automation (B-20) and the internal dashboard (B-22), once the daily-run decision is made.

## 8. For an AI agent working from this repository

- **Read in this order:**
  1. `README.md`;
  2. this file;
  3. `findings_summary.md`;
  4. `reports/AI_Financing_Web_Findings_Report_2026-10-31.pdf`;
  5. `docs/memo_ai_layer.md`;
  6. `ledger.md` (what was done, with evidence);
  7. `backlog.md` (what is open).
- **Where the data lives:**
  - the taxonomy: `outputs/part8/taxonomy_v1_2.xlsx`, with sheets codes, entities, deals, links and events;
  - the value-chain map: `outputs/part8/value_chain_map_v2.csv`;
  - the leverage results: `outputs/part6c/economic_leverage_results.csv`;
  - the daily tracker files: `outputs/part8/tracker_<date>.json`, then `daily/<date>/`;
  - the API issues: `data_problems_v3.md`.
- **Running outside Colab.** Every notebook also runs locally:
  1. `pip install riskmodels-py pandas numpy matplotlib openpyxl requests beautifulsoup4 lxml`;
  2. set the environment variable `RISKMODELS_API_KEY`;
  3. set `SEC_USER_AGENT` in each SEC-reading notebook;
  4. from the repository root, run `jupyter nbconvert --to notebook --execute notebooks/<notebook>.ipynb --output <name>_run.ipynb`.

  Outside Colab, outputs go to `outputs/partN/` under the working directory. Part 8 looks for the taxonomy file in the working directory, so copy `outputs/part8/taxonomy_v1_2.xlsx` there first.
- **Do not:** write the API key into any file; publish anything; or change stress thresholds after looking at results.

## 9. Working rules

- When something is done, move it from `backlog.md` to the top of `ledger.md` with the date, the evidence (file path) and a one-line result.
- Keep every executed notebook and its outputs in the repository; the saved notebook is the record of the run.
- No API keys in files. No publication until Conrad decides on a public version.
