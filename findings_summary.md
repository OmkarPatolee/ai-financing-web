# Findings so far (October 31, 2026)

Internal. Market data through October 28, 2026; filings through October 30, 2026 (leverage refreshed with Part 6c on October 31). Each finding names the notebook output it comes from; the ledger has the full history.

## 1. Most of the hidden leverage is signed leases that haven't started

Leases signed but not yet commenced, read from the 10-Q and 10-K text, total about **$1.30 trillion** at five companies, plus $45B at NVIDIA. For the four that report on calendar quarters, the total went from $414B at December 2025 to $1,016B at September 30, 2026.

| Company | Leases not yet commenced (latest) | Dec 2025 |
|---|---|---|
| Microsoft (Sep 30) | $364.6B | $155.1B |
| Meta (Sep 30) | $355.7B | $103.8B |
| Oracle (Aug 31) | $288.0B | $248.0B (Nov 30) |
| Amazon (Sep 30) | $164.9B | $96.4B |
| Alphabet (Sep 30) | $130.5B | $58.5B |
| NVIDIA (Jul 26) | $45.0B ($25B own use, $20B to be reassigned) | n/a |

Treated as debt (present value, research-draft framework, base case), Debt/EBITDA rises from 3.9x to 10.1x at Oracle, 0.8x to 3.4x at Meta, 0.5x to 1.9x at Microsoft, 1.1x to 2.3x at Amazon, 0.7x to 1.3x at Alphabet and 0.2x to 0.4x at NVIDIA. On a synthetic rating from interest coverage, Oracle falls from A to B− (CCC in the draft's severe case); Meta from AAA to AA; the others stay AAA. WACC moves only for Oracle (+107 bp); for the others the equity is so large that the change is under 25 bp. Amazon's reported debt rose to $181.3B at September 30 from $133.3B at June 30.
Evidence: `outputs/part6c/` (`company_dashboard_base.csv`, `economic_leverage_results.csv`, `pv_sensitivity.csv`).

## 2. Guarantees and backstops are growing fast, and they point back to OpenAI

- **NVIDIA:** a guarantee capped at **$105B** (Aug 2026) supporting an OpenAI affiliate's leases for 4.25 GW at SB Energy's PORTS campus, with an option for 3.8 GW more; $3.5B of guarantees for AI-cloud partners' leases; $36B of agreements to buy capacity back from AI clouds; $45B of data-center leases not yet commenced, $20B of them to be handed to third parties.
- **Alphabet:** data-center backstop obligations of $75.7B at Sep 30 ($48.0B executed, $27.7B still to be put in place), plus $16.2B of guarantees: $91.9B in all, against $22.6B at Dec 2025.
- **Meta:** maximum exposure to its data-center ventures $68.4B, including $41.5B of residual value guarantees (Dec 2025: $46.0B and $28.1B).
- **Broadcom** about $29B backstop of a customer's AI-rack leases; **AMD** $4.1B of lease guarantees; **Oracle** $3.3B guarantee of a landlord's borrowing.

OpenAI is the customer or end user on about $766B of the contracts and leases in the taxonomy, before NVIDIA's guarantee. Oracle is the most exposed listed company: tenant on $56B of project loans, provider under a reported $300B OpenAI contract, market value about $416B.
Evidence: `outputs/part6c/filing_extracts.csv`, `outputs/part8/taxonomy_v1_2.xlsx`, `outputs/part5/ai_lab_dependency.csv`.

## 3. The stress is in the borrowers that build, not in the large cloud companies

On October 28, 39 of the 69 value-chain companies were under stock-specific stress. All 8 AI-contracted hosts and both GPU clouds are 46–78% below their one-year stock-specific high; over the last 20 trading days the GPU clouds lost 24% and the hosts 23% beyond what ERM3's factors explain. Of the large cloud companies only Oracle is stressed (−51%). Deals with a stressed obligor total **$502B**, up from under $35B in Q2 2025 and down from a peak of about $940B in early July 2026.
Evidence: `outputs/part8/dashboard_2026-10-28.html`, `stressed_deals.csv`, `stress_history.csv`.

Latest run (data through October 29): 41 of 69 companies stressed, now including Alphabet (−10.4% stock-specific on October 29), Broadcom and Arm; deals with a stressed obligor $543.8B. Evidence: `daily/2026-10-29/`.

## 4. ERM3's "stock-specific" returns hide a shared AI factor

For five stages, the rest of the stage explains a large share of a company's ERM3 residual: data-center hosts 0.52, GPU clouds 0.50, semiconductor equipment 0.43, memory 0.42, power and cooling 0.34. Random baskets reach 0.03 at most. There is none for GPUs or hyperscalers, whose shared moves are already in ERM3's ETFs. The factor is strengthening (0.18 in Q3 2025, 0.37 in Q3 2026), and the AI companies' average residual correlation rose to 0.22 in early October against at most 0.04 for random baskets.

ERM3 files these stages under the wrong industries for this purpose: hosts under financials (IYG), GPU clouds under software (IGV), memory under RSPT, Babcock & Wilcox under homebuilders. This is the evidence for an AI value-chain layer (Q-11).
Evidence: `outputs/part7/stage_test_vs_placebo.csv`, `stage_r2_by_quarter.csv`; `outputs/part8/ai_co_movement.csv`.

## 5. Situational Awareness LP's outperformance is mostly one stage bet

90% of SA LP's June 30 book is in AI stages, 56% in memory and storage. The stage factors explain 83% of the book's stock-specific variance since January 2025 and 89% over the last six months. Its lead over the ETF replica (+113% vs +56% quarterly; +217% vs +115% rebuilt daily) is therefore mostly exposure to the memory factor (+600% stock-specific since January 2025), which ERM3 counts as stock picking. SA LP is also a heavy option user: at March 31, 2026, its put notional was 2.2 times its stock book. From October 1 to 28 the June book fell 15.3%, against 6.1% for the ETF replica.
Evidence: `outputs/part7/sa_lp_book_by_stage.csv`; `outputs/part2b/`.

## 6. Positioning of AI-focused funds (June 30 13F books)

Share of the 13F stock book in AI stages: SA LP 90%, Altimeter 78%, Tiger Global 70%, Coatue 68%, Whale Rock 48%, D1 2%. Compared with March 31, Altimeter cut by 5 points and D1 by 9; Tiger added 3. The September 30 books, due by November 14, will show who reduced exposure before the October selloff (B-30).
Evidence: `outputs/part8/thirteen_f_latest_by_stage.csv`.

## 7. Caveats

- The economic-leverage view counts signed leases against today's earnings, without the revenue they are meant to bring; it is the case where that revenue doesn't arrive, not a rating forecast. Lease terms and start dates are assumptions; `pv_sensitivity.csv` shows the range (Oracle $143B–$203B of present value).
- Guarantee probabilities (5%, 15%, 35%) are assumptions to agree.
- Private-credit managers are −45% stock-specific since January 2025, but day to day they move independently of every AI stage, so this is not yet an AI-financing signal.
- 31 of 45 deals are confirmed in a party's own filing; the rest rest on public reporting.
- The API problems behind some of these numbers are in `data_problems_v3.md`; the largest is SA LP's 22.7-point quarterly gap between the API's returns and its own holdings (P-02).
