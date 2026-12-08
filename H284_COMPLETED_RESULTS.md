# H284 completed: exact Hall reduction, 80,000 original SIX schedules, zero counterexamples

**December 8, 2026. All five independent GitHub jobs PASSED.** [Original GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48106467978) · [four archived independently computed raw cohorts](H284_RAW_COHORTS.json) · [formal proof](H284_PAIR_HALL_SIX_THEOREM.md) · [executable exact oracle](h284_pair_hall_six.py) · [skeptical verifier](test_h284_pair_hall_six.py).

## The mathematically established new result

For SIX's five-round fixed rank-pair timetable, choosing an owner of each of the ten targets reduces the remaining scheduling problem to a trivial **Hall marriage obstruction**. Once each rank (1 and 2, 3 and 4, ..., 9 and 10) has a distinct-seat representative in its designated round, each seat must independently arrange its residual cards into vacant rounds, with each residual card forbidden from exactly one target round (its own pair's). This is possible **if and only if** it is not the case that every residual card forbids one identical still-vacant round. The proof handles repeated cards, fully allocated seats, and 1-card remainder.

The complete FIVE-round SIX timetable can therefore be decided by at most **9^5 = 59,049** combinations of distinct-seat target representatives and six independent augmenting-path matchings. The solver uses NO heuristic timeout and does not require integer programming. **No theorem that a valid representative choice exists for every possible six-player deal is claimed.**

A second **proved negative finding** refutes the equitable-two-targets-per-player idea: one physical original deal forces a particular seat to act as exclusive appointed owner of **5, 8, and 10** (three target ranks) despite having a complete FIVE-round winning timetable. See original cards, forcing proof, and explicit 6x5 schedule in [H284 theorem](H284_PAIR_HALL_SIX_THEOREM.md).

## Complete independent physical evidence

Four source-pinned seed blocks, each 20,000 original SIX one-card decks. Each result below was separately reproduced on GitHub's hosted runner; all its source-derived counts and first nontrivial witness are archived in [H284_RAW_COHORTS.json](H284_RAW_COHORTS.json).

| Deal generation | Original deals | Exact feasible pair schedules | Representative choices inspected | Deals requiring >1 candidate |
|---|---:|---:|---:|---:|
| Uniform shuffle A, start 2026840000 | 20,000 | **20,000** | 23,787 | 1,226 |
| Uniform shuffle B, start 2026940000 | 20,000 | **20,000** | 25,571 | 1,239 |
| Rank-triple clusters A, start 2026850000 | 20,000 | **20,000** | 20,000 | 0 |
| Rank-triple clusters B, start 2026950000 | 20,000 | **20,000** | 20,000 | 0 |
| **Total** | **80,000** | **80,000** | **89,358** | **2,465** |

The skeptic job independently passed **5/5 tests** and physically replayed **1,000** retrospective schedules with original game.py and the independent replay checker; every one counted to 10 by or before the fifth round. It separately brute-forced Hall's criterion on every abstract residual forbidden-slot pattern with up to five open rounds, then checked every representative candidate against the distinct matching algorithm for 60 original full deals. None of these replay or finite-matching verifications substitutes for an entire-universe proof.

Because H284's search reads **ALL players' hidden cards**, the 80,000 certificates are **physically possible** solutions only, NOT new victories by an actual privately executable strategy. They are NOT paired comparisons against H262/H216/H196. The first 2,465 non-greedy candidate corrections show that simply appointing the first available holder can fail locally even though an exact schedule exists.

## Research direction

1. The universal SIX fixed consecutive-pair timetable remains **OPEN**, despite 80,000 new independently verified positive original decks and 200,000 additional exploratory local positive checks. Use the exact Hall reduction for adversarial synthesis or derive a proof of existence; do not infer the universal statement from finite success.
2. Do not impose a two-target nomination cap for public timing schemes; it is mathematically refuted.
3. Translate the temporal coordination principle into **legal** protocols using only each player's own private hand, preagreed public rules, and attributable earlier card plays. Reconstruct any policy-changed full original-deck Bayesian posterior. Measure actual FOUR/FIVE/SIX whole-game victories in independent paired seeds and new untouched holdouts, unlike the omniscient oracle.
4. Seven-day pilot evaluation remains based on actual genuine wins (previously H262 +35 / 6,000 independently verified FOUR holdout outcomes), theoretical findings, and falsified conjectures. No new FIVE/SIX champion established. No THREE variant run.

**Champions unchanged:** FOUR H262, FIVE H216, SIX H196.
