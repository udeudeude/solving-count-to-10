# H617: completed H614/H615 SIX and exact late-portfolio rescue envelope

December 13, 2026. **FOUR/FIVE/SIX STANDARD priorities**; this closeout directly analyzes completed new original SIX results plus exact previously frozen FIVE/SIX paired whole-game observations. No changes to the THREE two-card variant. Correct original physical deck, attributed simultaneous one-card rounds, no postdeal communication, 4-player legal seven-round cap with 8/8/7/7 hands (2 cards unplayed), FIVE six rounds and SIX five.

## 1. The pending independent SIX experiments FINISHED

[H614 original SIX source](https://github.com/udeudeude/solving-count-to-10/actions/runs/49071567087) **four of four jobs passed**, including the independently physically replayed original SIX complete-game job. [The literal two SIX source records and all 400 winner flags](H614_CAPTURED_VERIFIED_SIX.json) have now been archived. The two development blocks were frozen *before* outcomes: 20614060000–20614060199 and 20614160000–20614160199. H611 separate training seed 20611160000–20611160199 was not used as a heldout block.

| SIX original STANDARD complete-game policy | Block 1/200 | Block 2/200 | Total/400 | Paired rescues/regressions against H196 | Exact two-sided paired p |
| --- | ---: | ---: | ---: | ---: | ---: |
| **H196 qualified champion** | 42 | 52 | **94** | — | — |
| H611 per-source learned cut | 38 | 51 | 89 | 6 / 11 | 0.33231 |
| H614 newly pooled global cut | 37 | 48 | 85 | 2 / 11 | 0.02246 |
| H614 obsolete-only guard | 39 | 48 | 87 | 2 / 9 | 0.06543 |
| H609 public parity turnstile | 39 | 49 | 88 | 3 / 9 | 0.145996 |

**All four challengers lost to champion in BOTH 200-deal blocks.** This is a prospective development-cohort negative result, not evidence that the learned source mask is truly worse over all possible deals. No new champion or qualification holdout.

[H615 independent SIX original proper-score job](https://github.com/udeudeude/solving-count-to-10/actions/runs/49071800084) **all four jobs passed**. Its [literal SIX source archive](H615_CAPTURED_VERIFIED_SIX.json) covers **83** genuine split-target holder observations from those TWO H614 blocks. Mean negative log likelihood of the actual holder pair, in nats (lower is better):

| SIX frozen offline holder-pair model | Mean heldout logloss |
| --- | ---: |
| Physical random-exposure baseline | **2.68207** |
| Uniform pair null | 2.70805 |
| Per-source learned graph | 2.81218 |
| Global learned graph | 2.87926 |
| Per-source shrunk toward global, 20 pseudocounts | 2.95470 |

Per-source fitting improves on globally pooled fitting by **0.06708 nats/event**, but its descriptive normal 95% interval **[-0.02863,+0.16280]** contains zero, and both models lose to the simple physical baseline. Neither baseline is claimed to be the actual champion-policy-conditioned posterior; scores use held-out **offline** true-card labels, not permitted player observations. This explains why apparently finer source information is not itself a cooperative winning policy. H615 was designed after preliminary H614 outcomes, so do not call it a fresh prospective confirmation.

## 2. H617: a deliberately overpowered *single-arm* hindsight selector has surprisingly little headroom

H617 analyzes the **same original H614 physically replayed FIVE and SIX deals**, not another sample. It gives an omniscient selector the outcome of all five already-run whole-game policies for each dealt hand, then picks the best ONE entire strategy for that hand. The true-deal oracle is illegal, and no player knows its choice during legal play. This is an exact finite-sample portfolio-envelope description, **NOT** an upper bound on an entirely new live policy, on mixing actions across different strategies, on game solvability, or on the population win rate.

| Observed original cohort | Champion wins | Wins if best of five complete strategies selected with hindsight | Champion defeats rescued by ANY alternative | Defeats unrescued by ALL four alternatives |
| --- | ---: | ---: | ---: | ---: |
| FIVE (400) | 199 | **207** | **8** | **193/201** |
| SIX (400) | 94 | **101** | **7** | **299/306** |

The maximum observed additional gain from omniscient **complete-policy** selection is therefore **8/400 = 2.00 percentage points for FIVE** and **7/400 = 1.75 percentage points for SIX**. A real public-history-based selection mechanism can do worse and cannot be credited with these hypothetical gains.

The full four-challenger rescue sets have an exact minimum covering number of two:

- FIVE: only **global pooled cut + parity** covers all eight observed otherwise-defeated hands. Global contributes one *exclusive* rescue; parity another. The other six rescue hands overlap.
- SIX: only **source-conditioned cut + parity** covers all seven. Source contributes four *exclusive* rescues, parity one; the other two are rescued by all four challengers.

The 15 exact original rescue seeds and their winning alternative subsets are preserved in the derived H617 output and independently source auditable from the archived per-seed hex flags. [Reproducible all-flag original source analyzer](h617_single_arm_oracle_envelope.py) · [adversarial and original-data integrity tests](test_h617_single_arm_oracle_envelope.py) · [dedicated GitHub verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/49076355621). All four dedicated H617 skeptical tests and the independent original source-flag recomputation PASSED in the corrected [source verification job](https://github.com/udeudeude/solving-count-to-10/actions/runs/49076355621). The first attempt failed only because a skeptical test compared an integer seed against a JSON object string key; no source outcome was changed.

**Interpretation:** This is a case for stopping incremental optimization of the existing late public-holder masks. The retrospective action-family oracle's maximum improvement is so small on these cohorts that learning a safe selector is a narrow, fragile target. More promising is changing **earlier** information signals and public/private resource coordination, then optimizing actual whole-game payoff. The source-conditioned graph remains more diverse than the pooled graph in SIX, but that diversity rescues only four unique original deals out of 400 and comes with eleven regressions when used indiscriminately.

## Scientific status and next work

1. **Direct empirical observation:** 400 independently verified original full-game SIX paired deals and 83 offline physical split labels; exact observed counts above.
2. **Finite-sample exact fact:** the H617 whole-policy oracle/rescue-set cover results computed from all paired literal flags. No additional dealt cards or inference.
3. **Unproven hypothesis:** larger gains demand **earlier** preagreed signaling/coordination that conveys the team's missing resource constraints without exposing hands. Proposed falsifier: compare an early public resource-death-aware codebook against H384, H398, H196 in new, independently frozen paired original 4/5/6 cohorts, with each policy's own original-public-history-conditioned continuation, including legal FOUR posterior. Avoid reusing H614 cohorts as new validation.

[H614 original preregistration](H614_FROZEN_POOLED_OBSOLETE.md) · [previous FOUR/FIVE verified results](H614_H615_H616_VERIFIED_PARTIAL_RESULTS.md) · [H615 predeclared diagnostic](H615_FROZEN_HOLDER_INFORMATION_SCORE.md). No championship holdouts touched, no postpilot finding reassigned to the dated December 2–8 pilot. FOUR H384, FIVE H398 and SIX H196 remain qualified original physical champions. Earlier H446/H507/H593/H597/H604–H616 work is distinguished; H617's novel contribution is exact **portfolio-scale selection headroom** after all H614 outcomes, not the invention of omniscient oracles or rescue sets.
