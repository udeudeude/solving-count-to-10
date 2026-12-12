# H569: Complete solution of FIVE-player deals with total numerical monopolies

**December 12, 2026.** Status: mathematical theorem proved, complete finite 945-case exact census, local constructive verification; independent GitHub original-engine audit is a separate verification gate. FIVE-player STANDARD, one card per seat per simultaneous round, six physical cards per player and six legal rounds. This is an offline/full-information solvability theorem, **not** a legal hidden-hand team protocol. FOUR and SIX remain primary parallel variants under their own programs; THREE was not optimized.

## Exact theorem and distribution

Consider any initial FIVE deal in which every number is entirely monopolized by one player: all three 1s belong to one seat, all three 2s belong to one seat, and similarly through 10. Since there are five six-card hands, each player must hold exactly three copies of **two different numbers**, and no number belongs to two seats. The ten numbers therefore form a perfect matching into five rank pairs. There are **9!! = 945** possible pairings and **945 × 5! = 113,400** labeled rank-hand configurations of this form.

**Theorem (exact minimum legal win time).** Represent each matched pair (a,b), with a less than b, by the integer chronological-boundary interval from a to b-1. Let tau(M) be the minimum number of boundary positions that intersect every one of the five intervals. Then the *exact* minimum number of simultaneous rounds in which full-information coordinated play can count 1 through 10 is

    K(M) = 1 + tau(M).

In particular, **ALL 113,400 such labeled FIVE deals are winnable within the official six rounds**. Exactly ONE of the 945 rank pairings requires all six rounds: (1,2), (3,4), (5,6), (7,8), (9,10), with its 120 seat labelings. Every other pure-monopoly deal is winnable within five rounds.

| Exact minimum rounds | Unlabeled matchings | Proportion within this family |
|---|---:|---:|
| 2 | 120 | 12.6984% |
| 3 | 528 | 55.8730% |
| 4 | 264 | 27.9365% |
| 5 | 32 | 3.3862% |
| 6 | **1** | **0.1058%** |
| Total | **945** | **100%** |

These are *exact counts of an explicitly defined class*, not empirical victory rates on random original deals.

## Proof of the minimum-round formula

**Necessity.** For a winning play, let t(r) be the round in which rank r counts toward the target. Counting requires t(1) <= t(2) <= ... <= t(10). Each matched pair (a,b) is owned exclusively by one seat. Since that seat can play only one card in a round, ranks a and b cannot count in the same round, hence t(a) < t(b). Thus there is at least one strictly increasing time boundary t(j) < t(j+1), for some a <= j < b, for EVERY pair. The set of such strict time boundaries must intersect every matched interval. If the win occurred in R rounds, it can have at most R-1 strict increases, giving R >= 1 + tau(M).

**Sufficiency.** Let C be a minimum boundary transversal. Define t(r) = 1 + the number of cuts in C strictly less than r. These times are nondecreasing and lie in rounds 1 to K, where K=|C|+1. For each matching pair (a,b), some cut separates their values, so t(a) and t(b) are different. In round t(a), reserve its unique player's one rank-a card; in round t(b), reserve the same player's one rank-b card. The same seat never has two mandatory cards in a row, so all ten designated singleton plays are simultaneously feasible.

Each seat has four surplus cards, two further copies of a and two of b. There are at most K-2 <= 4 unassigned round positions for this seat because tau(M) <= 5 (one may always choose boundary b-1 for each pair). Fill those unassigned positions from the four surplus cards, leaving others unused if K < 6.

Since each numerical rank belongs to exactly one player, **no row can have a numerical collision**. All designated plays are therefore singleton plays at their reserved times. By induction over consecutive ranks, every number 1 through 10 counts by round K. Thus R <= K, and with necessity we obtain equality. QED.

