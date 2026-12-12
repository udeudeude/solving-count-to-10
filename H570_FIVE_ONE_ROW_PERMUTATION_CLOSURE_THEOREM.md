# H570: One-row permutation closure of the FIVE open-hands theorem

**December 12, 2026. New unconditional mathematical existence theorem for an enlarged class of FIVE STANDARD deals.** This is an offline, all-hands-seen certificate, **not** a legal private-information playing strategy. Original physical deck, five players with six cards each, one card per player per round, maximum six rounds. No championship holdouts or THREE-variant optimization.

## The new theorem

Start with ANY complete numerical-monopoly FIVE deal as in [H569](H569_FIVE_PURE_MONOPOLY_INTERVAL_TRANSVERSAL_THEOREM.md): each seat has exactly three copies each of two distinct ranks and each of the ten ranks is exclusive to one seat.

In each seat, **select any ONE of its six physical cards**. Permute ownership of the five selected cards among the five seats in ANY manner, including transpositions, three-cycles, four-cycles, five-cycles and fixed points. Thus every seat loses exactly one selected card and receives exactly one card. The resulting physical initial deal need not have monopolized ranks.

**Theorem:** Every resulting FIVE-player deal has a collision-free winning sequence of at most six standard simultaneous rounds. The theorem applies to ALL five-card ownership permutations and ALL 945 underlying rank pairings, with arbitrary seat labels. The proof is constructive.

## Proof: simultaneously permute a winning row

The H569 interval-transversal theorem first gives a six-row winner in the unswapped original deal. Choose any five chronological boundaries while stabbing every pair interval, and define each rank's designated counting time t(r) as one plus the number of boundaries strictly below r. Each seat's two ranks a and b have different designated times, and it is free to play surplus copies of either rank in its other rows.

For seat i, denote its selected-card rank by x_i and its other numerical rank by y_i. We require one **common row z** in which all five seats play their respective selected ranks x_i.

We cannot choose z=t(y_i), because seat i must play its other rank in that row to certify counting. But there are only **five seats**, hence at most five prohibited t(y_i) values among **six distinct rounds**. By the pigeonhole principle, at least one row z is not prohibited by any seat.

Reserve rank x_i in row z for every seat. Also reserve each seat's two counting singleton cards at their designated times. These reservations cannot conflict: z is not t(y_i), and the value selected at t(x_i), if this is the same row z, is x_i itself. Each seat has six cards, three copies each of x_i and y_i. After these reservations, use the remaining copies to fill its remaining one-card-per-round obligations. There are at least three row slots after the three distinct reservations, enough cards; if z coincides with t(x_i), there are four row slots after two reservations. Since in the original deal every numerical rank has exactly one owner, no simultaneous rank collision is possible. By the H569 argument, the resulting original-deal six-row schedule counts all ten numbers.

Now alter ownership of the five selected cards according to the arbitrary permutation. In **the same row z**, permute the five seats' planned cards by exactly that permutation. All other actions are unchanged. Every seat still plays one card per round, and all physically played cards belong to their new seat. Critically, the **multiset of five numerical cards played in row z is unchanged**, and every other row is unchanged. Therefore every round has exactly the same singleton set and counting progress as the original proven winner. All ranks 1 through 10 are still counted, within six rounds. QED.

This is a one-row exchange invariant: a winning simultaneous round can absorb any permutation of the ownership of its cards without changing the shared count, as long as the row's card actions are permuted in tandem.

## An exactly counted enlargement of the solved FIVE family

An initial deal in this new class has exactly k moved seats, where k may be 0, 2, 3, 4 or 5. (A permutation cannot move exactly one seat.) Every untouched seat has a six-card numerical multiplicity profile (3,3). Every moved seat has the pattern (3,2,1): all three copies of its nonselected original rank, two copies of its selected original rank, and one received rank originally owned by another moved seat. The k selected ranks are split across their original majority seat (two copies) and their new singleton seat (one copy). All other ranks remain monopolized.

**These descriptions uniquely identify their original pure-monopoly parent and the permutation.** The triple and double ranks in a (3,2,1) hand specify that player's original pair; its singleton specifies the source seat. Every (3,3) hand gives the untouched pair. The resulting rank-hand configurations are therefore counted exactly, without duplicate descriptions.

