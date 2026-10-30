# Part 7 findings (generated 2026-10-29, part7 v1)

## 1. Is there a shared value-chain factor inside ERM3's 'stock-specific' returns?

- Data-center hosts: median R-squared 0.52 (members 0.33 to 0.64) vs random baskets 0.00, 95th percentile 0.03; 10 of 10 members above it.
- GPU clouds: median R-squared 0.50 (members 0.50 to 0.50) vs random baskets 0.00, 95th percentile 0.02; 2 of 2 members above it.
- Private credit and alts: median R-squared 0.49 (members 0.09 to 0.60) vs random baskets 0.00, 95th percentile 0.02; 7 of 7 members above it.
- Foundry and equipment: median R-squared 0.43 (members 0.05 to 0.46) vs random baskets 0.00, 95th percentile 0.02; 5 of 5 members above it.
- Memory and storage: median R-squared 0.42 (members 0.26 to 0.50) vs random baskets 0.00, 95th percentile 0.02; 4 of 4 members above it.
- Bitcoin (control): median R-squared 0.38 (members 0.35 to 0.45) vs random baskets 0.00, 95th percentile 0.02; 3 of 3 members above it.
- Power and cooling: median R-squared 0.34 (members 0.13 to 0.46) vs random baskets 0.00, 95th percentile 0.02; 6 of 6 members above it.
- Other semis (control): median R-squared 0.20 (members 0.01 to 0.22) vs random baskets 0.00, 95th percentile 0.02; 3 of 4 members above it.
- Networking and optics: median R-squared 0.17 (members 0.01 to 0.34) vs random baskets 0.00, 95th percentile 0.02; 5 of 6 members above it.
- Servers: median R-squared 0.16 (members 0.10 to 0.22) vs random baskets 0.00, 95th percentile 0.02; 3 of 3 members above it.
- Banks: median R-squared 0.16 (members 0.02 to 0.23) vs random baskets 0.00, 95th percentile 0.02; 3 of 4 members above it.
- GPUs and custom chips: median R-squared 0.01 (members 0.00 to 0.05) vs random baskets 0.00, 95th percentile 0.02; 2 of 5 members above it.
- Hyperscalers: median R-squared 0.00 (members 0.00 to 0.03) vs random baskets 0.00, 95th percentile 0.03; 1 of 5 members above it.

## 2. Reclassification candidates

- ORCL (ERM3 subsector None): assigned Hyperscalers (R-squared 0.00), fits Power and cooling better (0.10).
- NVDA (ERM3 subsector None): assigned GPUs and custom chips (R-squared 0.01), fits Other semis (control) better (0.09).
- AVGO (ERM3 subsector None): assigned GPUs and custom chips (R-squared 0.00), fits Networking and optics better (0.06).
- MRVL (ERM3 subsector None): assigned GPUs and custom chips (R-squared 0.02), fits Networking and optics better (0.08).
- CRDO (ERM3 subsector None): assigned Networking and optics (R-squared 0.08), fits Power and cooling better (0.16).
- LUMN (ERM3 subsector None): assigned Networking and optics (R-squared 0.01), fits Data-center hosts better (0.06).
- MARA (ERM3 subsector None): assigned Bitcoin (control) (R-squared 0.35), fits Data-center hosts better (0.48).
- SEI (ERM3 subsector None): assigned Unmapped (R-squared nan), fits Power and cooling better (0.21).
- WYFI (ERM3 subsector None): assigned Unmapped (R-squared nan), fits Data-center hosts better (0.36).
- TE (ERM3 subsector None): assigned Unmapped (R-squared nan), fits Data-center hosts better (0.06).
- BW (ERM3 subsector None): assigned Unmapped (R-squared nan), fits Data-center hosts better (0.16).
- VSH (ERM3 subsector None): assigned Unmapped (R-squared nan), fits Other semis (control) better (0.15).
- Data-center hosts: median R-squared with the GPU clouds 0.14, with bitcoin 0.21.

## 3. Trend

- Average within-stage R-squared across AI stages by quarter: 2025Q1 0.28, 2025Q2 0.25, 2025Q3 0.18, 2025Q4 0.24, 2026Q1 0.27, 2026Q2 0.22, 2026Q3 0.37.

## 4. Stage factor returns (stock-specific, beyond ERM3)

- Memory and storage: +599.6% since Jan 2025; -36.0% from peak (2026-06-25); last 20 days -7.9%.
- Power and cooling: +82.4% since Jan 2025; -9.6% from peak (2026-10-07); last 20 days -2.0%.
- Networking and optics: +70.9% since Jan 2025; -32.5% from peak (2026-04-10); last 20 days -3.9%.
- GPU clouds: +62.9% since Jan 2025; -59.0% from peak (2026-04-14); last 20 days -23.6%.
- Servers: +56.7% since Jan 2025; -12.8% from peak (2026-09-17); last 20 days -8.1%.
- Foundry and equipment: +24.9% since Jan 2025; -24.9% from peak (2026-03-24); last 20 days -8.4%.
- Banks: +23.3% since Jan 2025; -8.7% from peak (2026-06-25); last 20 days -3.5%.
- GPUs and custom chips: +17.4% since Jan 2025; -12.1% from peak (2026-06-03); last 20 days -1.3%.
- Other semis (control): +11.8% since Jan 2025; -24.3% from peak (2026-06-22); last 20 days -0.1%.
- Data-center hosts: +7.8% since Jan 2025; -58.0% from peak (2025-10-15); last 20 days -23.7%.
- Hyperscalers: +1.9% since Jan 2025; -14.2% from peak (2025-09-10); last 20 days -2.7%.
- Private credit and alts: -44.6% since Jan 2025; -45.0% from peak (2025-01-02); last 20 days -0.2%.
- Bitcoin (control): -65.0% since Jan 2025; -74.8% from peak (2025-04-22); last 20 days -19.7%.

## 5. SA LP

- June 30 book by stage: Memory and storage 55.8%, Data-center hosts 11.3%, GPU clouds 9.8%, Power and cooling 9.4%, Foundry and equipment 6.3%, Unmapped 4.6%, Other semis (control) 2.9%.
- Stage factors explain 83% of the book's stock-specific variance since Jan 2025 and 89% over the last 6 months (book held at June 30 weights).

## 6. What this means for ERM3

- Where a stage's members sit well above the placebo, ERM3's residual for those names contains a common factor that its sector and subsector ETFs do not capture. That is the case for an AI value-chain layer, or for re-mapping the names that fit another stage better.
- Next: Part 8 combines these stage factors, the Part 5 stress monitor and the Part 6b leverage figures into the daily tracker.
