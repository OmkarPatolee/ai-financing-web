# Data problems (curated)

**P-01 · material** — The API's 13F books and returns cover stock rows only; option rows are left out. mapped_share equals API book / total 13F value (including option notional) to within 0.000 in every SA LP quarter.
  - Evidence: 2024-12-31: 1.000 vs 1.000; 2025-03-31: 0.543 vs 0.543; 2025-06-30: 0.518 vs 0.518; 2025-09-30: 0.493 vs 0.493; 2025-12-31: 0.709 vs 0.709; 2026-03-31: 0.282 vs 0.282; 2026-06-30: 0.996 vs 0.996
  - Question: Confirm. For heavy option users, could the portfolio rows carry call and put notional so users see what is left out?

**P-02 · material** — SA LP is a heavy option user: options were over 25% of reported value in 5 of 7 quarters. At 2026-03-31, put notional was 2.2x the stock book.
  - Evidence: 2024-12-31: calls $0.00B, puts $0.00B, stock $0.25B; 2025-03-31: calls $0.46B, puts $0.00B, stock $0.55B; 2025-06-30: calls $0.45B, puts $0.57B, stock $1.10B; 2025-09-30: calls $1.01B, puts $0.89B, stock $2.24B; 2025-12-31: calls $1.59B, puts $0.01B, stock $3.91B; 2026-03-31: calls $1.36B, puts $8.46B, stock $3.86B; 2026-06-30: calls $0.07B, puts $0.01B, stock $20.17B
  - Question: The 13F stock book overstates SA LP's net long exposure in those quarters. Flag option-heavy filers in the overlays?

**P-03 · material** — API book for 2025-09-30 is -9% versus the filing's stock rows ($2.04B vs $2.24B).
  - Evidence: Stock rows in the filing with no match in the API book: BLOOM ENERGY CORP ($44M); CIPHER MINING INC ($72M); LUMENTUM HLDGS INC ($68M); WESTERN DIGITAL CORP ($18M)
  - Question: Were these positions not mapped (dated CUSIP windows)?

**P-04 · question** — The API's returns window ends 2026-09-30, and the latest row (book 2026-06-30) is flagged is_partial_period=False, so it covers a full quarter. The worked example drops it with iloc[:-1].
  - Evidence: Rebuilt full-quarter return vs API latest row: Berkshire -0.6%, SA LP -22.9% difference
  - Question: Should the example drop rows by is_partial_period instead of always dropping the last row?

**P-05 · minor** — For amended books, filing_date holds the amendment date. Using it as as_of returned the next quarter (Berkshire's 2025-03-31 book, amended 2025-08-14, came back as the 2025-06-30 book). This notebook uses original_filing_date instead.
  - Evidence: Mismatches this run with original_filing_date: [{'book': datetime.date(2025, 3, 31), 'as_of': datetime.date(2025, 5, 15), 'returned': datetime.date(2024, 12, 31)}]
  - Question: Should filing_date default to the original filing, as in your planned enhancement?

**P-06 · minor** — Quarterly layers are compounded separately, so gross return differs from the sum of the four layers (SA LP up to 10 points a quarter, Berkshire up to 1.7), and identity_residual is empty.
  - Evidence: Part 2 diagnostics. Daily rebuild vs API gross: mean |diff| SA LP 22.66%, Berkshire 0.60% a quarter.
  - Question: Is additive attribution (or a populated identity_residual) coming?

**P-07 · minor** — get_returns_decomposition gave no usable data for 2 ticker(s): KEEL#1, KEEL_OLD. For KEEL#1 it returned an empty table rather than an error, which stopped Part 2.
  - Evidence: KEEL#1: ValueError: empty or unexpected response (columns: []); KEEL_OLD: ValueError: empty or unexpected response (columns: [])
  - Question: Return an error for unknown tickers? Which symbol should users query for Keel Infrastructure (formerly Bitfarms)?

**P-08 · minor** — Bitfarms, renamed Keel Infrastructure, appears as two placeholder tickers, KEEL#1 and KEEL_OLD; one June 2026 holding has no ticker or name (BW-BBG00FNFPQH4, $2.2M).
  - Evidence: Part 2 books
  - Question: Map these to a queryable symbol?

**P-09 · minor** — search_tickers(include_metadata=True) returns only a ticker column (3,419 rows), so sector and subsector ETFs had to come from 48 separate get_metrics calls.
  - Evidence: Part 2, cell 10
  - Question: Is the metadata option working?

**P-10 · note** — ERM3 puts AI-hosting bitcoin miners (CORZ, IREN, RIOT, CLSK, CIFR, HUT, BTDR, HIVE, WYFI) under financials (XLF/IYG) and CoreWeave, Nebius and Applied Digital under software (IGV). Expected for an industry model; it is why the value-chain classification is needed.
  - Evidence: Part 2: sa_lp_ticker_sector_map.csv
  - Question: None; input to the classification work.

**P-11 · minor** — client.discover() leaves out the 13F filer, fund, style and fundamentals methods and reports SDK 0.3.11 while 0.5.0 is installed.
  - Evidence: Part 1
  - Question: Update the discover() digest?

**P-12 · note** — Berkshire's earliest quarters (2000-2004) show filing dates 400+ days after quarter-end and the book jumping between about $5B and $40B, in line with the email's note that pre-2004 history is less complete.
  - Evidence: Part 2: berkshire_quarter_diagnostics.csv
  - Question: None; outside the analysis window.
