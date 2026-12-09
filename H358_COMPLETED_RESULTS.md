# H358 COMPLETE: all three independent original-game jobs PASS, no new SIX champion

9 December 2026. [Frozen before outcomes](H358_FROZEN_REAL_SIX_FOURTH_RANK_CHART.md) · [verbatim two original 300-game source records](H358_RAW_COHORTS_AND_POOLED.json) · [all three source jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48410861839). Each original physical thirty-card deal was played in five complete simultaneous six-player rounds and independently replayed to check every move. Three separately reconditioned original-deck Bayesian continuations matched their changed original first-three-round policies; source skeptic tests all 8 passed. No private opponent hand was read by a live policy, and no championship holdout was consumed.

## Actual SIX full-game wins on two disjoint 300-game blocks

| Frozen arm | Block A | Block B | Pooled 600 |
| --- | ---: | ---: | ---: |
| H196 | 65/300 | 74/300 | **139/600** |
| H348_promote2 | 79/300 | 72/300 | **151/600** |
| H358_baseline_min4 | 53/300 | 49/300 | **102/600** |
| H358_idle_min5 | 44/300 | 59/300 | **103/600** |
| H358_idle_cycle5 | 50/300 | 57/300 | **107/600** |
| H358_same_early_weak | 9/300 | 19/300 | **28/600** |

Each of the two protected H358 arms **loses to H196 in both blocks**, so the preregistered both-positive, paired-p<0.0025 promotion condition fails. H358 idle_cycle5 vs H196: **71 rescues, 103 regressions, two-sided exact p=0.018510**. Idle_min5 vs H196: **66/102, p=0.0067514**. Baseline_min4 vs H196: **62/99, p=0.0044031**.

## Why greater first-round safety and rank-chain success did NOT suffice

| SIX event / 600 games | H196 | H348 promote2 | H358 baseline4 | H358 shield4-min5 | H358 shield4-cycle5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rank1 counted on first reveal | 251 | 378 | 378 | 378 | 378 |
| Count through rank4 on first reveal | 46 | 45 | 50 | 58 | 58 |
| Rank4 triple-expended on first reveal | 0 | 0 | 93 | 0 | 0 |
| Any ranks5..10 triple-expended first reveal | 0 | 4 | 8 | 49 | 2 |
| Necessary rank dead after third round | 339 | 336 | 406 | 406 | 368 |
| Complete game wins | 139 | 151 | 102 | 103 | 107 |

The shield4-cycle5 arm scored more first-reveal rank1 successes than H196 (378 vs 251) and removed all rank4 first-turn triple expenditure, yet had **368 necessary-rank deaths by round three** versus H196's **339** and H348 promote2's **336**. H358 cycle5's strong matched advantage over its **identical first-three-round** weak continuation (107 vs 28, 84/5, p=1.424e-19) confirms that its posterior continuation helps; it does **not** rescue the weaker preceding resource trajectory. These are descriptive group-level diagnostics, not a causal proof of which specific expenditure caused each defeat.

**First physical failure witnesses:** initial `H358_idle_cycle5` regression vs H196 at seed **15236000000**; initial same mode rescue seed **15236000010**; unprotected H358 first-rank4 triple-loss seed **15236000009**. See raw records for separate disjoint blocks and all witnesses. No post-hoc candidate can be promoted by these same seeds.

**Verdict:** H358 rank4 firebreak strategies FAIL the frozen SIX complete-game development gate despite mathematically proved first-row benefits. Retain SIX H196 champion. Shift from rank-by-rank opening proxies toward preserving a *full cover* of critical ranks and measured round-three physical viability with original-policy-conditioned posterior. That is the separately frozen H360 follow-up, not a reinterpretation of H358 evidence.
