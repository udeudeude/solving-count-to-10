# H275 COMPLETE: antipodal FOUR local advantage fails to improve true H262 victories

**Frozen original-deal actual-game result on 8 December 2026.** [Preregistered policy](H275_FROZEN_ANTIPODAL_FOUR.md) · [source](h275_antipodal_four.py) · [two successfully completed physical comparison jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/48060570101) · [corrected skeptics: all nine tests pass](https://github.com/udeudeude/solving-count-to-10/actions/runs/48060605619) · [raw result and witness archive](H275_RAW_COHORTS.json). The first workflow's skepticism job failed because tests attempted to index the third-last turn even if the original game was won earlier. This was corrected **only in tests** at commit 9bb9314, without changing the source policy, frozen seeds, or action logic. The original 600-game jobs each passed independently replayed actual physical one-card outcomes. The patched workflow's second cohort reproduced its first outcome identically.

| Frozen source cohort | H262 wins | H275 antipodal wins | Rescues / regressions | Intervention games |
|---|---:|---:|---:|---:|
| 1961400000, n600 | 487 | 488 | 11 / 10 | 80 |
| 1962400000, n600 | 494 | 494 | 9 / 9 | 75 |
| **Pooled 1,200** | **981** | **982** | **20 / 19** | **155** |

The pooled exact two-sided matched binomial p=**1.0**, effect **+0.083 percentage points**, far smaller than experiment uncertainty. The frozen advancement gate required both 600-game blocks to improve AND p<0.01; both criteria failed. No H275 holdout and **NO champion promotion**.

## Why this matters

In H273's genuine but retrospective original FOUR source games, appointing two antipodal target owners rather than adjacent owners had an apparently dramatic local advantage: 5 versus 44 double-copy collisions among 154 eligible rounds and 126 versus 106 uniquely counted target ranks. However that observation compared **two hypothetical owner pairs**, not either against the established H262 champion, and was not a full-game victory result.

H275 made the speculative idea actually playable: FOUR target2..9 at round index5 with one publicly spent target, public antipodal owners plus safe outsider two-copy certificates, every active player exactly one physical card, all live actions based on own hand and public attributed history, and a new **self-consistent original-thirty-card Bayesian endgame posterior** for its changed opening. The source H262 already-confirmed special singleton TEN mutex was untouched. The modification did change 155/1,200 early-round physical trajectories, but they yielded 20 rescues and 19 regressions: zero reliable overall advantage.

Failure examples: candidate regresses on original seed **1961400025** and **1962400053**, rescues **1961400203** and **1962400098**. Exact physical replays and surviving-hand posterior support passed skeptical checks. The local collision reduction does not imply that early target plays preserve later necessary ranks or improve the global team conversion.

**Verdict:** Hypothesis H275 not supported as a FOUR champion improvement. Preserve H262. Do not tune the same H275 seeds or rebrand the source-only H273 effect as a confirmed strategic win.

**Future direction:** Use H274's exact arbitrary-posterior *joint* risk calculation, not only a public seating formula, to determine if a second claimant's added uniqueness is worth the collision and future resource costs. A new SIX shifted-pair policy would require new genuine source-conditioned Bayesian game tests, not H273's observation outcomes.
