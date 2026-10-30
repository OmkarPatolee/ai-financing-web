# Monday notes (generated 2026-10-29, notebook part2 v1)


## SA LP's latest 13F book (top 8)

- SNDK (Sandisk Corporation): 28.1%, ERM3 subsector ETF RSPT
- MU (Micron Technology, Inc.): 27.6%, ERM3 subsector ETF SMH
- BE (Bloom Energy Corporation Class A): 9.4%, ERM3 subsector ETF IYJ
- TSM (TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD): 6.3%, ERM3 subsector ETF SMH
- NBIS (Nebius Group N.V. Class A): 6.1%, ERM3 subsector ETF IGV
- CRWV (CoreWeave, Inc. Class A): 3.7%, ERM3 subsector ETF IGV
- CORZ (Core Scientific Inc): 3.3%, ERM3 subsector ETF IYG
- STM (STMicroelectronics N.V.): 2.9%, ERM3 subsector ETF SMH

## Bridges to the financing-web thread

- 14.3% of the latest book is in public companies on the Ares chart: NBIS 6.1%, CRWV 3.7%, APLD 2.3%, IREN 2.1%
- 37.4% is in names Burry says he is short: MU 27.6%, NBIS 6.1%, CRWV 3.7%

## Data problems logged

- 58 items: material 4, minor 46, question 7, info 1

- [material] portfolio returns: sa_lp: gross return and the sum of the four layers differ by up to 10.2% in a quarter (mean 6.7%)
- [material] coverage: sa_lp: mapped_share below 0.90 in 5 quarter(s), lowest 0.28
- [question] book size: sa_lp: 13F book grew 5.2x in the quarter to 2026-06-30 ($20.2B)
- [question] latest quarter: sa_lp: the latest row (book 2026-06-30) has is_partial_period=False, but Conrad's example drops the last row as an open quarter
- [material] coverage: berkshire: mapped_share below 0.90 in 28 quarter(s), lowest 0.67
- [question] book size: berkshire: 13F book grew 11.0x in the quarter to 2001-12-31 ($8.6B)
- [question] book size: berkshire: 13F book grew 3.6x in the quarter to 2003-12-31 ($32.1B)
- [question] latest quarter: berkshire: the latest row (book 2026-06-30) has is_partial_period=False, but Conrad's example drops the last row as an open quarter
- [question] holdings: berkshire: as_of=2025-08-14 returned report_date 2025-06-30 00:00:00 instead of 2025-03-31
- [material] options: sa_lp: 13F filings include option rows, up to 72% of reported value (calls and puts are reported at the underlying's notional)
- [question] book size: sa_lp: API total_aum_usd differs from the EDGAR information-table total by more than 2% in 5 quarter(s)