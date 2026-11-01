# Backlog

Open items, highest priority first. When an item is done, cut it from here and paste it at the top of `ledger.md` with the date, the evidence and the result. Items keep their IDs.

## This week

- [ ] **B-29 · Send Conrad the findings report, the AI-layer memo and the repository link** before the call (`data_problems_v3.md` is in the repository).
- [ ] **B-15 · Monday call, Nov 2**: walk through `findings_summary.md`, the Part 8 dashboard and the open questions below; get answers to Q-08 to Q-12.
  Done when: his answers are in the ledger and the items below are re-prioritised.

## Next

- [ ] **B-30 · Q3 2026 13F refresh.** The Sep 30 books are due by Nov 14. Rerun Part 8 after Nov 16 to see which funds cut AI exposure before the October selloff, and add any filers Conrad wants tracked.
- [ ] **B-31 · Daily run.** Default until Conrad decides: run Part 8 by hand every Monday before the call, daily in a selloff (`RUNBOOK.md`, section 3). Options for him: keep it manual, schedule it, or build the Dagster asset in B-20. About $0.45 a day with the placebo and metadata switched off. Keep one `tracker_<date>.json` and dashboard per run in `daily/<date>/`.
- [ ] **B-33 · Next leverage refresh (Part 6c)**: around Dec 21, 2026 (after NVIDIA's and Oracle's 10-Qs), then Mar 22, Jun 21 and Sep 20, 2027. Paste the printed block into Part 8's cell 3 and set `LEVERAGE_ASOF`.
- [ ] **B-38 · AI-layer pilot** (if Conrad approves the memo, Q-11): out-of-sample test of the five stage factors, hedge-error and variance reduction, SA LP attribution with the layer. About two weeks.
- [ ] **B-34 · Taxonomy gaps.** 11 deals have no size (D05, D07, D12, D13, D17, D19, D27, D28, D32, D36, D38), so they count as $0 in the stressed-deal dollars and in the dependency totals. 14 deals are not confirmed in a party's own filing; the four bond deals (D22 to D25) are quick to confirm from 8-Ks. The Ares newsletter's 32 financings still need checking against the taxonomy (need the PDF from Conrad).
- [ ] **B-18 · Reconcile the value-chain map** (14 stages, 69 companies in `outputs/part8/value_chain_map_v2.csv`) with the 11 classes in Conrad's project email.
- [ ] **B-19 · Classify the ERM3 universe** with Part 7's method: stage, intensity and start date for every stock, each with its source and date. Start with the members of SMH, SOXX, IGV, IYG, RSPT and IYJ.

## Later (from the project plan)

- [ ] **B-20 · Daily tracker as a Dagster asset** writing one JSON file per day. Part 8 holds the logic.
- [ ] **B-22 · Dashboard on Next.js/Vercel**, internal only. Part 8's HTML page is the prototype.
- [ ] **B-35 · Credit data** (Q-07): bond yields for the high-yield AI issuers (CoreWeave, TeraWulf, Cipher and others) next to the ERM3 stress panel.

## Open data questions

Move each one to the ledger with Conrad's answer. Details and evidence are in `data_problems_v3.md`.

- [ ] **Q-01 · Layers don't add up for SA LP** (P-07). Gross return differs from the sum of the four layers by 2–10 points a quarter, and `identity_residual` is empty. Is additive attribution coming?
- [ ] **Q-02 · Latest quarter** (P-05). The latest row has `is_partial_period = False`, but the worked example drops it. Keep it?
- [ ] **Q-03 · SA LP's returns vs its holdings** (P-02). Rebuilt from the API's own holdings and daily returns, SA LP misses by 22.7 points a quarter, all in the stock-specific layer. How is `portfolio_gross_return` computed?
- [ ] **Q-04 · Options** (P-01, P-03). The 13F books are stock-only. Should option-heavy filers be flagged in the positioning overlays?
- [ ] **Q-05 · SDK docs** (P-11). `client.discover()` leaves out the 13F filer, fund, style and fundamentals methods.
- [ ] **Q-06 · Unmapped holdings** (P-09). `KEEL#1` and one holding with no ticker.
- [ ] **Q-07 · Credit data.** Stay equity-only, or add bond yields for the high-yield AI issuers (B-35)?
- [ ] **Q-08 · Beta for cost of capital** (P-16). ERM3's market hedge ratio gives Oracle 2.71 and NVIDIA 1.91. Use it, adjust it toward 1 (as Part 6b does), or use a longer window?
- [ ] **Q-09 · Which WACC view to lead with.** If the market sees only reported debt, recognising the leases raises Oracle's WACC by 104 bp. If it already prices them, economic WACC is lower than reported for every company (Meta −100 bp). Leverage and coverage don't depend on this choice.
- [ ] **Q-10 · `get_fundamentals`** (P-15). Its WACC is empty for Oracle, and it uses book-value weights. Intended?
- [ ] **Q-11 · An AI layer in ERM3?** Part 7 finds a shared stock-specific factor in the hosts, GPU clouds, memory, equipment and power stages that ERM3's ETFs don't capture (P-17). A new layer, or reclassifying names?
- [ ] **Q-12 · Daily run and budget** (B-31).
