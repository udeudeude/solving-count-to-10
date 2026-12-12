# H567: FOUR always permits seven distinct-pair rows, yet sometimes cannot WIN with them

**December 11, 2026.** A companion to [H566 FIVE regular pair-factorization](H566_FIVE_PAIR_STAIRCASE_STRESS_TEST.md). These results concern original **FOUR-player STANDARD**: 8/8/7/7 cards, exactly seven full simultaneous rounds, one card per player per round, and one unplayed physical card in each long hand. This is **full-information mathematical scheduling**, NOT a playable hidden-hand policy.

## Theorem 1: Every FOUR deal has a seven-row adjacent-pair-separated schedule

Define the five groups `P1=(1,2), ..., P5=(9,10)`, each containing exactly six physical cards. From each long player (seats 0,1), choose **any one** physical card to leave unused. This leaves 7 cards in each of the four actual players' hands, 28 cards total.

Let `u_g` be the number (0, 1 or 2) of permanently unused cards in pair group `g`. The number of retained real cards in the group is `6-u_g`. Introduce a fictitious **ghost player** with `1+u_g` dummy cards of group `g`. The ghost holds exactly seven cards, because `sum_g (1+u_g)=5+2=7`.

Form the bipartite multigraph between the five players (four real and the ghost) and the five groups. Every real player has degree seven and the ghost has degree seven. Every group has degree `(6-u_g)+(1+u_g)=7`. The graph is therefore **7-regular bipartite**, and decomposes into seven disjoint perfect matchings by repeated application of Hall's theorem.

Each matching gives one full row. Discard the ghost's dummy card in each row. The four real players each play exactly one of their cards, and their four selected cards come from **four different adjacent-rank pairs**. No rank collision is possible. Seven such rows play all 28 retained real cards, leaving exactly the prescribed two unused cards.

**Thus every legal FOUR initial deal supports a legal full seven-row schedule with no two cards from the same adjacent-rank pair in any row, for ANY allowed choice of two unused cards.** This is stronger than H562's universal no-same-rank schedule.

[Constructive standard-library perfect-matching source](h567_four_ghost_pair_factorization.py) · [Independent original game skeptical verification](test_h567_four_ghost_pair_factorization.py). The proof needs no random simulation.

## Theorem 2: This strong pair-separated schedule cannot always WIN, even with omniscience

If two ranks belong to one adjacent pair, they cannot both count in one row under the theorem's restricted schedule. Therefore every pair supplies a mandatory strictly later counting round:

`1|2, 3|4, 5|6, 7|8, 9|10`.

Those are **five** strict increases across successive counted ranks. A seven-round game permits at most **six** such increases. Therefore **at most one** of the four between-pair seams `2|3,4|5,6|7,8|9` may also be forced strictly later if a pair-separated schedule is to win. Two forced seams imply at least seven strict increases, requiring at least eight rounds, which are illegal.

Here is a completely physical original FOUR deal with TWO forced seams:

| Seat | Exact initial hand |
|---|---|
| 0 (8 cards) | 1, 2, 2, 2, 3, 3, 3, 4 |
| 1 (8 cards) | 5, 6, 6, 6, 7, 7, 7, 8 |
| 2 (7 cards) | 1, 1, 4, 4, 5, 8, 9 |
| 3 (7 cards) | 5, 8, 9, 9, 10, 10, 10 |

All three copies of ranks **2 and 3** are owned by seat 0, so 2 and 3 cannot count in the same simultaneous round. All three copies of ranks **6 and 7** are owned by seat 1, so 6 and 7 likewise require distinct rounds. Along with the five within-pair mandatory strict boundaries, these two nonoverlapping cross-pair strict boundaries force at least **EIGHT** rows for any *pair-separated* victory. This is a rigorous combinatorial impossibility for the restricted schedule, independent of which two cards are left unused and which perfect matchings are chosen.

**But the exact SAME deal is winnable within the official seven-round limit** if adjacent pairs may both contribute cards in one round:

| Round | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Next needed |
|---|---:|---:|---:|---:|---:|
| 1 | 2 | 8 | 1 | 9 | 3 |
| 2 | 3 | 6 | 4 | 5 | 7 |
| 3 | 2 | 7 | 5 | 9 | 8 |
| 4 | 3 | 7 | 4 | 8 | 9 |
| 5 | 2 | 6 | 1 | 10 | 9 |
| 6 | 3 | 7 | 8 | 10 | 9 |
| 7 | 1 | 6 | 9 | 10 | **11 (WIN)** |

Every row contains four distinct ranks; the sequence respects the original 30-card conservation and the 8/8/7/7 rule, leaving **4** unused in seat 0 and **5** unused in seat 1. It is physically replayable with the actual original `game.play` engine. This proves the restriction's failure, **not** that any full-information initial deal is impossible.

## Independent observations, not proofs of strategy quality

In **10,000 fresh original FOUR physical deals** (`20601250000..20601259999`), the deterministic ghost-seat factorization was constructed successfully in all 10,000. For each fixed allocation of seven rows, an exact 128-state dynamic program chose the best *permutation of those seven rows*, yielding **6,354/10,000 = 63.54%** retrospective wins. The constructive existence is mathematically proved for ALL deals; the measured rate describes only **one arbitrary, deterministic factorization plus the optimal reorder of that one fixed factorization**. It is neither a legal private-hand policy nor an omniscient global optimum. The two-seam obstruction above proves some initial hands cannot win under ANY adjacent-pair-separated factorization, despite being winnable by general rainbow rows.

[Source and frozen 10k sample](h567_four_ghost_pair_factorization.py) · [Independent 2,000-original-deal + actual-engine witness test](test_h567_four_ghost_pair_factorization.py) · [H567 GitHub proof and physical audit](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h567-four-ghost-pair.yml).

## Cross-variant synthesis and research consequence

| STANDARD | Full rows | Rank-pair group quota always constructible | Is this enough to guarantee winning? |
|---|---:|---|---|
| FOUR | 7 | Four distinct pair groups among five, one missing group per row | **No**: explicit two-seam counterexample above |
| FIVE | 6 | Exactly one card from each of the five pairs, each row | **No**: H566 exact staircase obstructions |
| SIX | 5 | Each pair once per row, one pair twice per row | **Yes** with H560's stronger same-rank-distinct balanced flow, then reorder rows by doubled pair |

The superficially similar arithmetic `30 total physical cards / n seats` hides a striking qualitative difference: SIX's extra player allows one adjacent pair to supply *both* ranks in each row, directly creating a consecutive counting block, while FOUR/FIVE pair-separation forces costly strict chronological boundaries. Generic matching can distribute all cards flawlessly and still leave the game unwinnable under the added grouping constraint.

**Next:** devise a dynamic scheme for selectively allowing adjacent-pair collisions *across groups while avoiding identical-rank collisions*, so TWO consecutive target ranks may count in the same row when a monopoly seam requires it. This is a full-information algorithmic search target first, not a promotion of any private-hand game policy. Continue exact FOUR/FIVE impossibility attacks beyond these disproved *restricted* templates. Legal full-game champions FOUR H384, FIVE H398, SIX H196 unchanged; no final holdouts or THREE-variant optimization used.
