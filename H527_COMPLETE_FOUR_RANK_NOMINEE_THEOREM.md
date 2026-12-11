# H527: exact public four-rank claimant atlas, original STANDARD FOUR/FIVE/SIX

December 11, 2026. Mathematical result, **not** a new full-game champion or a claim to know an opponent's private hand.

## Question and definitions

H525 showed the best **three-rank** public nominee chart. What happens if we attempt to assign ranks **1, 2, 3 and 4** to four *disjoint nonempty groups* of active seats, all selected before any cards are dealt? A seat holding its assigned rank selects one copy; otherwise it selects an available filler of rank 5..10, preferentially a privately duplicated one. Let **E4** mean that, for each of the four assigned ranks, *exactly one seat inside its assigned group privately holds at least one copy*. If nobody is forced to choose a rank1..4 filler, E4 is precisely the event that all four ranks will count during the first simultaneous play. E4 is an original-deal occupancy probability and cannot be observed by an individual player during play.

## Exhaustive exact theorem

| Original STANDARD variant | Public charts | Distinct probability classes | Maximum P(E4) | Minimum P(E4) |
|---|---:|---:|---:|---:|
| FOUR (8/8/7/7) | 24 | 1 | **21478639/156828375 = 13.695633%** | same |
| FIVE (6 each) | 240 | 1 | **31760593/393693300 = 8.067344%** | same |
| SIX (5 each) | 1,560 | 2 | **527190/8072701 = 6.530528%** | **89469395/2131193064 = 4.198090%** |

FOUR has exactly 24 surjective seat-to-rank assignments, all **exactly equal** despite the unequal hand lengths. The H522 long-seat advantage for **three** ranks *disappears* when FOUR must assign one distinct seat per rank. FIVE's four ranks must have claimant group sizes 1/1/1/2, so all its 240 labeled assignments share one exact probability. SIX is best with group sizes 1/1/2/2 (any rank order), and worst with 1/1/1/3 (any rank order). In other words, a single group of three claimants is an especially poor way to distribute scarce simultaneous-play bandwidth.

This is a global optimum **within the restricted disjoint nonempty four-group nominee class**, not within all legal or adaptive team protocols. Rank order and group membership may still affect fallback choices and future play.

## Independent exact checks

[Reproducible dual-algorithm source](h527_four_rank_atlas.py) and [skeptical tests](test_h527_four_rank_atlas.py) implement two different integer probability calculations:

1. **Physical-slot hypergeometric dynamic programming.** For each rank's three copies, enumerate every seat-count allocation `a` summing to three, admit it only if precisely one seat from its designated claimant group is occupied, and multiply the number of remaining physical slot choices `product(comb(remaining_seat_slots,a))`. Sum favorable ways after four ranks and divide by `comb(30,3)*comb(27,3)*comb(24,3)*comb(21,3)`.
2. **Labeled-card factorial enumeration.** Give each of the three physical copies a distinct label, multiply its seat allocation by `3!/product(a!)`, propagate *without* hypergeometric slot weights, and finally count arrangements of all other 18 labeled cards as `18!/product(remaining_seat_slots!)`. Divide by `30!/product(original_seat_slots!)`.

Both integer methods agree exactly across all 24 heterogeneous FOUR charts, all four equal-seat FIVE group-size representatives and all ten equal-seat SIX group-size representatives. Equal-seat exchangeability reduces the 240/1,560 labeled assignments to these respective shape classes. Four skeptical local unit tests pass, including exact fractions, group validity, and unequal-dealer rejection. [Independent GitHub verification workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h527-four-rank-nominee-atlas.yml) was submitted; its completion must be checked before stating continuous-integration success.

## Exact bound for legally forced nonfuture fillers

Because 12 cards are ranks1..4, a player with an entire hand from those 12 has no rank5..10 filler. At most **two** seats can be in this situation, so inclusion-exclusion is exact:

`P(any forced low filler) = sum_i C(12,h_i)/C(30,h_i) - sum_{i<j} C(12,h_i)C(12-h_i,h_j)/(C(30,h_i)C(30-h_i,h_j))`, with impossible pair intersections omitted.

The exact values are:

| Variant | Exact probability any seat lacks rank5..10 | Decimal |
|---|---:|---:|
| FOUR | 616/650325 | 0.094722% |
| FIVE | 134594/17298645 | 0.778061% |
| SIX | 2022/60697 | 3.331301% |

Consequently the first-round **actual through4 probability** for a matching legal nomination/high-filler policy may differ from the E4 probability by **no more than the indicated bound**, regardless of the exact low-card fallback. This is a rigorous bound, not a measured candidate win rate. The SIX fallback probability is significant enough that treating E4 as exact playable success would be a serious error.

## Counterintuitive interpretation and decision

Adding a fourth rank to the H525 three-rank nominee optimization **reverses FOUR's seat-geometry advantage**: there is no preferential assignment among FOUR's unequal seats when all four ranks have singleton claimants. For FIVE and SIX, pursuing four-rank predeal nomination also has a low maximum restricted opening occupancy probability, while H526's actual original champion-through4 results were FIVE 108/1000 and SIX 89/1000. Those empirical comparisons are descriptive and **do not establish** a population-performance ordering.

**Priority remains complete-game second/third-round coordination**, especially FIVE and SIX, not introducing four-rank nomination as a champion without matched original full-game evidence. H527 does not touch holdouts, adjust the historically scored December 2–8 pilot or claim any complete-game victories.