**Constructive optimization.** Minimum interval stabbing by points is solved greedily: sort the five pair intervals by right endpoint; whenever an interval is not yet stabbed, select its rightmost integer boundary. The standard exchange argument proves optimality. This yields an elementary exact algorithm requiring no integer solver. The algorithm is retrospective: a seat alone cannot know the other seats' matched numbers under actual game rules.

## Independent mathematical extremal counts

**Exactly 120 pairings permit a two-round win.** There must be one boundary crossing all five pair intervals. With ten distinct rank endpoints, exactly five endpoints must lie on each side, so the only possible cut is after rank 5. Hence every rank among 1..5 is matched to a distinct rank among 6..10, giving exactly 5! = 120 bijections. In that class two rows can count 1 through 5 followed by 6 through 10.

**Exactly one pairing requires six rounds.** Interval transversal/packing duality states that the minimum number of stabbing points equals the maximum number of pairwise disjoint intervals. For tau(M)=5, all five pair intervals must be mutually disjoint. Their ten distinct endpoints must then be precisely the five adjacent pairs (1,2),(3,4),(5,6),(7,8),(9,10). Conversely, these five disjoint intervals force five strictly increasing time boundaries and therefore six rounds. This recovers H564's extreme clustered FIVE deal and proves it is UNIQUE within the entire pure-monopoly class.

The intermediate counts 528, 264 and 32 are exactly enumerated over all 945 matchings. A separately implemented exhaustive check searches all 512 subsets of the nine possible boundary positions for each matching and agrees with the greedy minimum. The full distribution is therefore finite and independently checked, not a simulation estimate.

## Exact probability under original random dealing

Uniformly shuffle the 30-card original deck (three physical copies of every rank) and deal six cards to each of five labeled seats. The probability that **every rank is monopolized by one seat** is exactly

    113400 * (6!)^5 * (3!)^10 / 30!
      = 7558272 / 1511104682087
      = 0.000005001818927303702...

This is approximately **one in 199,927** uniformly random original deals. The exceptional six-round pairing, with any seat labeling, has exact probability

    (7558272 / 1511104682087) / 945
      = 279936 / 52888663873045
      = 0.000000005292930081802859...

Approximately **one in 188,931,270** original deals. These probabilities concern the HAND STRUCTURE, not any legal hidden-hand strategy's success. Even the exceptional six-round deal has a complete winning schedule, so none of these are impossible deals.

## Reproducible source and skeptical audits

[Pure Python constructive source](h569_pure_monopoly_pair_transversal.py) enumerates all 945 unlabeled matchings, constructs a minimum-round and a full-six-row collision-free winner for each, independently exhaustively searches the boundary subsets, and computes the rational initial-deal probability.

[Independent original-engine skeptical tests](test_h569_pure_monopoly_pair_transversal.py) replay **all 945 minimal and all 945 full-six planned schedules** through the original game.play implementation; check all physical cards, single-card actions, count progress and collision freedom; and separately permute all 120 seats of the unique six-round extreme.

[Two-job GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h569-pure-monopoly-theorem.yml) runs the source and original-engine skeptic independently. Do not attribute GitHub PASS before completed jobs report it. The mathematical argument does not depend on any stochastic test.

**Limits:** This theorem does NOT prove that general FIVE initial deals are universally winnable. Most FIVE deals distribute copies of a rank among multiple seats, introducing both collision hazards and conflicting resource reservations. FOUR's 8/8/7/7 and SIX's five-card hands cannot belong to the pure-monopoly class, because a seat composed entirely of monopolized three-copy ranks must have a hand size divisible by three. SIX is already separately proved universally open-hand winnable by H560; FOUR and general FIVE remain open. No live strategy uses hidden opponents' cards, no champion is promoted, and no untouched championship holdouts are consumed.

**Next experimental direction:** perturb a pure-monopoly deal by swapping physical copies between seats while preserving capacities; test whether an exact chronological transversal and assignment certificate survives. This could extend the provably winnable FIVE class well beyond one in 200,000 random initial deals. Seek a corresponding FOUR result for 8/8/7/7 hands with two permanent unused cards.
