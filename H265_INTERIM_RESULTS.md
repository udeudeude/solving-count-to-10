# H265 interim: genuine FIVE rank-mutex games, SIX correctness repair pending

Date: 2026-12-08. [Frozen charter](H265_FROZEN_PUBLIC_RANK_MUTEX.md) | [source](h265_rank_mutex_standard.py) | [independent original-engine tests](test_h265_rank_mutex_standard.py) | [raw original cohorts](H265_RAW_COHORTS.json).

The proposed ONE-RANK third-last temporal mutex is a **privately executable** preagreed public rank owner, not hindsight or a communication protocol. FIVE is cut at index 3, SIX at index 2; exactly one earlier target card must be publicly spent and exactly two copies survive. Given the nominee holds the target rank, a theorem guarantees exactly one target-rank play in that round because every rival target holder has a non-target alternative (three cards still held per seat). This is NOT a theorem of game victory: deferred players may spend useful successor ranks, and nominee may hold no target.

## FIRST independently reproducible FIVE results (600 original-deck games)

| Cohort | H216 | Rotating owner | Following previous public spender | Rotating rescues/regressions | Following rescues/regressions |
|---|---:|---:|---:|---|---|
| 1831500000, n300 | 159 | 166 | 150 | 11 / 4 | 7 / 16 |
| 1832500000, n300 | 169 | 170 | 164 | 7 / 6 | 13 / 18 |
| **Pooled 600** | **328** | **336** | **314** | **18 / 10** | **20 / 34** |

Rotating owner gained **8 actual wins/600**, but exact paired two-sided p=**0.1849333420**: NOT statistically persuasive and does NOT meet the predefined development gate. Following the previous target spender lost **14 actual wins/600**, exact paired p=**0.0759047295** (also not compelling at the .01 gate). No independent holdout or promotion.

**Unexpected physical coverage divergence:** across the SAME 205 champion public trigger prefixes, the public rank-rotation nominee held a target card in **138/205 (67.32%)**, while the nominee immediately after the last publicly attributed target spender did so in only **34/205 (16.59%)**. The base policy and earlier play selection are strongly informative; naive publicly rotating seat choices need not behave like random owner assignments. This is observed under H216 prefixes, not a causal or uniform physical-deal theorem. H216 lost 90/205 trigger games. Changing the later original-deal posterior is indispensable for credible win comparisons.

**FIVE concrete reproducible failure / rescue seeds:** rotate rescues 1831500009 and 1832500033, regressions 1831500045 and 1832500019; following-spender rescues 1831500009 and 1832500017, regressions 1831500045 and 1832500001. These are cohort examples already seen during development and MUST NOT be reused as independent confirmation.

**Verification:** all three original-engine/FOUR-promotion/H265 skeptical test groups passed on the initial [five-vs-six run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48001863215); both FIVE 300-game action jobs independently finished successfully, independently replaying each full physical game. Initial SIX jobs correctly FAILED because the newly conditioned terminal adapter erroneously called H122's OLD-opening Bayesian predictor on changed public histories, which excluded the true own pair. This was **repaired**, not glossed over, in [commit 38ff4e6](https://github.com/udeudeude/solving-count-to-10/commit/38ff4e6f850ea3005053d8a45e6e3f73efedf56b): H265's hypothetical-terminal reference now uses original H116 (as prior changed-opening projects do) and SIX cap fallback likewise uses H116. The [corrected all-five-job H265 run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48001947452) was QUEUED at this report's preparation. No verified SIX victories may yet be asserted.

Historical control FOUR H262 remains SHA-pinned and unmodified. FIVE H216 and SIX H196 remain champions. Zero THREE-variant work.

## Critical next step

Finish the exact corrected SIX original full-game jobs, including any remaining posterior compatibility failures, then freeze both FIVE and SIX outcomes. If FIVE's modest positive direction survives additional **separately preregistered** development blocks and reaches the gate, lock source and do untouched holdouts; do not relabel original 600 games as holdout. Analyze nominator vacancy, immediate-target collisions and future-rank sacrifices using only after-game physical hands. Consider a public **posterior-based nomination** rather than blindly using the most recent public spender; beware selection overfits. No claims that more messages or mathematical rank uniqueness alone solve the game.
