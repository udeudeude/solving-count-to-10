# H234 preregistered temporal monopoly / rank-deadline census

Frozen before viewing any H234 seeds or outcomes, 2026-12-07.

## Research question

H233's retrospectively recoverable third-last decisions may be obstructed not merely by exhausted ranks but by **rank precedence on a single player's remaining turn slots**. An agent who privately holds *all remaining copies* of several future ranks is their unique source. Those ranks must be supplied in increasing numerical order in distinct future rounds. In addition, rank v cannot possibly be counted in a round unless the cumulative number of active one-card plays since this cut is at least v-target+1. This optimistic earliest-reach bound is PUBLIC.

H234 implements a mathematically **necessary**, not sufficient, single-seat schedule test. It also flags two provably fatal choices: spending the last copy of a rank too early to be reachable by the current round, and spending a last-copy rank above an unplayed, privately monopolized necessary predecessor. Every certificate uses just attributed public plays and the acting seat's own residual hand. This is a **diagnostic**, not a live omniscient policy and not a proven win improvement.

## Frozen design and seeds

Test all 4/5/6 original-deck one-card STANDARD counts separately, two disjoint cohorts per count:

| Seats | Starts | Deals each |
|---|---|---:|
| FOUR | 1661400000 and 1662400000 | 300 |
| FIVE | 1661500000 and 1662500000 | 300 |
| SIX | 1661600000 and 1662600000 | 140 |

The cut is AFTER the frozen H220 FOUR first five rounds, H216 FIVE first three rounds, and H196 SIX first two rounds; it leaves exactly three rounds, with FOUR per-seat residual lengths 3/3/2/2. The champion finishes each game normally and is independently replayed. The private certification receives only own remaining hand, target, public spent counts and public active-seat schedule. The exact H233 three-round oracle, which **does inspect all hands**, is called only offline after a full independent live champion game and NEVER influences actions.

Record by count/cohort: actual wins, exact last-two and last-three omniscient opportunities; public rank-extinction/slot-capacity dead positions; distinct private-monopoly deadline obstructions; remote-singleton and private-predecessor fatal champion third-last actions; frequency of such fatal choices on retrospectively repairable deals; all overlap counts and witnesses. Assert no private certificate labels an exact-three-round viable position impossible, and no fatal-action certificate labels an exact-last-two viable continuation. Independent synthetic brute-force tests must check valid and invalid cases and one-card engine invariants.

## Interpretation and promotion

This is a **proof + diagnostic enumeration**, not an attempt to optimize true victories. All six seed ranges are novel; no H233 seeds are recycled. Observe and report zeros honestly. No comparison of actual wins is a policy change, no p-values are necessary for one-sided logical containments. Never promote champions based on an oracle ceiling. Three-player two-card variants receive zero compute. The H234 next stage should be a genuinely new private-information-compatible cut-three live protocol with correctly rebuilt original-deal subsequent posterior and fresh paired true-game holdouts. Hypothesis can fail if certificates occur only in doomed states or almost never on recoverable champion errors.
