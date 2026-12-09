# H351 completed: sparse rank-two nomination saves 104 collisions but does NOT improve full-game SIX wins

**Source-verified on 9 December 2026.** [Frozen protocol before results](H351_FROZEN_SPARSE_RANK_TWO_SIX.md) · [original playable code](h351_sparse_rank_two_six.py) · [verbatim source logs + independently pooled metrics](H351_RAW_COHORTS_AND_POOLED.json) · [all three verification jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48384920413). The H350 independent original-slot exhaustive verification also [PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48384910833), and the separately repaired H348 skeptic [PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48384395900). All new work concerns genuine one-card SIX games with five complete simultaneous rounds, a physical 30-card deck, legal own-hand-only moves, and **independent full physical replay for all 600 games**.

## Legal entire-game outcomes on fresh, paired original decks

| Frozen arm | Seed 13951000000, 300 | Seed 13952000000, 300 | Pooled full-game wins /600 |
| --- | ---: | ---: | ---: |
| Qualified H196 champion | 64 | 60 | **124 (20.67%)** |
| Protected H317 duplicate/cyclic | 68 | 68 | **136 (22.67%)** |
| H348 promote2 control | 68 | 76 | **144 (24.00%)** |
| **H351 sparse2 with its new true original-deck Bayesian fourth-round posterior** | **64** | **70** | **134 (22.33%)** |
| H351 identical first three rounds but weak fourth-round continuation | 18 | 25 | 43 (7.17%) |

H351 versus qualified H196: **96 rescues /86 regressions**, two-sided exact paired p **0.50480**. It ties the first block and gains ten victories in the second: **fails BOTH independent-block-positive gate and preregistered pooled p<0.005**. H351 vs H348 promote2: **20 rescues /30 regressions**, p **0.20264** (not a significant difference). H351 vs H317: 42/44, p=.91421. **No new champion.** Do not consume untouched championship holdouts or retroactively change the frozen candidate.

## Mechanism: tremendous physical-rank saving does not establish victory gains

On the matched **600** original first rounds, H348 promote2 versus H351 sparse2:
- Rank-one singleton successes identical, **370/600** each, with zero triple-rank-one losses.
- Rank-two doubles **148 -> 44**, a **104/600 = 17.33-percentage-point** reduction with H351. Rank-two singletons **361 -> 373**.
- Counted continuously through ranks one and two **225 -> 230**; rank-three/future triple-spent patterns **5 -> 6**; these are immediate first-row statistics only.
- First full public round differs on **196/600** games. H351 posterior still uses its **own** initial-deal likelihood instead of silently reusing H348's conditional worlds. Among 213 posterior-eligible states, 206 had strict conditional objective gains, with 18 world-cap fallbacks.

The new original-deal-conditioned continuation matters enormously: H351 won **134**, while its **same first three rounds** with the weak fourth-round continuation won just **43**. This is a legitimate matched 97 rescue /6 regression contrast (p **3.00e-22**), **not** evidence of a new qualified champion, because the coherent H351 still fails to beat H196. It is, however, compelling evidence that counting/memory/inference after early resource reshuffling is central to the puzzle.

**Counterintuitive negative finding:** An exact 16.48-point theoretical drop in first-round rank-two collisions under H350, realized as 17.33 points here, can coexist with a ten-game *lower* whole-game win count than the more collision-prone H348 arm. These ten games are not statistically decisive; the point is that monotonic improvement in rank-preservation is NOT proved. More aggressive play may alter later public information and resource deployment productively.

## Follow-up

Focus the next original-deck exact search on the **third** rank and early chain, rather than iterating only one-vs-two rank-two nominees. Solve a genuinely physical three-rank first-turn assignment with each seat making one card choice, account for 4-player hand-size asymmetry, and separately test coherent whole-game continuation if later justified. [New H352 exact three-rank physical enumeration](h352_three_rank_exact.py) supplies this next measurement. Rank-1-only H345 and two-rank-only H350 theorems do not imply any rank-three optimum; overlapping earlier nominees can use their one move elsewhere.

**Verdict:** Qualified H196 SIX champion stands. H351 and H348 are informative candidates but fail their preregistered improvement gates. All explicit source jobs PASS, no unchanged expensive job reruns, no THREE optimization, no new championship holdouts.
