# Part 6b findings (generated 2026-10-29, part6b v1)

## 1. Leases signed but not yet commenced (undiscounted)

- AMZN: $75.0B (2025-09-30) -> $96.4B (2025-12-31) -> $106.3B (2026-03-31) -> $137.2B (2026-06-30)
- GOOGL: $58.5B (2025-12-31) -> $75.6B (2026-03-31) -> $85.2B (2026-06-30) -> $130.5B (2026-09-30)
- META: $103.8B (2025-12-31) -> $182.9B (2026-03-31) -> $279.0B (2026-06-30) -> $355.7B (2026-09-30)
- MSFT: $155.1B (2025-12-31) -> $196.6B (2026-03-31) -> $329.1B (2026-06-30) -> $364.6B (2026-09-30)
- ORCL: $248.0B (2025-11-30) -> $261.0B (2026-02-28) -> $260.0B (2026-05-31) -> $288.0B (2026-08-31)

## 2. Reported vs economic leverage, base case

- ORCL: debt $126.9B reported vs $328.6B economic; Debt/EBITDA 3.91x vs 10.12x (gap +6.21x); rating A vs B-; WACC 12.80% vs 13.84% (+104 bp; -81 bp if the market already prices the leases).
- META: debt $83.7B reported vs $354.3B economic; Debt/EBITDA 0.80x vs 3.40x (gap +2.59x); rating AAA vs AA; WACC 11.25% vs 11.01% (-24 bp; -100 bp if the market already prices the leases).
- MSFT: debt $106.5B reported vs $381.6B economic; Debt/EBITDA 0.53x vs 1.89x (gap +1.37x); rating AAA vs AAA; WACC 9.70% vs 9.60% (-10 bp; -36 bp if the market already prices the leases).
- AMZN: debt $146.8B reported vs $347.7B economic; Debt/EBITDA 0.87x vs 2.06x (gap +1.19x); rating AAA vs AAA; WACC 11.00% vs 10.88% (-12 bp; -45 bp if the market already prices the leases).
- GOOGL: debt $129.8B reported vs $244.4B economic; Debt/EBITDA 0.70x vs 1.32x (gap +0.62x); rating AAA vs AAA; WACC 10.48% vs 10.43% (-5 bp; -18 bp if the market already prices the leases).
- NVDA: debt $33.4B reported vs $44.3B economic; Debt/EBITDA 0.17x vs 0.22x (gap +0.05x); rating AAA vs AAA; WACC 12.59% vs 12.59% (-0 bp; -2 bp if the market already prices the leases).

## 3. Stress cases

- base: highest economic Debt/EBITDA ORCL 10.12x; average WACC gap +9 bp.
- moderate: highest economic Debt/EBITDA ORCL 11.25x; average WACC gap +39 bp.
- severe: highest economic Debt/EBITDA ORCL 13.53x; average WACC gap +53 bp.

## 4. Caveats

- Leases not yet commenced are discounted with a 15-year level-payment assumption starting in 2.0 years (Oracle: its own 17 years from 1.5 years; Amazon: its payment table); see pv_sensitivity for 10-20 years.
- Cost of equity uses Blume-adjusted ERM3 market betas; raw betas are in the results.
- NVIDIA: its third-party data-center leases and its $108.5B guarantee may cover the same obligations; both are counted here until the printed filing text shows otherwise.
- Guarantees and backstops are maximum exposures, probability-weighted by scenario (5% / 15% / 35%); these weights are assumptions.
- Project debt that a lease already services (Hyperion, El Paso, Vantage, Project Jupiter) is not added, to avoid double counting.
- Leases not yet commenced are counted against today's EBIT, but they come with revenue (for Oracle, the OpenAI contract) that is not in today's earnings. The economic view is the case where that revenue does not arrive; it is a stress lens, not a rating forecast.
- EBITDA shocks apply the draft's AI-demand cases to total EBITDA, a simplification.
- Cost of debt = risk-free + a spread from a synthetic rating on EBIT / interest (approximately Damodaran's table), plus the scenario's spread shock; added lease-like debt carries imputed interest at the company's lease discount rate.
