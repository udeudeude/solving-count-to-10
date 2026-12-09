# H317: SIX first-round collision charter, full-game original-deck closeout (2026-12-09)

**Disposition: NO champion promotion.** Four preregistered complete-game original 300-deal jobs independently passed and audited ALL physical traces. The separately configured skeptical job failed on a **test-only module import typo** (`h317_six_collision_firewall` versus actual `h317_six_rank_firewall`), corrected by [a705a2f](https://github.com/udeudeude/solving-count-to-10/commit/a705a2f18569494c670a6bbd8fe477f868cbb34c). Follow-up skeptic verification remains separate from the four completed game jobs. Do not describe the original entire five-job workflow as passing.

## Paired actual whole-game outcomes, original 30-card deck

| Candidate mode | Cohort start | H196 wins | H317 wins | Rescues / regressions |
|---|---:|---:|---:|---:|
| low | 2917170600 | 75 /300 | 74 /300 | 48 /49 |
| low | 2918170600 | 57 /300 | 72 /300 | 49 /34 |
| duplicate_cyclic | 2917170600 | 75 /300 | 81 /300 | 52 /46 |
| duplicate_cyclic | 2918170600 | 57 /300 | 59 /300 | 39 /37 |

**Pooled per-mode paired comparisons (600 physical deals each, reused across the two modes):**

- `low`: H317 **146/600** versus H196 **132/600**, rescues **97**, regressions **83**, exact discordant-pair two-sided p = **0.332579090**; exploratory paired normal-approximate 95% difference interval **-2.05 to 6.71 percentage points**. The first cohort *lost* 74 to 75, failing the precommitted positive-both gate.
- `duplicate_cyclic`: H317 **140/600** versus H196 **132/600**, rescues **91**, regressions **83**, exact p = **0.595776457**, exploratory paired normal interval **-2.97 to 5.64 percentage points**. Both cohorts nominally positive, but pooled p is nowhere near **0.005**, failing the gate.

The simultaneous first-round rank-1 complete extinction is **0** in either H317 mode vs **40/600** in H196; uniquely counting 1 increased from H196 **270/600** to **369/600** under H317. Whole-rank first-round triple extinctions: H196 **62/600**, `low` **5/600** (unprotected ranks 7–10 only), `duplicate_cyclic` **0/600**. The H316 protection of ranks 1–6 is pointwise and does not depend on these empirical counts.

The **coherent original-history posterior mattered greatly** despite failure against champion: H317 `low` won **146** versus identical first-three-round weaker tail **48** (105 rescues/7 regressions); `duplicate_cyclic` **140** versus weak-tail **47** (100/7). These are valid paired *same-opening* observations. Posterior plan eligible: low **231/600**, duplicate/cyclic **233/600**; cap excesses **43** and **28**. Improvements in expected posterior local objective must not be conflated with improvement against H196's different opening.

All four cohorts reported `every_original_game_independently_replayed=true`, legal six-seat one-card rounds, physical initial `(5,5,5,5,5,5)`, actual-own-pair presence in any generated posterior plan, and no consumed championship holdouts. The runs used the frozen [H317 protocol](H317_FROZEN_WHOLEGAME_SIX.md).

[Source-verbatim four-job cohort JSON](H317_RAW_COHORTS.json) · [Four original-game job run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48244746588) · [Original exact H316 charter proof](H316_RANK_FIREWALL_THEOREM.md).

## Falsified hypothesis and next experiment

Falsified: merely eliminating first-round three-copy collisions in SIX meaningfully elevates H196's complete-game victory chance. It improves early resource feasibility and rank-1 success but **does not resolve downstream extinction, public-information coordination, or terminal prescription failures**. FIVE has qualitatively different hand size and nontrivial late recoverability; test it under a separately original-history-reconditioned policy, not a transplanted SIX posterior. That is the prospectively frozen [H318 FIVE experiment](H318_FROZEN_FIVE_RANK_FIREWALL.md). FOUR's H262 remains an independently validated much stronger champion.

**Champion statuses FOUR H262, FIVE H216, SIX H196 unchanged.** No virgin confirmation trials, no THREE computation.
