# H151 completed: one-round sponsor pulses still fail physical feasibility (2026-12-06 UTC)

[All seven dedicated skeptical and physical jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/47613601539). Both prespecified 2,000-deal original-physical cohorts per count completed. Exact offline final-two-round oracle, original-game replay audit, 4/5/6 one-card rules, and exhaustive public-rank death certificates agree. No policy received hidden-hand information.

## Pooled physical feasibility after unchanged-vs-pulsed opening

| Variant (n=4,000 each) | Baseline | Pair pulse results | Triple pulse results |
| --- | ---: | --- | --- |
| FOUR | 2,928 (73.20%) | round 3: 2,917 (-0.275 pp); **round 4: 2,122 (-20.150 pp)**; round 5: 2,846 (-2.050 pp) | round 3: 2,920 (-0.200 pp); round 4: 2,923 (-0.125 pp); round 5: 2,895 (-0.825 pp) |
| FIVE | 2,360 (59.00%) | round 2: 2,317 (-1.075 pp); round 3: 2,353 (-0.175 pp) | round 2: 2,343 (-0.425 pp); round 3: 2,358 (-0.050 pp) |
| SIX | 1,601 (40.025%) | round 1: 1,523 (-1.950 pp); round 2: 1,525 (-1.900 pp) | round 1: 1,594 (-0.175 pp); round 2: 1,555 (-1.150 pp) |

All 14 prespecified arms have nonpositive POOLED feasibility difference. Many small effects are statistically inconclusive, but the FOUR round-4 pair collapse is large and replicated: 1,441→1,065 in cohort A, 1,487→1,057 in cohort B. It destroyed 902 feasible openings and rescued only 96 across paired deals. Even if subsequent players had perfect knowledge of remaining hands, no terminal optimizer could restore those losses.

SIX triple round-1 interestingly rescued **332** oracle-feasible deals but destroyed **339** (pooled); the huge local turnover led to an almost neutral difference of -7/4,000. This means a rule can create many genuine opportunities while losing equally many others; such a large unstable trade is not a champion argument.

The H151 result concerns the **upper bound at the cut**, not real win rates. Do not compare different-cohort oracle and player victory rates as if paired. No champion change.

## H148 separate complete-game SIX closure

[All seven H148 jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/47613104932). Across two independently seeded 1,000-deal SIX cohorts, H126 champion **483** victories, anonymous unchanged-opening solver **217**, all-opening pair relay **177**, triple relay **208**, guarded pair relay **180**. All three relays were much worse than H126; they were also worse than the unchanged opening with the *same anonymous terminal*. Hence this is not merely an inference mismatch. Exact paired counts vs champion: pair **81 rescues / 387 regressions**, triple **90 / 365**, guarded pair **81 / 384**; all three unfavorable cohorts. Original-engine source replays passed.

**H151 falsification:** reducing the intervention to exactly one round does not reverse the global feasibility cost. **Next mechanism:** H152 asks whether a zero-future-tax obsolete-only substitution, plus private numerical monopoly and crowding certificates, avoids this trade. Registered separately before results and without incompatible posterior transfer.

[H151 source](h151_one_round_fanout.py) · [H148 full-game source](h148_target_fanout_standard.py) · [H152 frozen follow-up](H152_OBSOLETE_ONLY_PROTOCOL.md)
