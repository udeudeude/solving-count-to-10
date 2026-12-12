# H587: sharp bounds on simultaneous H586 Hall obstructions and coupled repair

2026-12-12. Original STANDARD FOUR and FIVE, one simultaneous card per active seat, no discussion after dealing. This is an **open-hand theorem and adversarial stress test**, not a legal hidden-hand policy. SIX remains a primary research count, but its omniscient existence is separately proved in H560; this particular obstruction analysis applies only to H586's FOUR/FIVE balanced short-block construction.

## Theorem A: at most TWO bad seats for FOUR, FOUR for FIVE, and both bounds are sharp

Consider a valid H586/H579 balanced rank-to-seat representative assignment and a legal H580 timetable of exactly R=11-n *nonempty*, consecutive counting blocks, each of size at most three, each rank in precisely one block, and each counting seat represented at most once per block. A seat is initially **bad** if its counting appointments leave an otherwise free row B and *all* its unreserved physical cards are ranks of block B. Such a seat is exactly the single-row Hall obstruction of H579.

Each seat initially has at least four unreserved cards (balanced representatives). A block with b target ranks has exactly 2b unreserved cards **globally**, because there are exactly three physical cards of each rank, one of each already reserved. A bad seat therefore needs b>=2. Moreover, *two* bad seats cannot target the same block: each would require >=4 cards, while 2b<=6. Thus each bad seat consumes a distinct block of size two or three.

- **FIVE** has six nonempty blocks holding ten ranks: total excess sum(b-1)=4. At most four blocks have b>=2, hence at most **four bad seats**.
- **FOUR** has seven blocks holding ten ranks: total excess is 3. If any block has b=3, then at most two blocks have b>=2. Otherwise all nontrivial blocks have b=2, with only four unreserved cards each. A bad seat of such a block must have **exactly four** unreserved cards. FOUR's original hand sizes and balanced representative quotas imply only the two seven-card seats (each holding three counting representatives) can have four leftover cards; eight-card seats have at least five. Thus at most **two bad seats**.

These sharpen H586's prior generic at-most-n repair-iteration bound for the original initial backbone. Later transfers decrease the bad-seat set and cannot introduce new bad seats, so **at most two transfers suffice for FOUR and four for FIVE**, whatever the H586 move choices. These are upper bounds on this mathematical constructor, not claims of minimal communication or hidden-hand play.

## Sharp original FOUR witness: two distinct blocked rows

Valid 8/8/7/7 original physical rank hands, seats 0..3:

```
s0 = (1,3,5,6,7,8,9,10)
s1 = (2,4,5,6,7,8,9,10)
s2 = (1,1,2,2,5,7,9)
s3 = (3,3,4,4,6,8,10)
```

All ranks 1..10 occur exactly three times. Assign counting owners for ranks 1..10 as
`(0,1,0,1,2,3,2,3,2,3)` and row indices `(0,0,1,1,2,2,3,4,5,6)`.
All four quotas and collision-free counting appointments are valid.

The four unreserved cards of s2 are `(1,1,2,2)` and counting row 0 is unreserved by s2. The four unreserved cards of s3 are `(3,3,4,4)` and row 1 is unreserved by s3. Both are independently Hall-bad. All eligible rank owner donors in rows 0 and 1 are seats 0 and 1, **neither of which is bad**. Hence any single owner-transfer move can fix at most one bad seat: two transfers are **necessary** for this fixed backbone. New exact coupled repair achieves two:

```
(1: seat0 -> seat2), (3: seat0 -> seat3)
```

A physical seven-row winning schedule independently reconstructed by per-seat forbidden-row matching:

```
(9,2,1,3)
(5,4,1,3)
(1,7,5,6)
(3,9,7,4)
(6,5,2,8)
(7,6,9,4)
(8,8,2,10)
```

Counting targets after rows: `4,6,8,8,9,10,11`. The two original eight-card seats retain one genuinely **unplayed** card each.

