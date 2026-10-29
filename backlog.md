# Backlog

Open items, highest priority first. When an item is done, cut it from here and paste it at the top of `ledger.md` with the date, the evidence and the result. Items keep their IDs.

## This week

- [ ] **B-13 · Run Part 2** (`notebooks/Part2_SA_LP_daily_rebuild_data_checks.ipynb`): SA LP fund vs ETF replica rebuilt daily on the report-date and filing-date clocks, SA LP's options checked against its EDGAR filings, positioning by ERM3 subsector, data-problems log. The daily data runs through October, so it will show how the neocloud selloff hit SA LP's June book.
  Done when: the executed notebook and `outputs/part2/` are in this repo.
- [ ] **B-14 · Ask Abijit where the taxonomy map stands** (Oct 5 action item), and whether the previous intern's workbook is the latest version.
  Done when: his answer and the file location are in the ledger.
- [ ] **B-15 · Monday call, Nov 2**: share this repo, walk through the ledger, the open data questions and the next items.

## Next

- [ ] **B-16 · Extend the taxonomy** beyond the six companies (Oct 5 action item): named SPVs, sponsors, lenders and tenants from the Ares chart, plus a table linking each to its deals and a dated events log for each link (e.g. Microsoft pulling out of Nscale's Essex site; the force-majeure delay at Oracle's New Mexico site; CoreWeave's high-yield bonds near 15%). Depends on B-14.
- [ ] **B-17 · Verify the previous intern's workbook** (Part 3): check each on-balance-sheet row against SEC filings, using the Q3 10-Qs the hyperscalers file after this week's earnings, and mark it verified or corrected; separate debt raised from debt outstanding (Oracle's $43B).
- [ ] **B-18 · One-page map from Situational Awareness to the 11 value-chain classes**, with 5–10 example companies per class (first-week task in Conrad's project email).
- [ ] **B-19 · Classify the ERM3 universe**: class, intensity and start date for every stock, each with its source and date.

## Later (from the project plan)

- [ ] **B-20 · Daily tracker** as a Dagster asset writing one JSON file per day.
- [ ] **B-21 · 13F positioning overlays** by class, as of filing dates, starting with SA LP.
- [ ] **B-22 · Dashboard and write-up** (Next.js on Vercel, internal only), plus the final list of API and data problems.

## Open data questions

Move each one to the ledger with Conrad's answer.

- [ ] **Q-01 · Layers don't add up for SA LP.** Gross return differs from the sum of the four layers by 2–10 points a quarter (0.4 for Berkshire), and `identity_residual` is empty. Is the additive attribution on Conrad's list close?
- [ ] **Q-02 · Latest quarter.** The latest row has `is_partial_period = False`, but the worked example drops it. Keep it? It would add Q3 2026.
- [ ] **Q-03 · mapped_share and book size.** SA LP's book went from $3.9B to $20.2B in one quarter, and `mapped_share` was 0.28 for the March 2026 book. What does `mapped_share` measure?
- [ ] **Q-04 · Options.** `get_filer_holdings` has no put/call flag. Is option notional counted as stock, and how are puts treated?
- [ ] **Q-05 · SDK docs.** `client.discover()` leaves out the 13F filer, fund, style and fundamentals methods, and reports SDK version 0.3.11 while 0.5.0 is installed.
- [ ] **Q-06 · Unmapped holdings.** SA LP's June book has one row with no ticker (`BW-BBG00FNFPQH4`, $2.2M) and a placeholder-looking ticker, `KEEL#1` (Bitfarms).
- [ ] **Q-07 · Credit data.** In October's neocloud selloff, bond prices moved first and stocks followed. Should the monitor stay equity-only (ERM3), or add bond yields for the high-yield AI issuers?
