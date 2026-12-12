# H576: Seven exchanges, one simultaneous row shared, and a new FIVE theorem

**December 12, 2026.** Rigorous **perfect-information FIVE STANDARD existence theorem**, not a legal no-postdeal-discussion private-hand policy. Builds on [H569 rank-time separations](H569_FIVE_PURE_MONOPOLY_INTERVAL_TRANSVERSAL_THEOREM.md) and [H575 six-exchange theorem](H575_SIX_EXCHANGE_FIVE_TIMETABLE_THEOREM.md). This is a genuinely new mechanism, **list edge-coloring with simultaneous independent swaps**, not a seventh iteration of the six-distinct-rows Hall matching.

## The theorem

Start from ANY five-seat numerical monopoly deal: each player holds three copies of each of two exclusive ranks, and the ten ranks belong to exactly one player each. Let **seven distinct unordered pairs of players** make a simultaneous reciprocal exchange of one original card each. The seven exchange pairs form a *simple graph* G on the five seats with degree multiset **(3,3,3,3,2)**. At each degree-three seat, exactly two outgoing original cards have one of its original rank values and the third has its other original rank value. At the degree-two seat, the two outgoing original cards have different original ranks. All exchanged physical cards are distinct. Then:

**Every resulting FIVE STANDARD initial deal is winnable within six simultaneous one-card rounds with complete information and cooperation, with no rank collisions in any round.**

Unlike H575, seven exchanges exceed the **six available rounds**. The theorem assigns *disjoint exchanges to the SAME round* when their endpoint seats do not overlap, while preserving every row's complete public multiset.

## Proof: chronological rank blocks + four-list edge coloring

1. H569/H575 show that for every matching of ten ranks into the five original two-rank hands, there exist five chronological cuts of 1,...,10 into six nonempty consecutive blocks separating each original player's two ranks. Equivalently, each rank r has a designated counting row t(r) in 0,...,5, ordered nondecreasingly in r, with t(a) != t(b) for each original seat pair (a,b).

2. For an exchange edge e=(u,v) sending rank x from seat u and rank y from seat v, forbid the time t(x') when seat u must count its OTHER original rank, and the time t(y') when seat v must count its other original rank. The edge can be executed in any of the other **at least four** of six rows. Forbidding those two times prevents conflicts between the required counting singleton and a different outgoing rank.

3. **Four-list edge-coloring lemma for this entire graph family.** Any simple seven-edge graph on five vertices with maximum degree three has a line graph that is **3-degenerate**, provided it has no K4. Proof: if some nonempty subgraph had every edge adjacent to at least four other edges in that subgraph, both endpoints of every edge would have subgraph degree three. All its nonisolated vertices would therefore form a 3-regular graph. On at most five vertices that requires precisely four vertices and all six edges of K4. But G cannot contain K4: the seventh edge would necessarily touch one of its saturated degree-three vertices (there is only one other vertex), violating maximum degree three. Contradiction. Thus every nonempty edge subset contains an edge adjacent to at most three others.

   Repeatedly remove an edge having at most three remaining neighboring edges. Then reinsert edges in reverse order, greedily choosing a time from that edge's allowed list. Each reinsertion encounters at most three already colored adjacent edges but has **at least four permitted times**. Thus a time always exists. Incident exchange edges receive different times, while vertex-disjoint edges MAY share a time. We have colored all seven exchange requests using the six real rounds, regardless of the source-rank orientations and numerical pairing.

4. Construct the parent schedule. At each seat reserve one copy of each original rank in its designated counting row. Also reserve every outgoing physical card in the round assigned to its exchange edge. The edge's forbidden-row conditions mean these reservations never demand two different ranks from the same seat in one row. No original rank is selected as an exchange source more than twice; its third physical copy supplies the counting singleton if neither exchanged copy does. Fill all remaining seat/row slots with unused original cards. Because each rank initially has a unique owner, every row contains five distinct ranks. The prescribed rank blocks count from 1 through 10.

5. In each round execute every assigned reciprocal exchange by swapping the two endpoint cards in that row. Different exchanges in the same row have disjoint endpoints. Every row has **exactly the same rank multiset** before and after swaps; each seat's entire six-card hand becomes precisely its new redistributed hand. The final six-round schedule still counts 1,...,10 and is legal under standard one-card rules. QED.

This proof does not require probability, human-readable prearranged communication after the deal, or any probabilistic behavior by an actual private-hand team. It is a constructive omniscient certificate.

## New exact class and correction for multiple origins

There are C(10,7) = 120 candidate simple seven-edge graphs, but exactly **30** have degree multiset (3,3,3,3,2). Every graph has **6^4 * 2 = 2,592** valid source-rank orientations: each of four degree-three players has six choices for which outgoing edges carry its twice-selected rank, and the degree-two player has two. So each **fixed labeled** pure-monopoly parent has **77,760** distinct resulting numerical rank-hand matrices.

There are **945 * 5! = 113,400** labeled numerical monopoly parent matrices. But a redistributed resulting hand can have several different monopoly origins. We explicitly **avoid** counting all 113,400 * 77,760 descriptions as distinct.

An ending H576 hand has:

- Four seats with rank multiplicity profile **(2,1,1,1,1)**.
- One seat with profile **(2,2,1,1)**.
- Exactly **four** ranks split (1,1,1) among three seats, and exactly **six** ranks split (2,1) among two seats.

