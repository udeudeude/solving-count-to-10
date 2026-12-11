# H515 exact correlated claimant coalition theorem: coordination beats independent private coins in FIVE/SIX

December 11, 2026. A counterintuitive extension of the H513 slotted-ALOHA theorem, ONLY original one-card FOUR/FIVE/SIX STANDARD.

## The protocol and exact bound

For ONE required rank in the initial unopened physical deck, before dealing agree that only a fixed public coalition S of seat indices may reveal that rank. A coalition member reveals it iff they privately own at least one copy. Every other seat reveals a non-target filler. All seats are active and have at least 5 original cards, so an own-hand non-target filler always exists. No one sees another hand; no speech after dealing; exactly one card per seat. The target counts if and only if precisely ONE designated seat has at least one copy. This protocol is deterministic and legal for one isolated round, regardless of whether the coalition seat holds one, two or all three copies.

There are C(30,3)=4060 original physical placements of a fixed rank. Initial hand length L_i is 8,8,7,7 for FOUR, 6 each for FIVE, 5 each for SIX. For a coalition S of size k, let T=sum L_i over i in S. Count exact physical placements with rank copies in precisely one designated seat:

N(S) = sum over i in S of [C(30-T+L_i,3) - C(30-T,3)].

Proof: for each i, all three rank-copy positions must avoid the other selected seats, but at least one must lie in i. Excluding all selected seats gives the subtraction. Exactly one designated owner means these sets for different i are disjoint, so addition is exact. Unselected seats can contain any rank copies because they abstain. This is a true combinatorial theorem, not simulation.

Enumerate all nonempty coalitions, 2^n - 1, and independently verify every count by iterating all 4060 physical rank position triples. The optimal public **fixed** coalitions:

| Variant | Best fixed coalition | Exact one-round singleton chance | H513 optimized *independent private coins* |
|---|---|---:|---:|
| FOUR | One long-hand seat (seat 0 or 1) | 2520/4060 = **62.07%** | **63.97%** |
| FIVE | Any two seats | 2416/4060 = **59.51%** | 58.41% |
| SIX | Any two seats | 2320/4060 = **57.14%** | 55.17% |

This does not contradict H513, which proved optimality **within exchangeable independently randomized private-multiplicity protocols**. H515 admits publicly coordinated asymmetric eligibility, a different strategy class. The two-seat coalition is actually deterministic for fixed seat labels; no private random coins are needed. In FIVE and SIX, publicly agreeing that MOST players must refrain from offering the target increases the initial one-round singleton probability beyond even the best uncoordinated private-copy-aware randomized attempt.

FOUR's unequal hand sizes matter. Its best fixed coalition is one of the two long-hand seats, with 2520 placements where that seat holds at least one copy. Selecting a short-hand seat yields fewer. Even FOUR's best fixed public coalition is worse than H513 independent private-copy-dependent thinning.

## Important restriction, research next

Both the newly proved H515 and H513 optimize only whether **one initially required rank** is revealed uniquely on one row. They do not account for simultaneous counting chains, future rank depletion, later public history, or complete-game victory. It is not known that limiting claimants improves any actual qualified champion. A later target can already have public rank copies spent and remaining private ownership distribution is conditioned on actual earlier policy, violating the initial exchangeable prior.

The next rigorous step is separate newly frozen actual champion FIRST-row matched comparisons against H515's fixed two-seat claimants (for FIVE and SIX) and H513, then, if encouraging, design coherent legal FULL-game claimant rotation, perhaps public rotating claimant teams to prevent duplicate early burnout. This avoids spending untouched championship holdouts and never claims champion promotion on local rank-counting math. [H514](H514_FROZEN_OPENING_CONTENTION_BENCHMARK.md) is already frozen and tests H513 against champion's real opening using separate fresh 2x500 matched original deals/count; do not silently alter its preregistered arms. Precommit new coalition-trial seed blocks separately.
