# H634: pooled future-rank information grows nonlinearly across FOUR/FIVE/SIX STANDARD

**December 13, 2026.** [Exact 30-card physical enumerator](h634_future_block_channel.py) · [skeptical original-rule tests](test_h634_future_block_channel.py) · [dedicated source workflow](.github/workflows/h634-future-block-channel.yml). This is a **new mathematical extension of H633, not a new playable game strategy or a win-rate claim**.

## Why test this?

H633 showed that adding a second public rank-one nominee can disclose substantial information about rank-one ownership while barely identifying the owners of the next single rank. But information about *one future rank* need not describe information about an entire jointly constrained future resource pool. The 30-card deck enforces a strong global conservation law. We test how much of the claimant channel describes aggregate ownership of **k entire designated future ranks**, for k from 1 through 9. The ranks themselves remain distinct to players; *only the statistic scored here pools their counts*. No assumptions about an actual player electing to reveal its hand.

## Exact definition and proof

The original deck has exactly three physical cards of each number. A first-round charter permits any player privately holding at least two 1s to claim one 1; a singleton may claim one only when in the publicly nominated set. Observe **only Y, the publicly attributable SET of rank-one claimants**, not the other players' publicly played fillers. Compare nominees {0} with {0,j}, where j=1 for FOUR/FIVE, j=3 for SIX; separately examine FOUR j=2, a short-hand seat.

For player i let a_i be the number of 1s held initially, and b_i the total number of cards among a fixed k ranks drawn from 2 through 10. These rank labels are fixed before the deal. The number of original physical-card arrangements giving profiles a,b is exactly

`W(a,b) = product_i C(s_i,a_i) C(s_i-a_i,b_i)`,

where the correct hand sizes are FOUR (8,8,7,7), FIVE (6,6,6,6,6), SIX (5,5,5,5,5,5). Total original arrangements are `C(30,3) C(27,3k)`. The code enumerates every feasible a,b profile and verifies this exact mass at **every k for every primary player count**.

Measure conditional mutual information in bits, averaged equally across seats:

`I(Y; b_{-i} | a_i,b_i)`,

meaning information in the public rank-one claimant-seat set about the other players' **pooled future-card counts** conditional on one's own rank-one and block counts. The code evaluates four weighted Shannon entropies; the other ranks in one's complete hand cannot change the physical profile distribution once own a_i,b_i have been fixed. Reporting the change between charters is an **exact mathematical quantity**, not evidence of changed game victory.

At k=1, these are exactly the independently established H633 rank-two results. At k=9, each seat's nine-rank pooled total equals `s_i-a_i`: knowing all opponents' b_i therefore determines every rank-one count and hence Y. This yields an **exact endpoint identity**: the whole-pool information equals the public claimant-set information about rank one, with own rank-one holdings conditioned on. It is a conservation identity, not a newly discovered communication protocol. The added nominee's action is already determined from its own hand, so its personal information increment remains exactly zero for every k.

## Exact additional bits per player when adding one nominee

| Pooled future ranks k | FOUR extra long seat 1 | FOUR extra short seat 2 | FIVE extra seat 1 | SIX extra seat 3 |
|---|---:|---:|---:|---:|
| 1 | 0.000744 | 0.001152 | 0.001664 | 0.002588 |
| 2 | 0.001705 | 0.002640 | 0.003834 | 0.005974 |
| 3 | 0.002994 | 0.004639 | 0.006785 | 0.010636 |
| 4 | 0.004819 | 0.007476 | 0.011078 | **0.017588** |
| 5 | 0.007620 | 0.011886 | 0.018012 | 0.029022 |
| 6 | 0.012563 | 0.019760 | 0.030834 | 0.049730 |
| 7 | 0.023375 | 0.036552 | 0.058252 | 0.090920 |
| 8 | 0.053918 | 0.080148 | 0.126572 | 0.184063 |
| 9 | 0.169216 | 0.227040 | 0.339051 | **0.455916** |

For SIX, the extra 0.455916 bits about the entire nine-rank resource pool yields only 0.017588 bits about the **next four ranks pooled**, approximately **3.86%** of its full-pool value. At eight future ranks, it rises to 0.184063 bits (40.37%), finally reaching its full value when all nine ranks are pooled. This sharply nonlinear rise is real and exact in this narrow information channel.

The FOUR short extra nominee again conveys more information than a long extra nominee on each studied pooled block. **This does not establish first-round or complete-game dominance**, because actual fillers and all subsequent decisions are absent.

## Independent skepticism and interpretation

1. The independent original physical game engine's unequal FOUR, FIVE and SIX hand sizes, one-card attributable simultaneous rounds, and exact round horizons (7,6,5) are checked in the new test module against physical replay.
2. Exact physical mass is checked for all 72 exact enumerations (four player-count/nomination scenarios, nine block sizes, two nominee charters). The k=1 figures exactly reproduce H633 to ten decimal places. The k=9 endpoint independently agrees with H632/H633 rank-one information to floating-point rounding.
3. A separate **complement enumeration** for SIX k=8 chooses the three *excluded* future cards instead of the 24 included ones and verifies the identical original-card mass and profile count. This is a count-level check, not an independently reimplemented entropy solver.
4. A local run of the module and its **five original skeptical tests** passed before committing source. **Both dedicated original-rule and exact numerical jobs PASSED** in [GitHub source verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/49114603930).

**Interpretive correction to H633:** The tiny information about one rank does **not** imply that the rank-one claimant signal carries negligible information about all the jointly constrained future cards. The full-pool information is large by the conservation identity. Equally, this does not imply actionable signal about which particular rank should be played next. The **seat-resolved ownership** of rank cards remaining after the actual opening and the entire attributable first-row fillers have not been modeled. Importantly, the global number of remaining copies of each rank is *already exactly public* (three minus the number visibly played), so there is no posterior uncertainty about global survival, only about **which players hold those surviving copies**.

## Reproducible research direction

Next score **the entire legally attributable first row** and the exact posterior for **seat-resolved ownership of surviving cards of ranks 2-10**, on genuine original 30-card hands, rather than a claimant-subset proxy. In a prospective legal charter jointly optimize future-card extinction (which is public after the row), progressive unique-rank counting, and uncertainty about **who holds** the next 1-4 needed ranks. Complete-game comparisons must use a genuinely policy-conditioned posterior, separately frozen paired cohorts for FOUR/FIVE/SIX, an independent physical replay and untouched championship qualification holdouts. New H634 wild hypothesis: a public signal may encode a strong **collective resource constraint** yet almost no actionable local next-rank knowledge; attempting to exploit the first without a calibrated late Bayesian planner will fail. This is a falsifiable strategy hypothesis, not a theorem of failure.

Historical H345 rank-one marginal optimum, H630 nominee-pair reversal, H632 rank-one information and H633 single-future-rank information are prior art and are not re-claimed. Three-player two-distinct-card remains secondary and was not optimized. The historical December 2-8 seven-day pilot remains fixed; no protected holdout was touched. Qualified champions remain **FOUR H384, FIVE H398, SIX H196**.
