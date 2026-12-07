# H203 completed: passive collateral play reveals private rank-one ownership

**Completed 2026-12-06. All FOUR dedicated original-engine GitHub jobs PASS**
([verification and per-seed reproducible logs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47728445026)).
Frozen pre-outcome [protocol](H203_PASSIVE_COLLATERAL_PROTOCOL.md), [implementation](h203_passive_collateral_standard.py), [skeptical tests](test_h203_passive_collateral_standard.py).
Training and test sets are disjoint; data from validation/physical cohorts never fit the lookup. Player policies see only their own current hand, public attributed plays, player seat, and public target. No postdeal talk or hand revelation. ZERO three-player computation.

## What was learned

After H186's first round of *zero* rank-one claims, exactly three of four noncharter players own one, and the fourth owns zero. The ranks of the other publicly discarded cards unintentionally identify the rank-one owners because a holder forced to retain a one usually discards differently from a nonholder. This is **passive public communication**; nobody has to alter first-round play or deliberately signal.

A seat-specific, predeal likelihood table fitted using 60,000 independent physical deals for each count uses nothing beyond the public collateral ranks to choose ONE round-two claimant.

| STANDARD | First-round zero-claim validation deals | H202 fixed claimant right | H203 learned public claimant right | Relative gain |
| --- | ---: | ---: | ---: | ---: |
| FIVE cohort A, 40,000 deals | 8,471 | 6,372 / 8,471 (75.22%) | 7,476 / 8,471 (88.25%) | +13.03 pp |
| FIVE cohort B, 40,000 deals | 8,531 | 6,398 / 8,531 (75.00%) | 7,528 / 8,531 (88.24%) | +13.25 pp |
| **FIVE total** | **17,002** | **12,770 (75.11%)** | **15,004 (88.25%)** | **+13.14 pp** |
| SIX cohort A, 40,000 deals | 5,011 | 3,786 / 5,011 (75.55%) | 4,655 / 5,011 (92.90%) | +17.34 pp |
| SIX cohort B, 40,000 deals | 4,816 | 3,583 / 4,816 (74.40%) | 4,481 / 4,816 (93.04%) | +18.65 pp |
| **SIX total** | **9,827** | **7,369 (74.99%)** | **9,136 (92.97%)** | **+17.98 pp** |

Across all 80,000 original hands each: faster reaching rank two by round two in **+2,234 / 80,000 (+2.7925 percentage points)** FIVE and **+1,767 / 80,000 (+2.20875 pp)** SIX. The pooled paired discordances are FIVE **3,900 rescues / 1,666 regressions** (exact p≈2.03e-202) and SIX **2,261 / 494** (p≈1.34e-268). This is very strong evidence about a *first-rank decision*, not game wins. Rescued and regressed validation witness seeds FIVE A 1141500051 / 1141500007 and B 1142500016 / 1142500029; SIX A 1141600062 / 1141600239 and B 1142600040 / 1142600095.

**Information-theory measurement:** empirical mutual information per noncharter seat between first-round discarded rank and rank-one ownership conditional on zero claims was about **0.065–0.070 bits** for FIVE and **0.046–0.230 bits** for SIX in 60,000-deal training samples. All decisions use seat-specific ranks, not target's invisible cards. This information is statistically small per individual but has substantial decision value because exactly three of four candidates are known to hold a one.

## Independent complete-opening *physical feasibility*, not actual game wins

The second check includes the entire remaining deck and an OFFLINE omniscient two-round terminal upper bound, only after legally committed three/four/six opening rounds (SIX/ FIVE/ FOUR cutoffs respectively). This is stricter than reaching rank two, but remains a ceiling, not a decentralized victory result.

| Player count and two disjoint 1,000-deal cohorts | Current champion opening | H186 rotating | H202 fixed claimant | H203 learned claimant |
| --- | ---: | ---: | ---: | ---: |
| FOUR total 2,000 | **1,598** | 1,598 | 1,598 | **1,598** |
| FIVE total 2,000 | **1,295** | 1,295 | 1,295 | 1,287 |
| SIX total 2,000 | 858 | 995 | 986 | **1,003** |

SIX H203 vs H202 **30 rescued/13 regressed**, +17/2,000 = **+0.85 pp**, exact paired p≈**0.01372**. Cohort signs +10 and +7 both positive. SIX H203 vs H186 **27/19**, +8/2,000 (+0.40 pp), p≈0.302 (inconclusive). SIX H203 vs confirmed H196 champion opening **350/205**, +145/2,000 (+7.25 pp), p≈7.91e-10, but H196's original Bayesian endgame is explicitly fitted to a DIFFERENT opening; comparing physical ceilings is not comparing actual wins. FIVE H203 vs H202 **58/66**, −8/2,000 (−0.4 pp), p≈0.530; FOUR exact unchanged.

SIX H203 reached beyond rank one by round two in 994+989=**1,983 / 2,000**, vs H202 **1,927/2,000**, but stronger rank-one speed alone does not prove good terminal conversion. SIX physical rescue seeds vs H202 1143600065 and 1144600003; lost seeds 1143600201 and 1144600215. Original engine and independent physical replay pass, including FOUR's unequal 8/8/7/7 and one card per active player.

## Scope, skepticism, and next steps

**Proof:** After zero first-round claims, all three ones are unspent, distributed one each among three noncharter seats; if the selected second-round claimant fails, that seat is the sole empty candidate and any other noncharter seat can safely claim in round three, using current own cards and public outcomes only.

**Verified statistical observation:** Explicit private-card-dependent H186 collateral fallback leaves a publicly readable fingerprint. One-round holder identification increases from ~75% to 88.25% FIVE and 92.97% SIX on entirely new heldout deals, with no altered first-round play.

**Not proved:** Any gain in actual decentralized complete-game victory rate or global optimality. SIX's physically possible openings improve only modestly over H202; FIVE's worsen slightly. No new champion promoted. FOUR H189, FIVE H188, SIX H196 remain confirmed. Fourteen independently validated historical actual-game champion promotions.

**Unorthodox hypothesis ledger:** H203-A confirmed empirically (passive signatures are highly predictive); H203-B observed as a caution (rank-one acceleration poorly predicts physical final feasibility, FIVE slightly negative); H203-C unresolved ablation (is a simple highest-rank public heuristic nearly as strong as learned seat-specific likelihoods?); H203-D established combinatorially (failed selected claimant after initial silence identifies unique empty seat). An important next experiment is **a simple publicly computable high-card claimant rule**, independently validated on new seeds, followed by an entirely coherent actual-win Bayesian posterior only if worth the complexity.
