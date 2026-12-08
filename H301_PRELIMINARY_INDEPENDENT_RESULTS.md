**Verification update (8 December 2026):** The separately written independent game-mirror source completed successfully in [GitHub Actions run 48187010253](https://github.com/udeudeude/solving-count-to-10/actions/runs/48187010253). All six literal `H301_INDEPENDENT` cohort and three `H301_TOTAL` log outputs EXACTLY reproduce the data below. The independent implementation is now reproduced under GitHub Actions. The seven-job test using the ORIGINAL `game.py` remains [queued](https://github.com/udeudeude/solving-count-to-10/actions/runs/48186803218), and current champions are NOT evaluated in the independent mirror. Treat that distinction as material.

# H301 independent local mirror: first complete-game paired results, pending official original-engine confirmation

**8 December 2026, 4/5/6 original one-card STANDARD; all seeds registered in [frozen H301 protocol](H301_FROZEN_MINIMAX_FULLGAME_PROTOCOL.md) before these outcomes.**

This document records an **independently implemented local mirror** of the actual one-card simultaneous rules and the two H301 own-hand policies, not results yet checked through the GitHub original `game.py` source. The complete mirror is reproducible at [h301_independent_game_mirror.py](h301_independent_game_mirror.py), using only the Python standard library. The separately preregistered [GitHub original-source Actions workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h301-minimax-fullgame.yml) contains SIX original-engine 500-deal cohorts plus independent skeptics; **those job conclusions must be inspected before upgrading the status of this evidence**. No champion results were computed in the local mirror.

## 3,000 independent paired original deals across THREE separate player counts

Both arms follow the IDENTICAL simple, publicly rotating ownership plus own-hand monopoly continuation after first-round H299 fixed seat0 or H300 predeal public randomized appointments. They do NOT use a changed-policy Bayesian posterior. Paired two-sided exact probabilities use only discordant full victories.

| Players | Block start | Fixed H299-tail wins /500 | Lottery H300-tail wins /500 | Lottery rescues / regressions |
| --- | --- | ---: | ---: | ---: |
| FOUR | 2301300400 | 9 | 6 | 1 / 4 |
| FOUR | 2302300400 | 7 | 8 | 2 / 1 |
| FIVE | 2301300500 | 1 | 0 | 0 / 1 |
| FIVE | 2302300500 | 0 | 0 | 0 / 0 |
| SIX | 2301300600 | 1 | 0 | 0 / 1 |
| SIX | 2302300600 | 1 | 0 | 0 / 1 |

| Players | Fixed wins /1000 | Lottery wins /1000 | Exact paired two-sided p | Fixed unique rank1 /1000 | Lottery unique rank1 /1000 | Fixed rank1 collisions /1000 | Lottery rank1 collisions /1000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FOUR | 16 | 14 | 0.7265625 | 738 | 779 | 152 | 120 |
| FIVE | 1 | 0 | 1.0 | 705 | 693 | 88 | 79 |
| SIX | 2 | 0 | 0.5 | 611 | 663 | 76 | 217 |

Examples: FOUR lottery rescue seed **2301300864**, regression **2301300429**; FIVE fixed-only win **2301300575**; SIX fixed-only wins **2301300716** and **2302300989**. These are reproducible mirror outcomes pending original-engine checks, not clandestine holdout discoveries.

**Interpretation:** The lottery did not improve observed complete-game wins under the same-tail control in any pooled count and fails the registered both-block-positive/p<0.01 development gate. The striking SIX increase in observed rank1 collisions (76 to 217) is consistent with H300's exact enumeration showing four times the collision probability under the random nomination, but neither the local experiment nor H300 proves collision is the *cause* of any win difference. Both no-posterior continuations are **extremely weak** compared with actual champions: only 16, 1, and 2 fixed wins per thousand. Thus this comparison mainly falsifies the simplistic inference that better worst-deal first-round coordination automatically helps a weak continuation; it cannot adjudicate a coherent champion-quality adaptation.

The frozen official H301 workflow also evaluates the current FOUR H262, FIVE H216, and SIX H196 champions as **separate real-game benchmarks**, with independent complete physical replay; don't infer those unreturned results from this mirror. Virgin championship holdouts remain untouched, and no strategy promotion is warranted.

The larger theoretical contribution of H300 remains a proved *first-round* sharp minimax theorem rather than a win-rate claim.
