# H324: Two surviving target copies create a sharp ownership tradeoff

**Exact mathematical null model, December 9, 2026.** This paper does NOT claim a win-rate improvement or a game strategy; it identifies a falsifiable limitation of a publicly elected sole target custodian, motivating the H323 middle-round comparison. [Independent reproducible Python enumerator](h324_two_copy_owner_geometry.py).

## Definition and theorem

Suppose exactly ONE of the original three target-rank cards has been publicly spent but the target is still needed. Assume the other TWO identical-rank copies are uniformly distributed over the N remaining physical card slots, with s_i slots at seat i. A predealt set of nominated seats agrees to play that rank whenever privately available, and all other seats abstain if permitted. Count the number K of DISTINCT nominated seats holding at least one surviving copy. Under this simplified model K=1 produces a unique rank claim, K=2 produces a simultaneous fatal collision consuming BOTH remaining target cards, and K=0 produces no designated claim.

Write U=sum(s_i for nominated i), D=C(N,2). Then EXACT counts, out of D equally likely unordered pairs of slots, are:

* K=0: C(N-U,2).
* K=1: U(N-U) + sum over nominated i of C(s_i,2).
* K=2: sum over distinct nominated i<j of s_i*s_j.

Proof: partition the pair of remaining physical slots into (a) both outside nomination, (b) exactly one inside, (c) both inside the same nominated seat, (d) inside distinct nominated seats. These possibilities exhaust C(N,2) pairs. The independent source implementation counts every actual pair of slots and confirms all identities across FOUR/FIVE/SIX and after either of the first two rounds.

## Original STANDARD hands after ONE round

After a single simultaneous round, FOUR has (7,7,6,6) slots, FIVE has (5,5,5,5,5), and SIX has (4,4,4,4,4,4). Nominate seats in ascending order. Values below are exact **K=1 successes** and **K=2 fatal collisions** under the uniform null, not actual-game measured probabilities.

| Players | Nominees | K=1 unique claim | K=2 collision | Denominator |
| --- | ---: | ---: | ---: | ---: |
| FOUR | 1 | 154 (47.38%) | 0 | 325 |
| FOUR | 2 | 210 (64.62%) | 49 (15.08%) | 325 |
| FOUR | 3 | 177 (54.46%) | 133 (40.92%) | 325 |
| FIVE | 1 | 110 (36.67%) | 0 | 300 |
| FIVE | 2 | 170 (56.67%) | 25 (8.33%) | 300 |
| FIVE | 3 | 180 (60.00%) | 75 (25.00%) | 300 |
| SIX | 1 | 86 (31.16%) | 0 | 276 |
| SIX | 2 | 140 (50.72%) | 16 (5.80%) | 276 |
| SIX | 3 | 162 (58.70%) | 48 (17.39%) | 276 |

For SIX, going from one nominated owner to three almost doubles the chance of making a unique target claim under this null, but introduces a 17.39% chance of destroying both remaining target copies at once. That is an especially serious tradeoff because one copy is already spent. A sole owner has no nomination-caused collision, yet has the surviving target in only 31.16% of random residual placements.

After TWO rounds the analogous exact sole-owner figures are FOUR seat0 111/231=48.05%, FIVE 70/190=36.84%, SIX 48/153=31.37%. See executable source for all nominee counts and for the shorter FOUR seats.

## Critical scope and next falsifier

These are **exact under a uniform residual-slot assumption**, not the **actual posterior** following H317 or H323: publicly attributable rank-dependent plays change the likelihood of each hidden original deal. Furthermore a forced nonowner with no alternative cannot abstain from playing its target, so the simplified public nomination protocol is NOT a complete legal Count to 10 strategy. H323 resolves that physical legality with actual private-hand fallbacks. Nothing here proves that one, two, or three nominees is optimal over full games, or that the one-copy-spent trigger is frequent.

Practical prediction: exclusive one-seat ownership may eliminate some double-target extinctions but lose opportunities because the owner often lacks the target. Compare H323's full-game certificate and mutex arms with exact original policy-conditioned posterior and physical replay, measuring rank survival, counting tempo and victories rather than just K=1. This is a cross-disciplinary tension between redundant coverage and catastrophic correlated collisions, not a guarantee of improvement.
