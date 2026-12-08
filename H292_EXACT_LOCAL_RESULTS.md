# H292 independently verified exact LOCAL opening result (2026-12-08)

**Scope:** FOUR/FIVE/SIX original STANDARD one card per active player. Research priority 100% these variants. No three-player work.

[Pre-outcome frozen charter](H292_FROZEN_DUAL_RANK_OPENING.md) · [reproducible algorithm](h292_dual_opening.py) · [five independent original-engine skeptical tests](https://github.com/udeudeude/solving-count-to-10/actions/runs/48154466444/job/147789999898): **PASS**. The GitHub job independently rebuilt all forty candidate starts for all three counts, checked exact 11,875,500-slot masses, checked every unilateral private-type deviation for the final deterministic tables, calibrated original-engine first-round successes with 2,700 physical shuffled games, and independently replayed sample full histories.

## Exact results for the *first-round* TWO-target event only

| Count | Simple initial joint-priority | H292 optimized | H292 precisely-one rank1 | H292 precisely-one rank2 |
|---|---:|---:|---:|---:|
| FOUR | 6,285,300/11,875,500 = 52.9266% | **6,458,564/11,875,500 = 54.3856%** | 74.0560% | 73.2921% |
| FIVE | 5,353,640/11,875,500 = 45.0814% | **5,397,020/11,875,500 = 45.4467%** | 65.1141% | 64.9768% |
| SIX | 4,449,000/11,875,500 = 37.4637% | **4,960,100/11,875,500 = 41.7675%** | 62.7569% | 62.5953% |

Exact means the posterior score of each **frozen constructed codebook** is an exact rational number, not that a global optimum has been proved. Its first-round rank1 success need not match H186's rank1-only optimum (FOUR 3108/4060, FIVE 2836/4060, SIX 2560/4060). The most interesting trade is SIX: +4.304 percentage points in jointly making both 1 and 2 unique compared with H292's initial codebook, while attaining 62.757% unique 1, close to H186's separately optimized 63.054%. It is NOT a champion victory result.

## Novel direction and limitations

This is a finite Bayesian-team optimization with exact original-physical two-color hypergeometric weights. Preagreed differentiated policies depend on a player's own ordered multiplicity pair (how many 1s, how many 2s), not disclosed opponent cards. A complete game is not optimized by this local objective. No-talk worst-case limits H286 remain applicable. All future-rank card choices after the initial turn are delegated to a privacy-safe **non-Bayesian** H186 continuation rather than H196/H216/H262's invalid-on-altered-opening posterior. That concession is important, and likely causes additional true-game failures.

## Genuine prospective evaluations

[Seven-job H292 comparison workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48154466444) contains 6 distinct 300-deal development jobs, two each per 4/5/6, against both the true current champion and the matched H186 reference. At the time of this result note, the math/skeptic job had **PASS**, while six actual champion comparison jobs were queued. Do not infer any complete-game outcome until their original engine physical replay is finished. No promotion or untouched holdout from a local codebook score.
