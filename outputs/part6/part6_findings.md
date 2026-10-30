# Part 6 findings (generated 2026-10-29, part6 v1)

## 1. Leases signed but not yet commenced (undiscounted)

- AMZN: $75.0B (2025-09-30) -> $96.4B (2025-12-31) -> $106.3B (2026-03-31) -> $137.2B (2026-06-30)
- GOOGL: $58.5B (2025-12-31) -> $75.6B (2026-03-31) -> $85.2B (2026-06-30) -> $130.5B (2026-09-30)
- META: $103.8B (2025-12-31) -> $182.9B (2026-03-31) -> $279.0B (2026-06-30) -> $355.7B (2026-09-30)
- MSFT: $155.1B (2025-12-31) -> $196.6B (2026-03-31) -> $329.1B (2026-06-30) -> $364.6B (2026-09-30)

## 2. Reported vs economic leverage, base case

- META: debt $83.7B reported vs $354.3B economic; Debt/EBITDA 0.80x vs 3.40x (gap +2.59x); rating AAA vs AA; WACC 12.14% vs 12.07% (-7 bp).
- MSFT: debt $106.5B reported vs $381.6B economic; Debt/EBITDA 0.53x vs 1.89x (gap +1.37x); rating AAA vs AAA; WACC 9.73% vs 9.64% (-9 bp).
- AMZN: debt $146.8B reported vs $347.7B economic; Debt/EBITDA 0.87x vs 2.06x (gap +1.19x); rating AAA vs AAA; WACC 11.73% vs 11.59% (-14 bp).
- ORCL: debt $126.9B reported vs $161.7B economic; Debt/EBITDA 3.91x vs 4.98x (gap +1.07x); rating A vs A-; WACC 14.87% vs 14.78% (-9 bp).
- GOOGL: debt $129.8B reported vs $244.4B economic; Debt/EBITDA 0.70x vs 1.32x (gap +0.62x); rating AAA vs AAA; WACC 10.91% vs 10.87% (-4 bp).
- NVDA: debt $33.4B reported vs $44.3B economic; Debt/EBITDA 0.17x vs 0.22x (gap +0.05x); rating AAA vs AAA; WACC 13.99% vs 13.99% (-0 bp).

## 3. Stress cases

- base: highest economic Debt/EBITDA ORCL 4.98x; average WACC gap -7 bp.
- moderate: highest economic Debt/EBITDA ORCL 5.54x; average WACC gap -1 bp.
- severe: highest economic Debt/EBITDA ORCL 6.68x; average WACC gap +12 bp.

## 4. Caveats

- Leases not yet commenced are discounted with a 15-year level-payment assumption starting in 2.0 years (Amazon uses its own payment table); the filings give ranges of 1 to 30 years.
- Guarantees and backstops are maximum exposures, probability-weighted by scenario (5% / 15% / 35%); these weights are assumptions.
- Project debt that a lease already services (Hyperion, El Paso, Vantage, Project Jupiter) is not added, to avoid double counting.
- Leases not yet commenced are counted against today's EBIT, but they come with revenue (for Oracle, the OpenAI contract) that is not in today's earnings. The economic view is the case where that revenue does not arrive; it is a stress lens, not a rating forecast.
- EBITDA shocks apply the draft's AI-demand cases to total EBITDA, a simplification.
- Cost of debt = risk-free + a spread from a synthetic rating on EBIT / interest (approximately Damodaran's table), plus the scenario's spread shock; added lease-like debt carries imputed interest at the company's lease discount rate.
