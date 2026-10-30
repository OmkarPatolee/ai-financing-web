# Part 2b findings (generated 2026-10-29, part2b v1)

## 1. What the API's 13F book is

- The API's books and returns use **stock rows only**. Option rows are left out, and `mapped_share` is the API book divided by the 13F's total value including option notional.
- SA LP used options heavily: options were more than 25% of reported value in 5 of 7 quarters (up to 72%). At 2026-03-31, put notional was $8.5B against a $3.9B stock book (2.2x).

- Largest puts at 2026-03-31: VANECK ETF TRUST $2.04B, NVIDIA CORPORATION $1.57B, ORACLE CORP $1.07B, BROADCOM INC $1.01B, ADVANCED MICRO DEVICES INC $0.97B, MICRON TECHNOLOGY INC $0.58B, TAIWAN SEMICONDUCTOR MANUFAC $0.54B, ASML HLDG NV N Y REGISTRY $0.49B.

## 2. Fund vs ETF replicating portfolio, rebuilt daily (stock book only)

- **report-date clock**, 2025-01-02 to 2026-09-30: stock book +217.2%, ETF replica +115.0%, relative +47.5%; tracking error 46% a year; worst drawdown -49%.
- **filing-date clock**, 2025-02-13 to 2026-10-28: stock book +87.4%, ETF replica +80.2%, relative +4.0%; tracking error 45% a year; worst drawdown -49%.
- After the API's window (2026-10-01 to 2026-10-28), the June book held by a copycat returned -15.3% against -6.1% for its ETF replica; stock-specific -9.6%.

## 3. Method check and the latest quarter

- Berkshire: the daily rebuild differs from the API's quarterly gross return by 0.60% a quarter on average (market layer 0.42%).
- SA LP: average difference 22.66% a quarter.
- The latest row (book 2026-06-30) matches a full rebuilt quarter to -0.6% for Berkshire and -22.9% for SA LP, and the API's returns window ends 2026-09-30.

## 4. Data problems

- 12 curated items; the material ones:
  - P-01: The API's 13F books and returns cover stock rows only; option rows are left out. mapped_share equals API book / total 13F value (including option notional) to within 0.000 in every SA LP quarter.
  - P-02: SA LP is a heavy option user: options were over 25% of reported value in 5 of 7 quarters. At 2026-03-31, put notional was 2.2x the stock book.
  - P-03: API book for 2025-09-30 is -9% versus the filing's stock rows ($2.04B vs $2.24B).

## 5. What it means for the project

- For option users, a 13F-based fund chart shows the stock book, not the fund. The positioning overlays should report option notional next to stock weights and flag heavy option users.
- The filing-date clock is the honest version for any 'follow the fund' claim; the report-date clock is for skill.
- The financing-web names in SA LP's book are where October's neocloud selloff shows up; this daily panel is the first piece of the daily tracker.
