# H349: universal first-round rank-safety covering limit for FOUR/FIVE/SIX

**New exact structural theorem, 9 December 2026.** [Executable original-hand exhaustive audit](h349_universal_chart_covering.py) · [independent skeptical tests](test_h349_universal_chart_covering.py) · [consequent prospective H348 whole-game experiment](H348_FROZEN_ONE_NOMINEE_COVERING_SIX.md).

This theorem describes the feasibility of a PARTICULAR but useful decentralized predeal certificate mechanism, **not global optimal play**. It unifies the seemingly arbitrary protection horizons of [H316](h316_protected_rank_charters.py) and the new H348 one-nominee tradeoff. It applies to the ACTUAL original card capacities: FOUR 8/8/7/7, FIVE 6/6/6/6/6, SIX 5/5/5/5/5/5. Four-player games still end after seven full rounds; this result only concerns initial own hands and their legal first decisions.

## The general theorem (covering/pigeonhole)

Protect the first `R` ranks from **any first-round triple consumption without counting**, using only publicly preagreed singleton-nomination lists `N_v` and private rank multiplicity. A seat is authorized to spend a protected rank `v` precisely when either (a) it has at least TWO copies of `v`, or (b) it belongs to the public singleton nominees `N_v`. All unprotected rank cards are usable fillers. Set at most TWO nominees per protected rank so no protected rank can be presented by three distinct seats in the same round.

For a seat with an initial `K_i`-card hand, at most `R-K_i` protected singleton ranks may be FORBIDDEN if a certified legal move must exist for EVERY possible initial hand. Otherwise the dealer can give this seat `K_i` **different forbidden protected ranks** (physically possible because each rank has three copies), leaving no duplicate or permitted singleton and no unprotected card.

Thus the local incidence count must satisfy

`authorized_ranks_for_seat_i >= max(0,R-K_i+1)`.

Summing across seats, if rank1 has exactly `t` singleton nominees and each other rank at most two:

`sum_i max(0,R-K_i+1) <= t + 2(R-1)`,

**a necessary condition** for guaranteed legal certified play. This is an exact impossibility bound; satisfying it alone is not generally a construction. The model does not exclude more elaborate full-hand-dependent decentralized rules.

## Exact consequences and constructive matches

| Original variant | Rank1 nominees | Maximum R permitted by bound (ranks 1..10) | Constructive chart that meets bound |
|---|---:|---:|---|
| FOUR 8/8/7/7 | 1 | **10** | Existing H316 ten-rank charter, verified every legal private rank multiset |
| FIVE 6 each | 1 | **8** | Existing H316 eight-rank charter, exactly 3 authorizations per seat |
| SIX 5 each | 1 | **5** | **New H348** five-rank chart, >=1 authorization per seat |
| SIX 5 each | 2 | **6** | Existing H316 six-rank chart, exactly 2 authorizations per seat |

For FIVE with `R=9,t=1`, at least `5 × (9-6+1)=20` authorizations are necessary but only `1 + 2×8=17` available. Existing H316 FIVE rank1..8 chart exactly saturates the `15=15` incidence budget: **every** public singleton permission is needed for unconditional coverage in that particular chart. This explains why adding one extra protected rank is not as simple as appending two nominal owners.

For SIX with `R=6,t=1`, at least `6 × (6-5+1)=12` authorizations are needed while at most **11** exist. A particularly concrete forbidden-hand witness uses the old SIX chart except rank1 has just seat0: seat3 then holds five distinct forbidden ranks **(1,2,3,5,6)** and has NO permissible action. With TWO rank1 nominees the budget is `12=12`, and H316's chart really covers every possible original five-card hand. Alternatively, protect only FIVE ranks under one nominee, as in H348; this chart genuinely covers all hands.

For FOUR at `R=10,t=1`, the required incidence totals are `(3,3,4,4)`, sum14 versus available19; the H316 charter exhibits the feasible construction. This emphasizes that the 8/8/7/7 asymmetry matters beyond final-round unused cards.

## What was verified, and what remains unknown

The [H349 executable audit](h349_universal_chart_covering.py) runs through EVERY original private-card rank multiset of each initial seat, with physical multiplicity <=3, checking a certified move always exists under the constructive charts: **52,890** seat-hand types in FOUR, **22,275** in FIVE, **11,412** in SIX. The universal impossibility itself is combinatorial, not inferred from samples; independent skeptical tests also construct an explicit forbidden SIX hand when the incidence bound is violated.

Collision safety is restricted to the **first simultaneous play and the specified certificate class**. It does not prove that playing an authorized card is optimal, that a later target can be counted, that protected and unprotected filler tradeoffs are beneficial, or that any policy wins the complete game. In particular, H348 exchanges protection of SIX's rank6 for a fourfold reduction of rank1 first-row duplicate-claim risk; that risk transfer is registered for **actual independent full-game testing**, with distinct original-deck posteriors. Do not promote champions from this theorem.

**New counterintuitive hypothesis:** A leaner public chart with exactly the minimum `R-K_i+1` singleton permissions per seat may beat a more permissive chart, even while both are guaranteed to have legal safe moves and cannot triple-spend protected ranks. The sparse chart might preserve unneeded ranks longer at the cost of forgoing rapid two-step first-round counting. Test genuinely paired whole games before claiming any advantage.
