# Memo: adding an AI value-chain layer to ERM3

**To:** Conrad Gann, CEO, Blue Water Macro Corp.
**From:** Omkar Patole, Quantitative Research Intern
**Date:** October 30, 2026
**PDF version:** `reports/Memo_AI_value_chain_layer_for_ERM3_2026-10-30.pdf`

**Recommendation.** Pilot a fourth ERM3 layer, an AI value-chain layer, for the five stages where the evidence is strong:
- data-center hosts;
- GPU clouds;
- semiconductor equipment;
- memory and storage;
- power and cooling.

Do not add it for GPUs or hyperscalers, whose shared moves ERM3's existing ETFs already capture. In the meantime, reassign the few clearly misfiled names. Validate the layer out of sample before it reaches production.

## 1. The problem

ERM3 explains each stock with three ETF layers: market, sector and subsector. For much of the AI infrastructure chain, the subsector ETF describes a company's original industry rather than its AI business, so whatever the ETFs miss lands in the stock-specific (residual) layer.

| Companies | What they do in AI | ERM3 subsector ETF |
|---|---|---|
| Core Scientific, IREN, Cipher, TeraWulf, Hut 8, WhiteFiber | Host GPU data centers under signed AI leases | IYG (financial services) |
| Galaxy Digital | Hosts CoreWeave at its Helios campus | IAI (broker-dealers) |
| CoreWeave, Nebius, Applied Digital | GPU clouds and AI data centers | IGV (software) |
| SanDisk, Western Digital, Seagate | Storage for AI data centers | RSPT (equal-weight technology) |
| Babcock & Wilcox | Power plants for AI data centers | XHB (homebuilders) |
| Solaris Energy | On-site power for data centers | XES (oil services) |
| Amazon | Hyperscaler | XRT (retail) |

## 2. The evidence

For each company, the test measures the share of its daily ERM3 residual, since January 2025, explained by the average residual of the *other* companies in its stage. It is leave-one-out, so a company never explains itself. The benchmark is the same statistic for 200 random baskets of the same size, drawn from 50 random ERM3 stocks.

| Stage | Members | Shared factor (median) | Random baskets (95th percentile) |
|---|---|---|---|
| Data-center hosts | 10 | 0.52 | 0.03 |
| GPU clouds | 2 | 0.50 | 0.02 |
| Semiconductor equipment | 5 | 0.43 | 0.02 |
| Memory and storage | 4 | 0.42 | 0.02 |
| Power and cooling | 6 | 0.34 | 0.02 |
| Networking and optics | 6 | 0.17 | 0.02 |
| Servers | 3 | 0.16 | 0.02 |
| GPUs and custom chips | 5 | 0.01 | 0.02 |
| Hyperscalers | 5 | 0.00 | 0.03 |
| Controls: other semiconductors / bitcoin / banks | 4 / 3 / 4 | 0.20 / 0.38 / 0.16 | 0.02 |

Three checks:
- **It isn't just semiconductors.** GPU makers share nothing beyond SMH (0.01), and non-AI semiconductors share less (0.20) than AI equipment (0.43) or memory (0.42).
- **It isn't bitcoin.** The hosts move with each other (0.52) more than with bitcoin (0.21) or the GPU clouds (0.14). Hosts with signed AI tenants lean toward the GPU clouds and the remaining miners toward bitcoin, so the daily tracker keeps the two apart.
- **It is getting stronger.** The average across AI stages rose from 0.18 in Q3 2025 to 0.37 in Q3 2026 (hosts 0.76, GPU clouds 0.68, memory 0.59). The average pairwise residual correlation of the 46 AI-stage companies reached 0.22 in early October, against at most 0.04 for random baskets.

## 3. Why it matters

- **Hedging.** A host hedged with SPY, XLF and IYG keeps about half of its residual variance in a factor shared with the other hosts.
- **Risk.** ERM3 treats residuals as independent. At an average pairwise correlation of about 0.2, a 20-name equal-weighted book of AI names has about 2.2 times the residual volatility that independence implies (variance ratio 1 + 19 × 0.2 = 4.8).
- **Attribution.** The stage factors explain 83% of the stock-specific variance of SA LP's June 30 book (89% over the last six months), mostly the memory stage. That stage is up 600% stock-specific since January 2025. Fund-vs-ETF comparisons of AI-concentrated funds will overstate selection skill in the same way.
- **Monitoring.** Over the 20 trading days to October 28, the hosts lost 23% and the GPU clouds 24% stock-specific. A layer would make such group moves visible in the core product.

## 4. Design options

| Option | How | For | Against |
|---|---|---|---|
| A. Analytical layer (recommended for the pilot) | Stage factor = basket of members' L3 residuals (cap- or equal-weighted; leave-one-out for each member's own exposure); 252-day rolling beta; L4 residual reported, so layers stay additive | Works for every stage; no tradable instrument needed | Not hedgeable with a single ETF; baskets need maintenance |
| B. Tradable proxies | A liquid thematic ETF where one tracks a stage (to test: a bitcoin-miners ETF, a data-center infrastructure ETF) | Hedgeable; consistent with ERM3's ETF design | Few pure ETFs; composition drift; liquidity |
| C. Reassign subsectors | Move clearly misfiled names (Babcock & Wilcox, Solaris Energy) | Simple | Fixes only a handful of names |

The recommended combination:
- option A for the five stages;
- option C for the clear misfits now;
- option B only where a liquid ETF passes the same test.

## 5. Membership rules

Each company gets four fields:
- a **stage**;
- an **intensity**: the share of revenue, contracted capacity or backlog from AI;
- a **start date**: when its AI contract or pivot began, so earlier history isn't classified with hindsight;
- a **source**.

The current map is in `outputs/part8/value_chain_map_v2.csv`. Review it quarterly.

## 6. Pilot (about two weeks) and acceptance tests

- **Out of sample:** estimate stage betas on 2025 and test on 2026, then repeat with rolling windows.
- **Acceptance:** median out-of-sample share above 0.20 and at least five times the random-basket 95th percentile, in at least three of the last four quarters.
- **Benefit:** the reduction in residual variance and hedge error for each stage's members; SA LP's attribution rerun with the layer.
- **Stability:** membership changes per quarter, and cap- vs equal-weighted baskets.

## 7. Risks and limits

- **Small stages.** The GPU clouds have two members today.
- **Regime dependence.** The factor is strongest in selloffs, so report it by quarter.
- **Hindsight.** Classifying 2025 with 2026 knowledge inflates in-sample results; start dates fix this.
- **Overlap.** Miners and hosts share a bitcoin component, so they stay separate stages.
- **Scope.** Private companies (OpenAI, Anthropic, xAI, Crusoe) are not in ERM3; the layer covers listed exposure only.

## 8. By-product: alternative asset managers

The seven private-credit and alternative managers share a factor of 0.49 inside IAI, unrelated day to day to any AI stage. The same method could give them their own group.

## Decisions requested

1. Approve the pilot for the five stages.
2. Choose cap- or equal-weighted stage baskets (the pilot will test both).
3. Decide who owns the membership data and how often it is reviewed.
4. Reassign the clear misfits in the meantime.

Evidence: `notebooks/Part7_AI_value_chain_classification.ipynb`; `outputs/part7/stage_test_vs_placebo.csv`, `stage_r2_by_company.csv`, `stage_r2_by_quarter.csv`; `outputs/part8/value_chain_map_v2.csv`, `ai_co_movement.csv`.
