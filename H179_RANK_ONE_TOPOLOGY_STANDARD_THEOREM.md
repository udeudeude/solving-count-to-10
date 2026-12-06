# H179 theorem: first-rank claimant topology and an anti-crowding benchmark

2026-12-06. Exact combinatorics for original 30-card one-card STANDARD FOUR, FIVE, SIX; FOUR has **8,8,7,7 unequal hands**. [Reproducible source](h179_rank_one_topology_standard.py), [independent exhaustive verification](test_h179_rank_one_topology_standard.py). This theorem is about the first-round rank-1 claimant subproblem, **not** a complete-game win rate or a recommended substitute for the existing champions.

## Exact distribution of who owns the three rank-1 cards

Each of the 30 physical card positions is equiprobable under `game.deal`. The three rank-1 positions form one of `C(30,3)=4060` equally likely unordered triples. Let `s_i` be the numbers of cards in each player hand, and `D` the number of different players who own at least one rank-1 card. Exactly:

- `count(D=1) = sum_i C(s_i,3)`.
- `count(D=2) = sum_i C(s_i,2) (30-s_i)`.
- `count(D=3) = 4060 - count(D=1) - count(D=2)`.

| STANDARD | D=1 placements | D=2 placements | D=3 placements | D=3 fraction |
| --- | ---: | ---: | ---: | ---: |
| FOUR 8,8,7,7 | 182 | 2198 | 1680 | **41.3793%** |
| FIVE 6 each | 100 | 1800 | 2160 | **53.2020%** |
| SIX 5 each | 60 | 1500 | 2500 | **61.5764%** |

**Proof.** For one owner, choose all three marked positions inside a single hand. For two owners, choose the unique double-owner hand in `C(s_i,2)` ways and the lone rank-1 position outside that hand in `30-s_i` ways; no placement is double counted because its double owner is unique. Everything else has three owners. The Python check independently enumerates all 4,060 sets of card positions, with a separate combinatorial formula.

**Operational implication.** Under the naive first-round rule that **every** rank-1 holder must play one rank-1 card, target 1 advances on this round only when `D=1`: FOUR **4.4828%**, FIVE **2.4631%**, SIX **1.4778%**. When `D=3`, all three rank-1 cards are spent at once, do not count as a singleton, and rank 1 is permanently exhausted: immediate irreversible failure in **41.38%, 53.20%, 61.58%** of physical deals respectively. In the `D=2` case, exactly one rank-1 card remains for later. These statements are mathematical exactness **conditional on the stated rule**, not claims about H154/H156/H126 openings.

## Counterintuitive independent mixed-claim optimization

As an isolated predeal *stochastic* benchmark, have each rank-1 holder independently volunteer to play a 1 with probability `p`. Given `D=k`, the probability of exactly one volunteer is `k p(1-p)^(k-1)`. If `A,B,C` are the above counts at D=1,2,3, the probability of a round-one rank-1 singleton is

```text
P(p) = [ A p + 2 B p (1-p) + 3 C p (1-p)^2 ] / 4060.
```

Differentiation yields a quadratic `(A+2B+3C) + (-4B-12C)p + 9C p^2 = 0`. Its smaller root is the unique maximum on `0 <= p <= 1` in each case (the second derivative is negative at it, the other root exceeds 1, and endpoint values are smaller).

| STANDARD | Optimal independent claimant probability p | Chance of exactly one rank-1 play | Chance all three rank-1 cards are simultaneously exhausted |
| --- | ---: | ---: | ---: |
| FOUR | **42.777%** | **45.810%** | **3.239%** |
| FIVE | **40.242%** | **45.251%** | **3.467%** |
| SIX | **38.688%** | **44.965%** | **3.566%** |

The last column is `P(D=3) p^3`: an immediate rank-1 exhaustion probability, not the final loss probability. The optimum is constrained to symmetric independent volunteering by rank-1 owners; it is **NOT** a global optimum over all deterministic, public-history-conditioned team protocols. It also says nothing about the cards discarded by nonvolunteers, the later rounds, or altered public posterior inference. It must never be used as a victory estimate.

## Unorthodox hypothesis and handoff

The growing number of players makes an all-claim protocol disastrous, but **the optimized first-round singleton probability barely changes across 4/5/6 (45.8%, 45.3%, 45.0%)** when claimant probability is reduced. The invariant near-45% chance is a possible clue for precommitted randomized anti-crowding schedules. Counterargument: the nonclaimants still must spend cards; their future-card waste and lack of shared posterior could wipe out the apparent gain, just as previous H151/H152 fanout experiments often destroyed physical feasibility.

A worthwhile falsification requires a complete 4/5/6 opening plus a posterior conditioned on its entire *actual public predeal rule*, not a transfer from the THREE two-card variant and not a first-round singleton surrogate. Preserve initial-deal labeling, no private leaks, and independent holdouts. No champion promotion follows from this theorem.
