# H234 COMPLETED: publicly valid temporal monopoly certificates are sound, but too rare to explain the large three-round opportunity

7 December 2026. [Frozen before outcomes](H234_FROZEN_TEMPORAL_MONOPOLY_PROTOCOL.md) | [source](h234_temporal_monopoly_atlas.py) | [independent tests](test_h234_temporal_monopoly_atlas.py) | [seven successful GitHub Actions jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47890513106).

## Mathematically certified result

At the cut before the last three rounds, a player can privately certify that they hold **all surviving copies** of some needed ranks using only their own hand and the public attributed discards. The same player must supply these ranks in strictly increasing rounds, because simultaneous plays are unordered within a round and a repeated number cannot advance the target. Further, needed rank v cannot be reached before the round in which the total number of potentially useful simultaneous plays since the cut first reaches v-target+1. Greedy assignment of these monopolized ranks to the earliest admissible distinct rounds gives a **necessary condition** for victory, not a sufficient one. If the last assigned round is beyond that player's remaining turns, no complete play can win. This reasoning does not inspect any other private hand.

Two independent doomed-choice certificates follow. A player who discards the sole surviving v before v could possibly be counted **this round**, or before an unplayed necessary lower rank that they also privately monopolize, destroys the only copy of v. That move guarantees defeat for all other hands, but **avoiding it does not guarantee a win**.

Source asserts both logical containments against independently exhaustive physical three-round and two-round omniscient oracles. All **13 independent skeptical tests** passed, including the original 4/5/6 one-card rule suite, synthetic deadline and predecessor witnesses, invalid multiset rejection, and live-game replay. This is a finite rules argument plus empirical corroboration, not a formal mechanically verified proof.

## All 1,480 fresh original-30-card physical games, separated by STANDARD count

Each original game is played to completion by the frozen count-specific champion, with exact public attributable simultaneous moves, one card per active seat per round, unequal FOUR hands (8/8/7/7), no discussion and no secret-hand access by a live policy. Only *after* play does the auditor use full hands to exhaustively compute hindsight two- and three-round feasibility. All seven jobs passed.

| Players/cohort seed start | n | Champion real wins | Hindsight TWO-round wins | Hindsight THREE-round wins | Early-only opportunities | Public needed-rank extinction | Private scheduling impossibility | Fatal champion third-last action | Fatal AND retrospectively repairable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FOUR 1661400000 | 300 | 246 | 247 | 274 | 27 | 25 | 1 | 1 | 0 |
| FOUR 1662400000 | 300 | 253 | 254 | 275 | 21 | 24 | 1 | 2 | 0 |
| FIVE 1661500000 | 300 | 161 | 194 | 253 | 59 | 47 | 0 | 3 | 3 |
| FIVE 1662500000 | 300 | 157 | 195 | 261 | 66 | 37 | 0 | 1 | 0 |
| SIX 1661600000 | 140 | 28 | 53 | 91 | 38 | 49 | 0 | 6 | 0 |
| SIX 1662600000 | 140 | 37 | 59 | 96 | 37 | 44 | 0 | 0 | 0 |

**Pooled only within each variant**:

| STANDARD players | Games | Real wins | TWO oracle | THREE oracle | Additional opportunities one round earlier | Public extinction | Private deadline impossibility | Certified fatal choice | Fatal choice in THREE-feasible state |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FOUR H220 | 600 | 499 | 501 | 549 | 48 (8.00% of deals) | 49 | 2 | 3 | 0 |
| FIVE H216 | 600 | 318 | 389 | 514 | 125 (20.83%) | 84 | 0 | 4 | **3** |
| SIX H196 | 280 | 65 | 112 | 187 | 75 (26.79%) | 93 | 0 | 6 | 0 |

Every original-deal comparison obeyed actual <= TWO oracle <= THREE oracle. In **SIX**, all 93/280 cut-three-impossible cases were already identifiable by public needed-rank extinction; there were zero additional non-extinct physically impossible cut-three states. In **FIVE**, 84 of 86 impossibilities had public extinction; in **FOUR**, 49 of 51. **This does NOT say 93/280 six-player *games* were ultimately lost solely for extinction:** it classifies a frozen state after two complete champion rounds, not causal intervention.

**Incremental certificate value is zero in this sample:** BOTH FOUR private scheduling impossibility detections also had an already publicly exhausted required rank (the source's `private_schedule_dead_supply_alive` counter is zero in each of the six cohorts). Thus the new private scheduling obstruction supplies no additional impossible-state diagnoses beyond public exhaustion in these 1,480 cases. This does not invalidate the mathematical certificate; it sharply limits its observed usefulness.\n\nAmong the 125 FIVE and 75 SIX hindsight opportunities lost specifically by the chosen third-last cards, only **three FIVE cases** and **zero SIX cases** had an individually certifiably fatal champion choice. FOUR had none of its 48 cases flagged. This is a strong *negative result* for the proposed **individual certificate as a major win optimizer**: narrow private certainty detects few of the genuinely recoverable team mistakes. Replacing the fatal choices remains untested as a full-game live strategy. None of these numbers is a new champion win rate.

Witnesses from exact original physical games: FOUR private deadline obstruction 1661400066 and 1662400101, both already three-round hopeless; FIVE prospectively recoverable fatal action 1661500097 (the first such witness), with 3 certified interventions in that cohort; SIX fatal but irrecoverable 1661600007. Re-run corresponding cohort code to inspect by seed; never use offline opponent hands in a live policy.

## Skepticism, limitations, and decision

The optimistic public reachability calculation ignores duplicates, competing card obligations and seat availability, intentionally erring only toward permissiveness. An impossible certificate must therefore genuinely preclude victory; its converse is false. The independent audit confirmed all 1,480 states without a counterexample, but states were sampled, not an exhaustive enumeration of all original deals. Aggregate success/failure counts are empirical, not the theorem itself.

**No promotions**: FOUR H220, FIVE H216, SIX H196. No two-distinct-card THREE computations. This result redirects the next test toward richer public/own-hand coordination *before* the third-last decisions, particularly expected-rank collision and seat-round assignments. Avoid selling a private-veto rule as a solution: the empirical sensitivity is 0/48 FOUR, 3/125 FIVE and 0/75 SIX for these retrospective early-only rescue situations.

Reproduce: `python -m unittest -v test_standard_four_five_six test_h234_temporal_monopoly_atlas`; `python -u h234_temporal_monopoly_atlas.py PLAYERS START COUNT` for the six exact seed ranges in the table. No pseudo-original redeals or hidden-hand live computations.