Each (2,1) rank reveals its original owner: the seat holding the two copies. The remaining four (1,1,1) ranks originally belonged bijectively to the four degree-three seats. Therefore every possible monopoly origin is found by checking **all 4! assignments** of those four ranks to those four seats, rejecting any assignment where an alleged original owner does not possess one copy, or where the implied directed card transfers do not pair as reciprocal, single exchanges on a simple seven-edge (3,3,3,3,2) graph. There are NO further possibilities.

We exhaustively compute this inverse for each of the 77,760 fixed-parent resulting numerical hands. Rank relabeling makes the canonical-parent inverse distribution identical for each of 113,400 monopoly parents:

| Number of valid monopoly parents for result | Canonical-parent descriptions |
|---:|---:|
| 1 | 39,360 |
| 2 | 30,720 |
| 4 | 1,920 |
| 6 | 5,760 |
| **Total** | **77,760** |

Each result with m valid parents must contribute 1/m to the global distinct-matrix count. The weighted canonical sum is exactly **56,160**. Hence the exact number of NEW distinct numerical rank-hand matrices is

    113,400 * (39,360 + 30,720/2 + 1,920/4 + 5,760/6)
        = 6,368,544,000.

Each of the four (1,1,1) ranks has 3! = 6 distinct physical-copy ownership patterns, and each of the six (2,1) ranks has three. Thus each end numerical matrix corresponds to exactly **6^4 * 3^6 = 944,784** distinguishable-card original deals. Our new class is disjoint from H570-H575 by end-seat numerical multiplicity profile (four seats of (2,1,1,1,1), rather than H575's two or any earlier profile).

| Proven FIVE class | Exact physical original deals |
|---|---:|
| Previously certified H570-H575 | 569,324,114,969,400 |
| **H576 new, disjoint** | **6,016,898,474,496,000** |
| **Cumulative five-player certified** | **6,586,222,589,465,400** |

The exact sample space for FIVE STANDARD under a shuffled deck is 30!/(6!)^5 = **1,370,874,167,589,326,400** distinguishable-card deals. The cumulative mathematical **lower bound** on open-hand winnability is now

    6,586,222,589,465,400 / (30!/(6!)^5)
      = 2,525,198,447 / 525,601,628,552
      = 0.004804396162083374...

That is **0.4804396%**, or approximately **one original FIVE deal in 208.14**, compared with H575's prior one in 2,408. This is **11.57 times** the previous certified fraction. It is NOT the actual winnability probability; the other 99.52% are simply not certified by these theorems. SIX remains universally winnable with omniscience by H560; general FIVE and FOUR remain unresolved.

## Reproducible tests and skepticism

- [H576 integer-free constructive source](h576_seven_swap_edge_coloring.py) builds all 30 graphs, all 2,592 source assignments per graph, appointment colors, full six-row winning schedules, inverse-origin enumerations, original-deal counts and probabilities. It uses standard-library Python plus the already committed H575 parent/rank-cut generators.
- [H576 skeptical original game tests](test_h576_seven_swap_edge_coloring.py) verify unchanged 4/5/6 one-card rules, **all 945 parent numerical pair matchings**, all 127 nonempty edge subsets of each of the 30 exchange graphs, complete 77,760-case inverse census, adversarial canonical-parent real-game replays spanning all 30 graphs, 1,500 new-parent physically replayed winning schedules, and malformed-source rejection. No live strategy is trained on or allowed to consult the original open-hands oracle.
- Local independent implementation before committing: all seven skeptical tests PASS, approximately **4,590 adversarial canonical-parent original-game replays**, **2,500 fresh-parent original-game replays**, and all 77,760 canonical-parent numerical certificates/inverse checks PASS. The complete census is reproducible in under a minute on a typical laptop.
- [H576 four-job independent GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h576-seven-swap-five.yml) runs the canonical original-game skeptics, a separate full numerical census, and two disjoint 4,000-deal original-parent construction jobs. **Independent GitHub verification completed ALL 4/4 jobs SUCCESS** ([run 48957469025](https://github.com/udeudeude/solving-count-to-10/actions/runs/48957469025)): original-engine skeptical seven-test suite, independent full inverse census, and both disjoint 4,000-original-parent certificate shards.

The exact inverse multiplicity histogram is a computer-assisted **finite exhaustive enumeration** over a class mathematically proven winnable. The constructive win theorem itself is a general pen-and-paper proof; the numeric class size is reproducible enumeration with explicit inverse completeness.

## Research judgment and next frontier

The original problem is not solved for legal no-communication play. Nor is universal cheating/open-hands solvability proved for arbitrary FOUR or FIVE hands. Nevertheless, **seven exchanges despite only six rounds** unlock a large previously excluded class through simultaneous execution, an insight from list edge-coloring / scheduling theory.

The immediate next experiment is **eight or more exchanges** with source-rank constraints. Every seat may send at most four original cards (two per rank). Such graphs can have degree four, their line graphs need not be 3-degenerate, and arbitrary lists of four allowed rows need not suffice. Search for alternate coloring certificates, extend the cut choices, or test simultaneous three-way swaps. Do not merely multiply description counts without rigorous inverse-parent deduplication. In parallel, prioritize actual legal private-hand 4/5/6 full-game strategy development and independent full-game holdouts, preserving existing qualified FOUR H384, FIVE H398, SIX H196 champions.
