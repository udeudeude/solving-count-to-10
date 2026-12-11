# H543: Exact first-four-rank nominee overlay and frozen original-deal trial

December 11, 2026. Frozen **before collecting any H543 original-deal cohort outcomes**. STANDARD FOUR (8/8/7/7; seven simultaneous rows, two unused cards), FIVE (6 each), and SIX (5 each). One card per active seat. THREE is not an optimization target.

## Question and proof scope

H530 found collision-free first-three-rank role masks FOUR (1,6,0,6), FIVE (1,1,2,4,6), SIX (1,1,2,2,4,4). These are publicly agreed *before dealing*. Hold these masks fixed and exhaust every subset of seats also eligible to play rank 4: 16, 32, and 64 fourth-rank overlays. A player privately selects the lowest rank 1–4 both present and eligible, else a high rank 5–10 if present, else the lowest rank it possesses. The exact success event is that 1, 2, 3, and 4 each appear **exactly once** in the opening simultaneous row. Separately compute the **expected number** of ranks 1–4 whose three physical copies are exhausted in the row. This risk is not the probability of at least one extinction.

[h543_four_rank_tail.cpp](h543_four_rank_tail.cpp) computes exact integer weighted outcomes for all overlays by dynamic programming over each player's exact physical rank counts, without revealing another hand to any live participant. Each transition uses the multivariate hypergeometric count: product of binomial choices for the four tracked low ranks, multiplied by the choice of high-rank fillers among the other 18 cards. The denominator is 30! divided by the product of the original seat-hand factorials. An exact selected-rank singleton bitmask and a separately capped selected-copy count give progress and triple-extinction probabilities. SIX needs 128-bit arithmetic.

**Exact results independently calculated locally before the prospective game trial:**

| Variant | Pure best fourth-rank seat bitmask | P(count 1–4) | Expected low-rank triple extinctions | Risk-adjusted preferred mask |
|---|---:|---:|---:|---:|
| FOUR | 5 | 13.785100% | 0 | 5 |
| FIVE | 31 | 11.659055% | about 4.996% | 3 |
| SIX | 15 | 11.149782% | about 2.549% | 7 |

The risk-adjusted selection maximizes P(through4) minus the expected count of first-four rank extinctions, with one unit of penalty per exhausted rank. Its exact through4 probabilities are approximately 10.8229% for FIVE and 10.1355% for SIX. These are restricted mathematical first-row optima, **not complete-game win rates**. The role bitmask is indexed by physical seat: bit 0 controls seat 0. Filler choices from ranks 5–10 cannot affect the exact event but can deplete future high ranks.

## Prospective real-original-game comparison

[h543_four_rank_mask_trial.py](h543_four_rank_mask_trial.py) compares the frozen qualified champion's own genuine first-row selection, the mathematically best-through4 overlay, and the risk-adjusted overlay, on matched physical original deals. High filler selection is precommitted: select the largest privately duplicated high rank if available, otherwise the largest available high rank. Observe first-round counting through3/through4, full necessary-rank extinction risk across ranks1–10, exact low-four triple extinction count, and individually attributable cards. Test legal own-hand access and original FOUR stopping rules independently.

Fresh, untouched **development** seeds: FOUR 20412040000 and 20412041000, FIVE 20412050000 and 20412051000, SIX 20412060000 and 20412061000, each 300 games. Archive literal per-deal metric bits, exact paired rescues/regressions and examples. An opening advance requires paired two-sided p below .005, improvement in both independent cohorts, and no increase in actual publicly fatal necessary-rank depletion. **No promotional inference without a subsequent coherent changed-policy full-game test and independent holdouts.** Neither champion code nor its Bayesian prior should be transplanted to an altered opening.

### Unexpected, falsifiable hypothesis

A four-rank claimant overlay may improve SIX's initial rank-four bottleneck while *also* lowering the chance that any required rank is made permanently unavailable. Reject the idea if future-rank collision risk rises or if complete-game outcomes fail, even when first-four progress improves. The exact local game theorem does not justify a whole-game performance claim.