## Sharp original FIVE witness: four simultaneous blocked rows

Valid 6/6/6/6/6 original physical rank hands:

```
s0 = (1,1,2,2,3,7)
s1 = (1,3,3,4,4,5)
s2 = (4,5,5,6,6,8)
s3 = (2,6,7,7,8,8)
s4 = (9,9,9,10,10,10)
```

Owners `(1,3,0,2,1,3,0,2,4,4)` and rows `(0,0,1,1,2,2,3,3,4,5)`.
Seats 0,1,2,3 are respectively blocked by ranks (1,2), (3,4), (5,6), (7,8); seat4 legitimately holds all three copies of both ranks9 and10. **FOUR bad seats really can coexist** without violating balanced quotas or legal physical dealing.

An owner-transfer changes only the recipient and donor's Hall status, so cannot eliminate more than two bad seats. At least two transfers are necessary to eliminate all four. A new **coupled descent** algorithm examines every currently eligible transfer, recomputes exact obstructions, and selects the move removing the most bad seats. It finds the **optimal two-transfer solution**:

```
(1: seat1 -> seat0) fixes both seats 0 and 1
(6: seat3 -> seat2) fixes both seats 2 and 3
```

Independent card-assignment verification gives a true six-row winning original-physical schedule:

```
(1,3,5,2,9)
(3,1,4,7,9)
(1,5,6,7,10)
(7,3,8,6,10)
(2,4,5,8,9)
(2,4,6,8,10)
```

Counting targets after rows: `4,5,8,9,10,11`.

## Theorem B: exact minimum owner transfers = bad seats minus maximum matching

The arbitrary transfer H586 uses is always safe, and H587's first algorithm greedily chooses the transfer removing most immediate Hall obstructions. But is that **globally optimal**? No. This problem has an unexpected exact graph-theoretic normal form.

Construct a graph G on the **initially bad seats**, joining distinct bad seats u,v when one can donate a designated counting rank in the other's blocked row. An edge records an authorized transfer that fixes **both** endpoints simultaneously. Every transfer involving a non-bad donor fixes only its one initially bad recipient. Any transfer affects no other seat's designated row or remaining hand; no new bad seats arise by the original H586 lemma. All double-fixing transfers therefore constitute a **matching** of this initial graph. Conversely, any matching is realizable as independent double-fixing transfers, because matched pairs have disjoint seats, and every remaining unmatched bad seat still has a valid single-fixing transfer. If k is the initial number of bad seats and nu(G) is its maximum matching cardinality, the **exact minimum number of rank-owner transfers for this fixed backbone** is

`k - nu(G)`.

This is a pen-and-paper theorem on top of H586's strict-descent lemma; it does NOT assert that a player can identify G without illicit access to others' hands. [`optimal_repair`](h587_coupled_hall_repair.py) computes the exact maximum matching exhaustively, at most four bad vertices for FIVE and two for FOUR. It is therefore tiny and independently auditable, not a heuristic.

### Adversarial legal FIVE deal where greedy fails

A third physical deal has six-card hands:

```
s0=(1,3,3,4,4,5)
s1=(3,5,5,6,6,7)
s2=(1,1,2,2,4,9)
s3=(6,7,7,8,8,10)
s4=(2,8,9,9,10,10)
```

Counting owners ranks1..10 `(0,4,1,2,0,3,1,4,2,3)`, times `(0,0,1,1,2,2,3,3,4,5)`. All five original physical six-card hands are valid; seats 0,1,2,3 are bad in distinct rows. The double-transfer eligibility graph is precisely the three edges `{0-1,0-2,1-3}`: a four-vertex path `2-0-1-3`.

The local steepest-descent algorithm chooses edge 0-1 first (rank3, donor1 -> recipient0), leaving seats2 and3 disconnected, so it needs **three transfers** in total. Exact maximum matching instead chooses disjoint edges 0-2 and 1-3: transfer **rank1 from seat0 to seat2** and **rank6 from seat3 to seat1**. Both make four formerly bad seats good in exactly **two transfers**. Because each transfer changes at most two bad seats, two is the global optimum for this fixed backbone.

