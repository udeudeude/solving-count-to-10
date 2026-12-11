# H530: COMPLETE exact atlas of overlapping first-three-rank roles, original STANDARD 4/5/6

December 11, 2026. **Proof of global optimality within an explicitly restricted protocol class**, not a claim of globally optimal play or any complete-game victory-rate improvement.

## Claim

For one simultaneous first round, each player receives a fixed publicly agreed three-bit eligibility mask for ranks 1, 2 and 3, potentially overlapping other players' masks. Given their own initial hand, they reveal their lowest eligible held rank. If they hold none, they reveal an arbitrary rank 4–10 if possible, otherwise their lowest held rank (the forced legal fallback). Nobody sees any other unplayed cards or communicates after the deal. One original physical deck with three copies of each rank is uniformly shuffled. FOUR has 8/8/7/7 cards, FIVE six cards per seat, SIX five per seat.

The exact metric is **probability that ranks1,2,3 all count in the first simultaneous row**, and a separate risk metric is probability that *all three physical copies* of any of ranks1,2,3 are simultaneously exhausted. Other high-rank filler collisions are not covered by the risk metric. H528 established improvements for specific overlapping role charts, without claiming they were globally best.

The [H530 exhaustive source](h530_global_role_mask_atlas.cpp) now certifies the global maxima across **every three-bit public role chart** for each priority variant, not just those previously discovered by stochastic optimization. Both the actual legally forced low fallback and exact physical placement weights are included.

| Variant | Charts up to equal-seat symmetry | Global highest through3 | Corresponding low-rank triple risk | Highest through3 with ZERO low-rank triple risk |
|---|---:|---:|---:|---:|
| FOUR | 1,296 | **195497/822250 = 23.775859%** | 61943/35767875 = 0.173181% | **67789/286143 = 23.690602%** |
| FIVE | 792 | **4930787/23111550 = 21.334731%** | 3942/145145 = 2.715905% | **21536/110055 = 19.568398%** |
| SIX | 1,716 | **1043815/5341336 = 19.542208%** | 622267/24036012 = 2.588895% | **4539013/24036012 = 18.884218%** |

The winner's **public masks**, in seat order, are respectively:
- FOUR unconstrained (5,6,0,7); zero-low-death (1,6,0,6).
- FIVE unconstrained (0,4,6,7,7); zero-low-death (1,1,2,4,6).
- SIX unconstrained (0,0,4,6,7,7); zero-low-death (1,1,2,2,4,4).

The four-seat safe optimum is an equal-seat relabeling of H528's (6,1,6,0); the five-seat safe optimum a relabeling of H528's (4,1,1,6,2). For SIX, the optimal zero-low-collision policy is precisely a balanced disjoint 2/2/2 chart. **This formally explains the striking three-way divergence:** flexible overlapping nomination offers a provable collision-free local opportunity in FOUR and FIVE, but **none in SIX** within this model.

## Why the search is exhaustive

An individual seat has eight masks, including zero. Thus the unrestricted labeled chart spaces are 8^4 = 4,096, 8^5 = 32,768 and 8^6 = 262,144. Original-deck exchangeability of equally sized seats means a permutation among those seats cannot alter these first-round probabilities. In FOUR, the two eight-card seats can permute and the two seven-card seats can permute, leaving C(9,2)^2 = **1,296** unique canonical charts. FIVE has C(12,5)=**792** five-element multisets of eight masks; SIX C(13,6)=**1,716**. Every such canonical chart is enumerated. Exactly **324 / 54 / 50** canonical charts respectively have zero low-rank triple-expiry probability. The strict optimal numerators and class counts are asserted in executable code.

For every physical allocation of the three copies of each of ranks1,2,3, the exhaustive algorithm separately counts rank1 then rank2 then rank3 slot choices, weighting a seat allocation by the product of binomial coefficients on its remaining hand capacity. It tracks each seat's present-low-rank bits and whether *all* its cards lie among ranks1..3 (the compulsory-low fallback case). Each chart's local selected rank is then deterministic, and weighted singleton/triple events are accumulated over the **exact integer denominator C(30,3) C(27,3) C(24,3) = 24,036,012,000**. The exhaustive search visits **7,978 / 42,420 / 170,720** physically admissible three-rank seat allocations for FOUR/FIVE/SIX.

**Independent mathematical corroboration:** [H530 tests](test_h530_global_role_mask_atlas.py) compile and run the C++ full-atlas enumerator, independently compute the winning chart probabilities using H528's *different*, seat-wise Python generating-function algorithm, and require exact agreement on all optimum fractions and collision counts. H528 itself also contains an independently programmed rank-wise original-slot allocator; all three approaches must agree. The global maximum classification additionally rests on symmetry and exhaustive finite chart enumeration, not sampling.

## An especially useful decision distinction

The unconstrained global optimum is only **0.085257 percentage points** ahead of the safe optimum in FOUR, but carries a small 0.173181% low-rank fatality risk. In FIVE the unconstrained 21.334731% improves on the safe 19.568398% by 1.766333 points but spends all three copies of a future-required low rank in 2.715905% of original openings. In SIX the gain is only 0.657990 points versus 2.588895% fatality. These comparisons are *local tradeoffs*; they do not establish the true expected effect on final game wins.

The theorem neither presumes that opening progress predicts final victory nor changes qualified champions FOUR H384, FIVE H398 and SIX H196. H521's full-game reversal remains decisive caution. [H529 frozen original second-round experiment](H529_FROZEN_SECOND_ROUND_MULTIPLEX.md) deliberately uses original champion first rows and tests publicly target-relative roles rather than automatically transplanting this initial prior. Its separate seven-job source verification was queued as of this writing. The historical December 2–8 pilot is assessed only by its actual legal results, not by this postpilot mathematical discovery.

[Exact compiled atlas and verification workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h530-global-role-atlas.yml). Do not call this externally verified until its dedicated tests successfully finish.

**Independent GitHub verification is COMPLETE:** [H530 run 48869025081](https://github.com/udeudeude/solving-count-to-10/actions/runs/48869025081) finished SUCCESS; its job independently compiled the complete exact C++ atlas, ran the standalone exhaustive report, and crosschecked winning fractions and fatal-rank probabilities against the different Python seatwise counting algorithm. All tests passed.
