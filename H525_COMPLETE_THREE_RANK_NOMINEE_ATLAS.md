# H525 complete exact public nominee allocation theorem, STANDARD 4/5/6

**December 11, 2026. Pure mathematical analysis, no game-win claim.**
For each of the first three ranks, assign a *nonempty*, publicly fixed
disjoint set of players as eligible claimants, with all active seats assigned
to exactly one rank. Each claimant who owns its nominee rank plays it;
other players use a future filler, where possible. Let E mean exactly
one selected claimant privately holds at least one physical copy of
each of ranks 1, 2 and 3. E is an original-deck, fully specified
occupancy event, not a playable oracle or exact complete-game outcome.

Two independently implemented integer methods calculate P(E):
sequential allocation of the three copies of each rank to remaining
physical hand slots using hypergeometric weights; and assigning three
distinct labeled physical copies of each rank using multinomial weights,
then distributing all 21 remaining labeled physical cards among seats.
Both use the exact original 30-card dealer and hand sizes FOUR8/8/7/7,
FIVE6/6/6/6/6, SIX5/5/5/5/5/5.

**Complete global enumeration across all nonempty fixed disjoint nominee
charts**, not just H522's role-size (1,2,1) template:

| STANDARD count | Distinct seat-to-rank charts | Global maximum P(E) | Worst P(E) |
|---|---:|---:|---:|
| FOUR | 36 | **1918342/8254125 = 23.241010%** | **13150193/71535750 = 18.382687%** |
| FIVE | 150, by equal-seat symmetry | **26882957/150225075 = 17.895120%** | **4236511/40060020 = 10.575409%** |
| SIX | 540, by equal-seat symmetry | **14735/78039 = 18.881585%** | **669245/12018006 = 5.568686%** |

FOUR's global optimum remains H522's surprising long-seat phenomenon:
assign rank1 and rank3 to the two eight-card seats, and rank2 to BOTH
seven-card seats. Exactly six distinct chart assignments attain the
global maximum (permutations of the three rank roles). FIVE's best
group sizes are permutations of 1/2/2; SIX's unique optimal size profile
is 2/2/2. Unbalanced SIX 1/2/3 charts achieve only **22580/182091 =
12.400393%**, versus 18.881585% when balanced. SIX 1/1/4 charts achieve
a mere 5.568686%. These fractions are exact over uniformly shuffled
physical original deals, not sample estimates.

For equal-sized FIVE and SIX hands, group *sizes* exhaust chart
probabilities: any permutation of seat labels preserves the uniform
physical dealing distribution. This makes the 6 and 10 group-size
compositions a complete enumeration of respectively 150 and 540
particular charts. FOUR has heterogeneous seat lengths, so all 36
individual assignments are enumerated.

This is a **restricted policy class optimum**, not proof that pure
nominee ownership is the correct objective, nor that a winning game is
more likely. The real private opening policy could be forced into
rank1..3 when a player lacks any rank4..10 filler, and future-rank
collision/resource cost is not in E. H519 and the newly completed H521
full-game tests demonstrate the sharp gap between opening progress
and actual victory. H523's already-frozen SIX 1/2/3 versus 3/2/1
opening trial is now an intentionally skeptical comparison of worse
occupancy charts against the mathematically optimal 2/2/2 baseline.
Never retrofit its prospective protocol after observing outcomes.

Reproduce with `python -m unittest -v test_h525_full_claimant_atlas`
and `python h525_full_claimant_atlas.py`; all FOUR 36 charts and each
FIVE/SIX composition are independently crosschecked by both routines.
THREE two-distinct-card variant is not optimized. No championship
holdouts were used.
