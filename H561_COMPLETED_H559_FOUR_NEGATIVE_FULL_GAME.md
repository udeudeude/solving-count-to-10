# H561: Frozen H559 original FOUR complete-game trial closes NEGATIVE

**December 11, 2026. Status: two physical 300-deal cohorts completed successfully, all 1,800 literal paired binary results archived. Skeptical run initially failed ONLY because its score/mass inequality was written backwards; that assertion is corrected in the unchanged-policy rerun. NO championship promotion.**

## Actual 600 original four-player STANDARD games

| Frozen original strategy | Development block A (300) | Block B (300) | Pooled wins / 600 |
|---|---:|---:|---:|
| Qualified H384 champion | 233 | 225 | **458 (76.33%)** |
| H559: H558 private priority opener + correctly changed-policy-conditioned Bayesian final action | 201 | 201 | **402 (67.00%)** |
| H559: same exact H558 opener + H384 middle rows + weak minimum-card final action | 131 | 141 | **272 (45.33%)** |

The H559 coherent candidate **lost 56 additional complete games per 600** relative to the frozen H384 champion, although its first-row counting through rank 4 nearly doubled. Block A: **48 rescues / 80 regressions** (paired two-sided exact p = 0.005925); block B **39 rescues / 63 regressions** (p = 0.022298). Pooled **87 rescues / 143 regressions**, exact paired two-sided **p = 0.0002695850855**; negative in **both** blocks. H559 fails the predeclared BOTH-positive + p<0.005 advancement gate by a wide margin. There is no claim of improvement, and no untouched championship confirmation was used.

## Counterintuitive retrospective

The H559 first-row singletons counting through rank 4 were:

- Block A: H384 **32/300**, H559 **76/300**.
- Block B: H384 **31/300**, H559 **61/300**.
- Combined: H384 **63/600 (10.50%)**, H559 **137/600 (22.83%)**.

H559 gains **74 additional first-round through-four successes** but *loses 56 full games*. First-row publicly fatal triple-copy exhaustion was zero in all three frozen policies across these 600 deals. Thus neither first-round rank4 progress nor prevention of a first-round fatal triple depletion is a reliable monotonic surrogate for whole-game wins. It reallocates specific rank copies among players and rounds, changes public signaling, and changes what the Bayesian final planner can infer. The controlled experiment cannot uniquely ascribe losses to one mechanism; it demonstrates the surrogate's insufficiency.

The suffix itself works: comparing the H559 coherent candidate against the **same opener and middle rows** but the weak final move gives **130 rescues / 0 regressions**, paired p = **1.4693679385e-39**. Final-round coherent Bayesian coordination is highly valuable, although it does not make the new opener stronger than H384.

## Independent audit and reproducibility

- [Frozen prospective H558/H559 protocol](H558_PRIVATE_PRIORITY_VALIDATION_AND_H559_FREEZE.md).
- [H559 implementation](h559_coherent_priority_four.py), with original physical-deal sampling, seven complete four-person rounds, public attributable plays, and a recalculated FINAL Bayesian posterior conditioned on H559's changed first row. Private policy never sees opponents' hands.
- [Initial GitHub H559 run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48919104417): BOTH original physical 300-game jobs **SUCCESS**, yielding each strategy's actual win flags. The separate skeptical job **FAILED** because test mistakenly asserted `0 <= posterior_mass <= best_score` rather than the mathematically correct `0 <= best_score <= posterior_mass`. That wrong skeptical assertion did not affect strategy code or the source data.
- [Corrected skeptical test](test_h559_coherent_priority_four.py), changing exactly that reversed inequality; policy code and frozen cohorts remain unchanged. [Corrected CI workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h559-coherent-priority-four.yml) was queued at the first reinspection.
- [Literal archived 1,800 physical paired win flags](H561_CAPTURED_H559_ORIGINAL_FULL_GAMES.json): two original 300-game records (H384, coherent and weak), actual full output, source job ids, plus separately pooled values. Exact p calculated from matched rescue/regression counts, not independent-sample approximations. Both original jobs audited every one of their 300 original physical games with `independent_replay`.

**Verdict:** H558's demonstrably better FOUR *opening* is a genuine effect (independently corroborated by its own 10k-opening audit), but H559 demonstrates that this is NOT an improved complete-game strategy. Retain **H384 FOUR**, H398 FIVE, H196 SIX as qualified complete-game champions. Three-player variant, untouched final championship holdouts and original game rules unaffected.

## Next independent mathematical direction

Instead of another first-round through4 surrogate, establish the global *collision-free scheduling theorem*: all FOUR/FIVE/SIX original physical deals admit full rows in which no two people ever play the same numerical rank in a single row. For FOUR, exactly two cards must remain unplayed. Such an offline row schedule may not itself count 1..10 when played in arbitrary order; optimizing the order by subset dynamic programming provides a new after-deal ceiling lower bound. See [H562 construction](h562_rainbow_permutation.py). The existence of a collision-free schedule does **not** imply a victory unless every rank is counted *when needed*.
