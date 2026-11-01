# Paste over LEVERAGE_PANEL and LNYC_SERIES in Part 8 cell 3. From Part 6c, run 2026-10-31.
LEVERAGE_PANEL = pd.DataFrame([   # Part 6c, base case (severe-case rating in its own column); refresh after each 10-Q season
    ("ORCL", 126.9, 328.6, 3.91, 10.12, 4.52, 1.39, "A", "B-", "CCC", +107),
    ("META", 83.7, 354.3, 0.80, 3.40, 177.98, 6.57, "AAA", "AA", "A-", -24),
    ("MSFT", 106.5, 381.6, 0.53, 1.89, 55.60, 11.48, "AAA", "AAA", "AA", -10),
    ("AMZN", 195.8, 420.2, 1.07, 2.29, 34.75, 8.71, "AAA", "AAA", "A", -13),
    ("GOOGL", 129.8, 244.4, 0.70, 1.32, 487.50, 32.01, "AAA", "AAA", "AAA", -5),
    ("NVDA", 33.4, 74.5, 0.17, 0.37, 774.82, 90.46, "AAA", "AAA", "AAA", -2)],
    columns=["company", "debt_reported_bn", "debt_economic_bn", "debt_ebitda_reported", "debt_ebitda_economic",
             "ebit_interest_reported", "ebit_interest_economic", "rating_reported", "rating_economic", "rating_severe", "wacc_change_bp"])
LNYC_SERIES = {                   # leases signed but not yet commenced, $B, from the 10-Q/10-K text (Part 6c)
    "AMZN": {"2025-12-31": 96.4, "2026-03-31": 106.3, "2026-06-30": 137.2, "2026-09-30": 164.9},
    "GOOGL": {"2025-12-31": 58.5, "2026-03-31": 75.6, "2026-06-30": 85.2, "2026-09-30": 130.5},
    "META": {"2025-12-31": 103.8, "2026-03-31": 182.9, "2026-06-30": 279.0, "2026-09-30": 355.7},
    "MSFT": {"2025-12-31": 155.1, "2026-03-31": 196.6, "2026-06-30": 329.1, "2026-09-30": 364.6},
    "ORCL": {"2025-11-30": 248.0, "2026-02-28": 261.0, "2026-05-31": 260.0, "2026-08-31": 288.0}}