A separately reconstructed and rank-stock-checked six-row full winning schedule for that optimum is

```
(3,5,1,7,2)
(1,3,4,7,9)
(5,6,1,8,10)
(3,7,2,6,8)
(4,5,9,8,10)
(4,6,2,10,9)
```

Targets after rows: `4,5,7,9,11,11`. The game ends successfully by row five, but the mathematical certificate also fills all six original scheduled rows. The canonical game engine should stop after achieving rank 11 at the end of row five, rather than continue with the sixth row; this distinction matters when implementing the replay test.

This counterexample refutes the idea that maximizing the *immediate* decrease in H586 Hall defects always minimizes the number of transfers. Maximum matching is an exact replacement. No champion is promoted on an offline mathematical improvement.

## Prospective matched original physical-deal census (development only)

To distinguish an exotic constructed trap from ordinary dealt-card experience, a frozen reproducible 40,000-deal comparison used **exactly the same deal, first H579 balanced counting owners and first H580 legal row cuts** for the greedy and exact-matching algorithms. Local independent implementations of these helper algorithms were cross-checked against the original formulations, and both methods constructed complete physical open-hand wins on every evaluated nonzero-defect deal.

| Original STANDARD | Deterministic seed interval | No initial bad seats | One bad seat | Two bad seats | Greedy suboptimal |
|---|---|---:|---:|---:|---:|
| FOUR, 20,000 | 20587300000 to 20587319999 | 19,972 | 28 | 0 | 0 |
| FIVE, 20,000 | 20587400000 to 20587419999 | 19,517 | 475 | 8 | 0 |

All 28 FOUR defect cases and all 483 FIVE defect cases required **one optimal transfer**, even when TWO seats were initially bad (the eight FIVE examples permitted a two-seat donor transfer). No improvement in move count was observed from maximum matching over steepest descent in these ordinary shuffled development samples. The sharp path counterexample above remains a mathematical proof that such an improvement *can* occur. These figures are **offline constructor complexity statistics**, not win probabilities of legal hidden-hand players and not evidence that the champion strategies improved.

Reproducible [paired census program](h587_paired_repair_census.py), frozen [summary data and seeds](H587_MATCHED_REPAIR_CENSUS.json), and new [FOUR/FIVE independent workflow shards](.github/workflows/h587-coupled-hall.yml). Do not call independent GitHub execution green until all jobs actually complete.

## Algorithm and scope

[`h587_coupled_hall_repair.py`](h587_coupled_hall_repair.py) validates full original physical stock, balanced owners and nonempty short blocks, enumerates recipient/donor transfers, applies the *existing* strict-descent H586 lemma, and constructs complete rows with H579's independent residual matcher. [`test_h587_coupled_hall_repair.py`](test_h587_coupled_hall_repair.py) separately checks the physical deck, per-seat card consumption, actual canonical `game.play` counting sequence, two adversarial witnesses, 600 new shuffled original FOUR/FIVE games, and the canonical original 4/5/6 one-card rules. The standalone 1,500 original games per FOUR and FIVE use separate non-championship development seeds, without inspecting untouched holdouts. Results should be described as **remote verified** only after the [H587 workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h587-coupled-hall.yml) completes.

**Counterintuitive finding:** a source of trouble may be precisely the *best* person from whom to reassign responsibility. Choosing a currently blocked donor can solve two independent constraints with one transfer. However this is **offline cheating/open-hand calculation**, not a prescription to have players disclose their private hands or revise H384/H398/H196 based on untested reasoning. FOUR/FIVE/SIX universal open-hand solvability is already proved; subsequent research must prioritize playable decentralized strategies and genuine complete-game paired seeds. THREE remains a secondary reference, championship holdouts remain untouched, and the December 2–8 pilot retains its historical evaluation.
