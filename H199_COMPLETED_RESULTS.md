# H199 completed: third exact Bayesian sweep did NOT beat H196 (2026-12-06)

Prospective developmental [H199 protocol](H199_THIRD_SWEEP_PROTOCOL.md), [three successful jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47709809724), original SIX physical one-card games, frozen H126/H196 controls and two disjoint 400-deal seeds. Neither seed overlaps H198 independent confirmation.

| 400 physical paired deals | H126 wins | H196 wins | H199 3-sweep wins | H199 minus H196 |
| --- | ---: | ---: | ---: | ---: |
| A 1070600000..399 | 88 | 93 | 94 | +1 |
| B 1071600000..399 | 93 | 98 | 95 | -3 |
| **Pooled 800** | **181** | **191** | **189** | **-2** |

H199 versus H196: **5 rescues, 7 regressions**, two-sided exact paired p=**0.7744140625**. H199 versus H126: **37 rescues, 29 regressions**, p≈**0.38905246**. No evidence for improvement in realized wins and **no promotion**. Explicit regressions: 1070600036 and 1071600024, rescued H196 game 1070600060.

**Exact objective improvement at fixed observed public histories:** A 34/126 eligible positions and B 39/140 saw strictly greater correctly weighted Bayesian common-team score with the third sweep (73/266 pooled). The mean exact expected score gain over all sampled games was A +0.072256, B +0.059822, pooled **+0.066039 percentage points**. Because each coordinate flip is accepted only for positive expected team score, fixed-history nondecrease is mathematically guaranteed within the enumerated posterior. Nevertheless, actual realized win totals were lower here, a useful negative result. Conditional expectations and realized individual dealt hands are different objects.

H199 tests MORE optimization passes, not a new game opening. Its stronger fixed-history expected objective yielded only a tiny predicted gain compared with H196. Future research should focus on new coordination basins, information constraints and early-round conversion, not reflexively add passes. No THREE work. FOUR/FIVE one-card original-engine source tests passed.
