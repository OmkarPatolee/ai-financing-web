# Data problems for Conrad (v3, after Parts 2 to 8)

Each item has the evidence and the question it raises. P-01 to P-13 are unchanged from v2 (evidence in `outputs/part2/` and `outputs/part2b/`); P-14 to P-18 are new, from Parts 6b to 8.

## Unchanged from v2

**P-01 · material · 13F books are stock-only.** The API's 13F books and returns use stock rows only; option rows are left out. `mapped_share` equals the API book divided by the filing's total value including option notional, to three decimals, in all 7 SA LP quarters (0.543, 0.518, 0.493, 0.709, 0.282, 0.996...).
- Question: confirm. For option users, could the portfolio rows also carry call and put notional, so users can see what is left out?

**P-02 · material · SA LP's quarterly returns don't match its own holdings.** Rebuilding each quarter from the API's holdings and the API's own daily stock returns reproduces Berkshire to 0.6 points a quarter on average, but misses SA LP by 22.7 points a quarter. The cleanest case is the June 30, 2026 book over Q3 2026 (options 0.4% of value, `mapped_share` 0.996, no new listings):
- holdings-weighted return −16.6% (SanDisk −23.5%, Micron −7.7%, Nebius −14.6%, CoreWeave −12.5%, Core Scientific −37.6%) vs API +6.3%;
- the market layer agrees (+7.8% vs +8.0%); the gap is in the stock-specific layer (−18.8% vs −3.4%);
- tested and ruled out: start, end or average weights; drifting vs constant weights; filing-date windows; excluding new listings.
- Question: how is `portfolio_gross_return` computed for a book like this? Are stock-specific returns capped, or are some holdings left out?

**P-03 · material · SA LP is a heavy option user.** Options were over 25% of reported value in 5 of 7 quarters (up to 72%). At March 31, 2026, put notional was $8.46B against a $3.86B stock book: SMH $2.04B, NVIDIA $1.57B, Oracle $1.07B, Broadcom $1.01B, AMD $0.97B, Micron $0.58B, TSMC $0.54B, ASML $0.49B.
- Question: flag option-heavy filers in the positioning overlays, since their 13F stock book overstates net long exposure?

**P-04 · material · Positions missing from one quarter.** The API's book for Sep 30, 2025 is 9% below the filing's stock rows ($2.04B vs $2.24B). Missing: Cipher Mining ($72M), Lumentum ($68M), Bloom Energy ($44M), Western Digital ($18M).
- Question: were these not mapped (dated CUSIP windows)?

**P-05 · question · The latest row is a full quarter.** `returns_window_end` is 2026-09-30, the latest row is flagged `is_partial_period = False`, and Berkshire's latest row matches a full rebuilt Q3 2026 to −0.6 points, like every other quarter. The worked example's `iloc[:-1]` drops a complete quarter.
- Question: drop rows by `is_partial_period` instead?

**P-06 · question · An amended quarter can't be retrieved.** Berkshire's March 31, 2025 book (filed May 15, amended Aug 14) can't be fetched with `as_of`: the amendment date returns the June 30 book, and the original filing date returns the December 31 book.
- Question: should `as_of` index books by the original filing date?

**P-07 · minor · Layers don't add up.** Quarterly layers are compounded separately, so the gross return differs from the sum of the four layers (SA LP up to 10 points, Berkshire up to 1.7), and `identity_residual` is empty.
- Question: is additive attribution coming?