For k moved seats, the number of distinct labeled rank-hand configurations is

    945 × 5! × C(5,k) × 2^k × !k,

where !k is the number of derangements of k objects: !0=1, !1=0, !2=1, !3=2, !4=9, !5=44. Each of the k split ranks has exactly three possible allocations of its physically distinguishable three copies, so multiply the rank-hand count by 3^k to count actual physical-card deals.

| Moved seats | Distinct rank-hand configurations | Distinct original physical deals |
|---|---:|---:|
| 0 | 113,400 | 113,400 |
| 2 | 4,536,000 | 40,824,000 |
| 3 | 18,144,000 | 489,888,000 |
| 4 | 81,648,000 | 6,613,488,000 |
| 5 | 159,667,200 | 38,799,129,600 |
| **Total** | **264,108,600** | **45,943,443,000** |

The total number of equally likely physically labeled deals to five labeled six-card seats is 30! / (6!)^5 = 1,370,874,167,589,326,400. Thus the exact probability that a uniformly shuffled original FIVE deal falls into this **provably winnable** class is

    45,943,443,000 / [30! / (6!)^5]
      = 1355 / 40430894504
      ≈ 0.00000003351397530583807

That is approximately **one original deal in 29,838,299**. The new proven class has 405,145 times the original pure-monopoly family's physical probability (the latter is one in about 12.09 trillion). These are exact counts, not Monte Carlo estimates or legal hidden-hand victory rates. This class is still rare in ordinary random deals, and the theorem is only sufficient, not a characterization of all winnable FIVE deals.

## The one-row argument is genuinely sharp

There is a rigorous obstruction to simply repeating the proof for TWO freely selected simultaneous rows. Take the unique six-round pure-monopoly extremal deal with paired ranks (1,2),(3,4),(5,6),(7,8),(9,10), one pair per seat. Suppose both preselected exchange rows require **all five lower-numbered ranks** 1,3,5,7,9 to be played together.

Every winning plan for this deal needs six counting rounds, by H569's five disjoint forced time boundaries. Consequently its rank-counting times are forced to the staircase: rank 1 in round 1, ranks 2 and 3 in round 2, ranks 4 and 5 in round 3, ranks 6 and 7 in round 4, ranks 8 and 9 in round 5, and rank 10 in round 6. Each of rounds 2 through 6 MUST contain the corresponding higher rank 2,4,6,8,10 from a different seat. Therefore an all-lower-ranks row can occur **at most once** (round 1), and two such rows cannot both appear in any winning six-round schedule.

This does NOT prove that actual deals after two simultaneous row permutations are unwinnable; a different schedule may win. It proves only that the particularly elegant H570 certificate method cannot be extended to two arbitrary common rows without additional structure. For subsequent research, distinguish failure of a row-preserving transformation from genuine failure of the unrestricted game.

## Independent tests and reproducibility

[Constructive H570 source](h570_one_row_permutation_closure.py) generates the common row, original winning schedule, actual exchanged hands, and exchanged winning rows, independently checking all physical-card counts, one action per seat per row, collision freedom and target 11. The source checks 945 pairings × 32 selected-rank patterns × four ownership permutations = **120,960** complete mathematical certificates locally. These are finite deterministic variants, not sampled winning rates.

[Independent H570 skeptical tests](test_h570_one_row_permutation_closure.py) use the unmodified original game.play engine to replay every matching with five permutation shapes and two extremal selected-rank patterns, plus all 44 derangements and all 32 choices for the adjacent-pair extreme, and check the unique physical-hand configuration counts. [Two-job independent GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h570-one-row-permutation.yml) verifies source and skeptical real-game replay.

This extends the pure-monopoly theorem by permitting up to five rank copies to migrate, but does not establish general FIVE all-deals solvability. It does show that some quite nontrivial rank-sharing patterns can be proved winnable without running an integer solver. It also highlights a possible mechanism for an eventual universal proof: cover arbitrary initial deals by a succession of certified **roundwise ownership permutations** of simpler winning deals. Whether that larger exchange graph connects to every physical FIVE deal is an open and testable conjecture.

The qualified legally playable team strategies remain FOUR H384, FIVE H398 and SIX H196. SIX has a separate universal open-hands theorem (H560). General FIVE and FOUR open-hands universality remain unproved. No hidden opponent cards were accessed by legal live policies and untouched championship holdouts were not consumed.
