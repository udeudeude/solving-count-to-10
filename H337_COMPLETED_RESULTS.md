# H337 complete: H262 correct-rule advantage replicated, eligible for virgin confirmation

**9 December 2026.** [Precommitted development plan](H337_FROZEN_LARGER_CORRECTED_FOUR.md) · [both 3,000-original-game jobs + skeptical tests ALL PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48336145456) · [all source-verbatim H337 cohorts](H337_RAW_COHORTS.json) · [independent rare failure witness](h338_four_mutex_regression_witness.py).

After the discovery that the original FOUR engine had allowed an illegal eighth two-seat round, we corrected the game and posterior payoff: four players play **exactly seven full simultaneous rounds**, 8,8,7,7 cards initially, leaving two unused. This is a genuine legal FOUR game study, **not** the old 82.217% invalid holdout.

## Two new disjoint original 3,000-deal development cohorts

| True legal FOUR | H220 seven-round wins | H262 seven-round wins | H262 rescues | H262 regressions | Exact two-sided paired p |
|---|---:|---:|---:|---:|---:|
| Seed 7331000000, 3,000 deals | 2,333 | **2,346** | 14 | 1 | 0.0009765625 |
| Seed 7332000000, 3,000 deals | 2,329 | **2,340** | 13 | 2 | 0.007385254 |
| **Pooled 6,000** | **4,662 (77.70%)** | **4,686 (78.10%)** | **27** | **3** | **0.00000843033** |

Both independent blocks improve. Overall H262 +24/6000 = **+0.40 percentage points**, with genuine paired win differences in only 30/6000 deals. All 6,000 physical deals replayed independently, never exceeding seven rounds or omitting a player from a played round; first five public rounds identical across arms in all 6,000 deals. **282** deals changed their sixth round and 165 complete losses per arm could falsely have been rescued by an illegal eighth two-seat play. Those extra plays are *not* credited.

The strict prospective development gate (**both blocks positive and pooled paired p < 0.005**) is now MET. But this is only development; **H262 is still a provisional corrected-rule challenger** until TWO new untouched 3,000-game confirmation blocks pass their independent gate. [Frozen prospective real-rule confirmation H339](H339_FROZEN_LEGAL_FOUR_HOLDOUT.md) reserves entirely different original physical seeds and independent skeptical verification.

## Unexpected adversarial failure: H262 is NOT pointwise safer

The supposedly helpful rank-ten public priority can cause losses. On original seed **7331002303**, the *entire first six-round public transcript is identical* for H220 and H262, yet their correctly **policy-conditioned** Bayesian last-round codebooks disagree. H220 plays (seat0=5, seat1=8, seat2=10, seat3=3) and wins. H262 plays (5,10,10,3), collides on ten, and loses. H262 changes the *agreed protocol* for rank-ten claims in round six, so even after identical observed actions, the set of hidden hands consistent with those actions can differ between protocols. This is a legitimate posterior difference, **not** a hidden-hand leak or proof the posterior algorithm is incorrect. [Reproducible H338 witness](h338_four_mutex_regression_witness.py) and [verified run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48336655853).

Conversely, seed **7331000075** demonstrates a rescue: H262's sixth-round priority seat3 alone plays rank ten and wins; H220 fails through the seventh when both seats2 and3 play ten.

The paired sample supports a **small** real advantage despite a rare nonmonotone failure. A single local safety certificate cannot be mistaken for a pointwise team-win guarantee.

## Methodological consequence

Any newly changed first-six-round policy must use its **own** original-deck likelihood when computing final coordinated actions. Reusing another strategy's prior just because the observed transcript happens to match can produce incorrect choices. This is especially consequential for any new public nominee protocol trained in H335. FIVE H216 and SIX H196 are unaffected by the FOUR horizon correction.