**P-08 · minor · New listings have no decomposition at first.** CoreWeave had a gross return but no factor or residual split for months after its March 2025 IPO (+340% in Q2 2025, 8% of SA LP's book). The rebuild treats such returns as stock-specific.
- Question: how does the portfolio engine treat them?

**P-09 · minor · Placeholder tickers.** Bitfarms, renamed Keel Infrastructure, appears as `KEEL#1` and `KEEL_OLD`; `get_returns_decomposition` returns an empty table for both instead of an error. One June 2026 holding has no ticker or name (`BW-BBG00FNFPQH4`, $2.2M).
- Question: map these to a queryable symbol, and return an error for unknown tickers?

**P-10 · minor · Metadata option.** `search_tickers(include_metadata=True)` returns only a ticker column (3,419 rows), so sector and subsector ETFs needed 48 separate `get_metrics` calls.

**P-11 · minor · SDK digest.** `client.discover()` leaves out the 13F filer, fund, style and fundamentals methods and reports SDK 0.3.11 while 0.5.0 is installed.

**P-12 · note · Industry groups vs the AI value chain.** ERM3 puts AI-hosting bitcoin miners (CORZ, IREN, RIOT, CLSK, CIFR, HUT, BTDR, HIVE, WYFI) under financials (XLF/IYG) and CoreWeave, Nebius and Applied Digital under software (IGV). Expected for an industry model; it's why the value-chain classification is needed.

**P-13 · note · Early Berkshire history.** Berkshire's 2000–2004 quarters show filing dates 400+ days after quarter-end and a book jumping between about $5B and $40B, consistent with the note that pre-2004 history is less complete.


## New in v3

**P-14 · minor · Sector and subsector ETFs are not top-level fields of `get_metrics`.** They sit under `hedge_levels.L3.hedge_etfs`; reading `sector_etf` and `subsector_etf` at the top level returned nothing for all 73 tickers in Part 7. Part 8 reads them from `hedge_levels`.
- Question: add them as top-level fields, or document where they are? Together with P-10, this is the main obstacle to classifying the universe cheaply.

**P-15 · question · `get_fundamentals` cost of capital.** It returns a dict whose `rows` carry `beta_market`, `rf_rate`, `cost_of_equity`, `cost_of_debt`, `wacc` and `wacc_imputed`, and its `disclosures` mention book-value weights. Latest WACC: Microsoft 8.2%, Meta 8.4%, Amazon 8.4%, Alphabet 9.2%, NVIDIA 13.6%; Oracle's is empty. It uses a risk-free rate of 4.59%.
- Question: why is Oracle's WACC empty? Are book-value weights intended, given how far market values are above book for these companies?
- Evidence: `outputs/part6b/market_inputs.csv`, `notebooks/Part6b_Economic_leverage_fixed.ipynb` (cell 7).

**P-16 · question · The market hedge ratio as a beta.** `l1_market_hr` gives Oracle 2.71, NVIDIA 1.91, Meta 1.61 and Amazon 1.53. These look like short-window betas; for cost of capital they push Oracle's cost of equity to about 18%. Part 6b adjusts them toward 1 (Blume: 0.67 × raw + 0.33).
- Question: is there a longer-window beta for valuation work (`get_fundamentals` reports a `beta_source`)?

**P-17 · note · How ERM3 files the AI value chain.** From `hedge_levels` (Part 8): 6 of 8 AI-contracted hosts under IYG and one each under IAI and IGV; CoreWeave and Nebius under IGV; SanDisk, Western Digital and Seagate under RSPT; Babcock & Wilcox under XHB (homebuilders); Solaris Energy under XES (oil services); Amazon under XRT. Part 7 finds a shared stock-specific factor in five of these stages that the ETFs don't capture: the rest of the stage explains 0.34–0.52 of a member's ERM3 residual, against 0.03 at most for random baskets; it rose from 0.18 to 0.37 over the past year.
- Question: an AI value-chain layer, or reclassifying these names (Q-11)?
- Evidence: `outputs/part7/stage_test_vs_placebo.csv`, `outputs/part8/value_chain_map_v2.csv`.

**P-18 · minor · Empty tables instead of errors (as P-09).** `get_returns_decomposition` returned empty tables for `ABXL` and `CIMP`, both listed by `search_tickers`, as well as for `KEEL#1`.
- Question: drop symbols without data from `search_tickers`, or return an error that names the reason?
