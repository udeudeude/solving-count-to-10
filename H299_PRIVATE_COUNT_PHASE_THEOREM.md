# H299: exact private numerical count-only rank-one collision-risk frontier

**December 8, 2026. Proven original 4/5/6 STANDARD first-round theorem, not complete-game victories.** This strengthens H297 by allowing every seat to make DIFFERENT privately executable decisions when holding exactly one versus exactly two rank1 cards, as pioneered by H186. A holder of all three rank1 cards always plays 1: it is uniquely counted without collision, so this action dominates abstention for the local first-turn objective. Other seats privately use their one-/two-copy bit. No postdeal talk, opponent hand read, or shared hidden information.

A deterministic protocol is thus two public masks of n bits, one for a seat with one copy of 1 and one for a seat with two copies. Exhaustively examine all **2^(2n)** masks: FOUR256, FIVE1024, SIX4096, **5,376** total. Original three 1s occupy one of **4060** equiprobable triples of 30 labeled slots. For each physical occupancy vector c_i (sum c_i=3), probability mass is the exact integer product of choose(s_i,c_i). This produces the exact unique-claim U and collision C integers, and the local objective U-lambda*C, where lambda is a nonnegative collision penalty.

## Exact globally optimal penalty regimes

| Players | Penalty interval | Optimal unique numerator U/4060 | Collision numerator C/4060 | Representative one-copy mask / two-copy mask |
|---|---|---:|---:|---|
| FOUR | 0 <= lambda < **3/4** | **3108** | 560 | seat0 / all four |
| FOUR | 3/4 < lambda < **7/8** | **2940** | 336 | seat0 / seats0,2,3 |
| FOUR | lambda > 7/8 | **2646** | 0 | seat0 / seat0 |
| FIVE | 0 <= lambda < **2** | **2836** | 360 | seat0 / all five |
| FIVE | lambda > 2 | **2116** | 0 | seat0 / seat0 |
| SIX | 0 <= lambda < **3** | **2560** | 250 | seat0 / all six |
| SIX | lambda > 3 | **1810** | 0 | seat0 / seat0 |

At boundaries neighboring regimes tie; FIVE at lambda=2 has several additional collinear tie configurations. For FOUR a *narrow genuinely intermediate protocol* is optimal: allow a player holding **two** rank1 cards to claim in THREE of the four seats, but suppress the fourth double holder, while permitting exactly one singleton-holder seat. That exception reduces collisions from 560 to 336 while preserving more coverage than a strictly safe singleton nominee. The penalty switches differ dramatically by group size.

Under zero penalty the unique counts **3108, 2836, 2560** exactly reproduce the earlier independent H186 first-round private-count optimum, a useful crosscheck. At sufficiently high penalty, the zero-collision winner is exactly the restricted H297 single nominee + full monopoly certificate (**2646, 2116, 1810**): H297 is therefore not globally best when immediate rank coverage is paramount, but it is the optimal **collision-free** first-rank claimant in this broader private count-only family. This resolves rather than conceals the limitation of H297's restricted roles.

## Proof of entire continuous phase diagram

Every deterministic count-only strategy has an exact integer (U,C) pair, so its objective is an affine function of lambda. The executable proof enumerates every one of the 5,376 policies, verifies that the displayed line dominates **every** competitor exactly at each rational switch and lambda=0, and checks the neighboring lines tie there. An affine inequality true at both ends holds throughout the intervening interval. Beyond the last switch, the winning line has C=0 while every competitor has C>=0, so none can overtake it. This proves global optimality for **all real lambda>=0**, rather than testing only a grid.

Conditioned on every rank1 ownership pattern, allowing each player's decision to be privately randomized with a count-specific probability yields a multiaffine expected objective. Fix all probabilities but one: its optimal value is at an endpoint, either 0 or 1. Iteratively rounding all coordinates yields a deterministic strategy no worse, so private independent randomization cannot beat this frontier; predeal shared mixtures are convex averages of deterministic score pairs. This argument applies only to the stated count-only class, not policies using other cards in private hands or later public history.

## Skepticism and meaning

[Executable exact arithmetic](h299_count_phase.py), [independent original-4060-slot checking and complete one-card physical replay](test_h299_count_phase.py), [two-job independent GitHub Action](.github/workflows/h299-count-phase.yml). Exhaustively scored **5,376 deterministic policies** across original source-deck occupancy vectors (20/35/56 distinct vectors in FOUR/FIVE/SIX). Independent checker re-enumerates all 4,060 labeled original positions for the envelope strategies plus deterministic varied policies; the original game engine also physically replays separate deals.

The more counterintuitive result is that as groups get larger, **a team can rationally tolerate more rank1 collisions before abandoning an aggressive private-majority policy**: the risk-price switch is 7/8 in FOUR, 2 in FIVE, and 3 in SIX. This is a **first-rank mathematical tradeoff**, not evidence that deliberately causing collisions increases complete-game victories. Earlier H292/H295 full-game failures warn precisely against that inference. Keep FIVE's modest H295 second-round gain separate from this first-round theorem, and retain champions H262/H216/H196. Zero three-player work.
