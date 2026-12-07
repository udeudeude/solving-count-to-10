# H233 COMPLETE: exact THREE-round vs TWO-round coordination headroom for STANDARD 4/5/6

7 December 2026. [Prospectively frozen protocol](H233_FROZEN_THREE_ROUND_BOUNDARY_PROTOCOL.md) | [exact offline source](h233_three_round_repair_atlas.py) | [independent skeptic](test_h233_three_round_repair_atlas.py) | [**all 7 jobs PASS**](https://github.com/udeudeude/solving-count-to-10/actions/runs/47878421053).

## Discovery

A full round **before** the final-two-round optimization cut is a major physical opportunity that the current champions often lose. This is most striking in FIVE and SIX, but also substantial in FOUR.

| STANDARD players | Real champion wins | Exact oracle if THIRD-LAST champion move fixed; last TWO optimized | Exact oracle if last THREE rounds centrally optimized | Extra THREE-over-TWO recoveries | Total real-to-THREE gap |
|---|---:|---:|---:|---:|---:|
| FOUR H220, n=500 | 411 (82.2%) | 418 (83.6%) | **457 (91.4%)** | **39/500 (7.8 points)** | 46 (9.2 points) |
| FIVE H216, n=500 | 259 (51.8%) | 311 (62.2%) | **418 (83.6%)** | **107/500 (21.4 points)** | 159 (31.8 points) |
| SIX H196, n=240 | 57 (23.75%) | 99 (41.25%) | **155 (64.58%)** | **56/240 (23.33 points)** | 98 (40.83 points) |

These are **retrospective omniscient physical upper bounds**, NOT new policy victories, not a proof that the oracle rate is achievable under private information, and not an actual champion improvement. Different counts and sample sizes should not be pooled into a single win rate. One-sided-looking numeric gaps require skepticism: they arise automatically because each earlier-cut oracle has a strictly larger menu of allowed choices.

The separate FIVE result is especially important: H224's 12.8-point last-two headroom understated the chance to rescue failures by looking only ONE round earlier. On independent new physical seeds H233's FIVE gap in the final-two rounds was 10.4 points, but the preceding fourth-round choices forfeited another **21.4**. FOUR's final-two gap remained tiny (1.4 points), yet its preceding sixth round forfeited another **7.8**. SIX's last-two gap was 17.5 points, plus another 23.33 points one round earlier.

Descriptive 95% Wilson intervals for the additional THREE-over-TWO event frequency across original independent physical deals: FOUR 5.76%-10.49%; FIVE 18.03%-25.21%; SIX 18.43%-29.08%. This estimates frequencies for these fixed champion openings, not achievable performance improvements.

## Two independently pre-registered cohorts each

| Players | Original seed start (all distinct) | Real wins | TWO oracle wins | THREE oracle wins | Added by preceding round | Smallest changed seats for those added (1 / 2 / 3) |
|---|---:|---:|---:|---:|---:|---:|
| FOUR n250 | 1651400000 | 199 | 203 | 224 | +21 | 20 / 1 / 0 |
| FOUR n250 | 1652400000 | 212 | 215 | 233 | +18 | 16 / 2 / 0 |
| FIVE n250 | 1651500000 | 133 | 159 | 208 | +49 | 37 / 11 / 1 |
| FIVE n250 | 1652500000 | 126 | 152 | 210 | +58 | 46 / 10 / 2 |
| SIX n120 | 1651600000 | 30 | 48 | 80 | +32 | 29 / 3 / 0 |
| SIX n120 | 1652600000 | 27 | 51 | 75 | +24 | 23 / 1 / 0 |

EVERY independent block saw a large positive additional early-round *physical opportunity* count. There are 1,240 completed physical games total. The exact per-seed comparison verifies, in ALL cases, actual wins <= TWO oracle <= THREE oracle. The code audits all played card identities against the original 30-card multiset, independently replays every champion victory or defeat, checks simultaneous publicly attributable one-card plays and unequal FOUR hand sizes, and reconstructs all actual residual hands only **after the game** for offline inspection. The live champion policy never receives other players' unplayed cards. No discussion or revealed hand occurs after dealing.

## Unexpected coordination geometry

Among the positions newly salvageable by revising the third-last round, the **minimum number of seats whose third-last move must change** was:

| Seats changed | FOUR 39 | FIVE 107 | SIX 56 |
|---|---:|---:|---:|
| ONE | **36** | **83** | **52** |
| TWO | 3 | 21 | 4 |
| THREE | 0 | 3 | 0 |

This rejects the naive expectation that almost every early rescue requires a massive multi-agent simultaneous deviation. The *offline* optimal change is usually only one seat's card, especially FOUR/SIX; the hard problem is identifying which decision under PRIVATE information, and coordinating the remaining later moves. For FIVE, 24/107 cases still require two or three earlier seat changes.

Representative original physical witnesses: FOUR 1651400081 requires two changed sixth-round seats; FIVE 1651500084 requires three changed fourth-round seats; SIX 1651600023 requires two changed third-round seats. Single-seat early repair witnesses FOUR 1651400012, FIVE 1651500000, SIX 1651600000. Late-only coordination witnesses FOUR 1651400071, FIVE 1651500003, SIX 1651600007. These witnesses are reproducible by the committed code; their hidden hands must NEVER be converted into a live strategy.

## Skepticism and scope

All **nine** tests passed (the original four-player/five-player/six-player engine suite and five new skeptical tests): independent complete three-round tree enumeration across **42 synthetic configurations**, constructed sharp sequential rank-monopoly counterexample, absence-of-card invalidity, exact source replays, distinct frozen seed restrictions and true champion smoke games. All SIX original-complete-game jobs independently succeeded on [the clean seven-job run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47878421053).

The initial workflow commit accidentally escaped matrix placeholders in the YAML command. That was corrected BEFORE the clean registered-run results were obtained, without changing the experimental code, cohorts, outcomes, acceptance conditions or research question. Only the **fixed green run 47878421053** constitutes completed evidence. No preexisting champion or historical control was altered.

A three-round oracle upper bound is also NOT a claim that a correct public-belief policy can choose the required private action. Knowledge of the hypothetical original 30-card deal is restricted to after-the-fact study; there is no legitimate true hidden-hand oracle at play time. The statistical comparison is descriptive because THREE necessarily weakly dominates TWO in each physical state. No champion promotion or actual-game win-rate improvement is claimed.

## Research consequences

1. **FOUR:** The earlier sixth-round boundary is now a sharper target than the last two rounds: on these new games only 7 theoretical recoveries remain after the old sixth-round choice, while **39** more require changing it. Build a source-compatible sixth-round *temporal sequencing* policy with a freshly conditioned original-deal last-two Bayesian posterior; test real wins against frozen H220 on NEW independent paired seeds and untouched holdouts.
2. **FIVE:** Focus on fourth-round contingent decisions and the following two-round response table as a unit. Earlier H232 pairwise terminal improvements changed only six real histories in 800; FOURTH-round losses here offer **107/500** separate potential opportunities, without presuming the hypothetical oracle can actually be implemented.
3. **SIX:** Prioritize round-three resource-and-scheduling decisions coupled with posterior-appropriate later coordination, plus cap-aware approximation. With the champion first TWO rounds held fixed, 56/240 defeats need earlier third-round changes; this adds to 42/240 available even if that round is fixed.
4. **Unorthodox timetable hypothesis:** Raw card survival is not the same as achievable ordered count progression. Treat each holder of several consecutive indispensable ranks as a sequential machine with only a fixed number of remaining rounds, and test public conventions for assigning a rank to a seat-round slot. Avoid a bogus all-hands-visible live planner. Also test whether these critical-path certificates are actionable from a single player's own cards and publicly spent ranks.

**Current confirmed live champions unchanged: FOUR H220, FIVE H216, SIX H196.** No three-player computation this cycle. Evaluate the seven-day pilot on independently verified actual-win promotions, mathematical discoveries, discriminatory negative experiments, and research directions demonstrated by physical games, not number of repository commits.
