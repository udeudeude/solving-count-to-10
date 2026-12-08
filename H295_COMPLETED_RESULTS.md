# H295 FULL closeout: 1,800 genuine FOUR/FIVE/SIX original STANDARD games, all seven jobs PASS

**No new champion.** [All six complete original-deck cohorts and four skeptical tests](https://github.com/udeudeude/solving-count-to-10/actions/runs/48164148941) finished successfully (December 8, 2026). All 1,800 games were paired on the original physical deck and individually replayed through the independent original engine. [Verbatim six job-summary outputs](H295_COHORT_SUMMARIES.json), [frozen before outcomes](H295_FROZEN_PUBLIC_REPAIR.md), [standalone independent reduction](h298_h295_closeout.py).

| STANDARD players | Champion wins / 600 | H186 same-tail wins | H292 wins | H295 wins | H295 v H292 rescues/regressions; exact paired p |
|---|---:|---:|---:|---:|---|
| FOUR | H262 **480** | 443 | 453 | 451 | 16 / 18; 0.864166 |
| FIVE | H216 **298** | 126 | 127 | 138 | **13 / 2; 0.007385** |
| SIX | H196 **161** | 59 | 61 | 59 | 4 / 6; 0.753906 |

H295 changed the second round versus H292 on FOUR **105**, FIVE **83**, SIX **169** of 600 deals. **FIVE's two development cohorts both improved over its H292 same-tail control** (+2 and +9 wins). Across FIVE, the +11/600 = +1.83 percentage-point paired improvement is real experimental evidence of second-round repair within a weak early protocol (exploratory after comparing counts and controls; unadjusted exact p=0.007385, three-count Bonferroni=0.02216). It is **not** improvement over H216: H295 lost **160/600** wins versus champion (55 rescues/215 regressions, paired p=1.60e-23). FOUR H295 lost 29 vs its champion (46/75, p=0.01061), SIX lost 102 (28/130, p=6.52e-17). H295's opening is identical to H292's and its subsequent continuation is H186's own-hand heuristic, not a coherently optimized posterior modeled after a changed early intervention. Thus causal attribution to any single part of the champion deficit is unwarranted.

All H295/H292 first-round actions exactly match, including the opportunity to count 1 and 2 immediately: FOUR 338/600, FIVE 307/600, SIX 255/600. Those good first-round counts do not solve the game. The original H292/H295 opening can be worse at uniquely counting rank1: FOUR 451 vs the champion's 466; FIVE 413 vs 420. In SIX, although 374 first-round rank1 singletons versus H196's 271, the complete-game result remains much worse. The SIX champion has a different opening.

**Failure/rescue seed witnesses:** FOUR H295 rescue vs H292 2040950423, regression 2040950422; FIVE rescue 2040950512, regression 2040950653; SIX rescue 2040950853, regression 2040951630. Full original-game replay of these exact seeds is available by rerunning the frozen [H295 cohort harness](h295_posterior_repair.py). These are the earliest witnesses emitted by the jobs, not exhaustive failure taxonomy. No virgin champion holdouts touched: NONE of FOUR/FIVE/SIX passed the preregistered champion promotion gate.

**Research conclusion:** The FIVE result warrants transferring the *second-round nomination/certificate mechanism*, NOT the H292 opening or H186 ending, into an otherwise champion-grade FIVE public-history model. This requires a newly conditioned original-deck posterior for the altered opening or turn-two policy. Do not graft H216's terminal optimizer unchanged after a modified earlier turn. Other counts fail to support this strategy variant. No three-player analysis.
