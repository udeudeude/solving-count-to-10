# H562–H563: universal collision-free schedules for FOUR/FIVE/SIX, and an exact open-hands solvability oracle

**December 11, 2026. Status:** the collision-free scheduling theorem is PROVED for every initial physical deal and every standard player count FOUR/FIVE/SIX. Its constructive source and skeptical tests are committed; separate GitHub runs were queued at initial inspection. An independent local integer-programming implementation also found wins on adversarial examples and initial random cohorts. **No universal-winnability proof for FOUR or FIVE has been established.**

## Exact mathematical theorem: simultaneous rank collisions are NEVER physically inevitable

For any original legal standard deal:

- **FOUR:** seats hold 8/8/7/7; choose *any* one card to remain permanently unplayed from each eight-card seat. The remaining 28 cards can be scheduled into exactly **seven** simultaneous rounds, one card per seat each round, such that **every numerical rank appears at most once in any round**.
- **FIVE:** all thirty cards can be scheduled into exactly **six** simultaneous five-player rounds with no repeated rank within any round.
- **SIX:** all thirty cards can be scheduled into exactly **five** simultaneous six-player rounds with no repeated rank within any round.

This is a universal existential theorem: there are **zero** initial deals, for any of these player counts, in which avoiding same-round duplicate rank plays is physically impossible. It is **not** a universal winning theorem for FOUR/FIVE: singletons can be played before their rank becomes the current target, effectively wasting them.

### Proof (constructive and self-contained)

After the optional FOUR surplus removal, let `R` be the legal rounds remaining (7,6,5 respectively). Each player has exactly `R` cards; every rank has at most `R` remaining cards (initially three). Induct on `t`, the number of rows still to allocate, maintaining `t` cards per player and at most `t` copies of each rank.

Construct a directed network `source → player → rank → sink`. A source-to-player arc is required to carry precisely one unit; a player-to-rank arc exists when that player holds a rank and has upper capacity one. If rank `r` has `a_r` remaining copies, its rank-to-sink arc has integer bounds `floor(a_r/t)` and `ceil(a_r/t)`. Total sink-to-source circulation is fixed to the number of players.

The flow `h[s,r]/t` along player/rank connections, where `h[s,r]` is that player's current multiplicity of the rank, is an explicitly feasible **fractional** circulation. Each player sends exactly one unit; each rank receives precisely `a_r/t`; all edge capacities hold because `h[s,r] ≤ t`. The integral-circulation theorem with integer lower/upper bounds then guarantees an **integral** circulation. It picks exactly one rank card from each player. Since `a_r ≤ t`, rank-to-sink flow is at most one, so the selected row is collision-free. If `a_r=t`, its lower bound is one, forcing its selection, so after this row it has at most `t−1` copies. All other ranks already had at most `t−1`. Players likewise have exactly `t−1` cards. Induction completes all rows.

Equivalently, this is the `maximum degree` edge-coloring theorem for bipartite multigraphs: physical cards are edges between a player and a rank, and each color is a simultaneous round. After optional FOUR leftovers, the maximum graph degree is exactly 7/6/5 and hence that many edge colors suffice.

**Important distinction:** this theorem is stronger than collision avoidance by chance but weaker than H560's unconditional **SIX complete victory**. In FIVE/FOUR, a collision-free schedule may count only nine ranks, or fewer, because rank 10's available singleton rows may all precede the round that first counts rank 9.

## Efficient and exact best ordering of a given collision-free partition

[H562 standard-library algorithm](h562_rainbow_permutation.py) constructs one arbitrary valid collision-free partition using integer flow, then searches all possible *orders* of the 5/6/7 rows via an exact subset dynamic program (at most `2^7 × 7` transitions). For a used-row subset retain the maximum public next-target reached; a higher current target can never be harmed relative to a lower target by playing an identical next row, so dominated states may be discarded. The dynamic program returns the highest reachable count for that fixed partition, and an actual optimal row permutation. The [independent test](test_h562_rainbow_permutation.py) crosschecks against full brute-force permutation enumeration and replays real physical cards and the actual game engine. This is an **aftergame omniscient oracle**, not a playable policy.

Important limitations: a failed fixed-coloring row permutation does **not** mean the original hand is impossible to win. Recoloring the same physical cards, or allowing some duplicate numbers within other rounds, can rescue the deal. In FOUR, the automatic chosen unused card from each long seat is also an arbitrary choice, not a globally optimal choice.

## Independent exploratory checks, genuinely new original deals

A separate local implementation using `scipy.optimize.milp` to assign all physical cards to collision-free rows, followed by exhaustive optimal row reordering, was run on **2,000 original shuffled deals per count**:

| Variant | Full wins for one arbitrary collision-free coloring, after optimal row ordering | Fixed-color failures |
|---|---:|---:|
| FOUR | **1,968 / 2,000 = 98.40%** | 32 |
| FIVE | **1,998 / 2,000 = 99.90%** | 2 |

These are exploratory, *offline* numerical observations about a particular independently produced coloring, **not** proof of universal winnability. The separate fixed-color results are not automatically the same as the H562 source, which uses a different algorithm for choosing the initial coloring.

Concrete FOUR fixed-coloring failure: **seed 20701241029**, original FOUR hands `[[9,10,3,4,1,7,5,7],[1,8,10,3,6,8,9,3],[5,2,8,2,1,2,5],[9,7,4,6,4,6,10]]`; one coloring and every permutation of its rows stopped at target 10. Independent **exact full-game integer programming** found a *different collision-free coloring with a win*. FIVE similarly: seeds **20701251826** and **20701252380** fail some first fixed colorings but independent exact integer programming finds full **collision-free** winning schedules.

This is a falsification of the tempting but invalid inference that one failed ordered coloring proves an impossible deal.

## Independent exact complete-game mathematical formulation

[H563 independent full-game integer program](h563_exact_open_hands.py) introduces `x[s,r,t]` for which rank each player plays each round and `y[r,t]` for each rank's designated singleton counting round. Exact constraints enforce:

1. One card per active player per round.
2. No use of more copies of a rank than the original player actually holds, with exactly seven rounds for FOUR (two long-seat leftovers).
3. Exactly one designated singleton round for each of ten ranks; that round uses exactly one copy of that rank.
4. Designated rounds are nondecreasing in numerical rank, allowing adjacent ranks to count simultaneously.
5. Optional extra constraint: no rank collisions in *any* row.

Any solver-returned schedule is then **independently physically replayed** to certify a legal win; there is no hidden-hand leakage because the solver is deliberately a full-information offline oracle. Solver status `infeasible` on a valid full model would be significant evidence of an actual impossible deal; a timed-out or otherwise unresolved solve is **not** evidence of impossibility. Tests and independent GitHub physical cohorts are [H563 skeptical suite](test_h563_exact_open_hands.py) and [workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h563-exact-open-hands.yml). This is a complementary and stronger feasibility test than reordering one arbitrary coloring.

Local trials of the same full-game integer model found winning schedules for **100 new FOUR**, **at least 85 new FIVE**, and several extreme sorted/concentrated initial deals. Furthermore, it found *rainbow* wins for the five fixed-color failure seeds listed above. Those samples do **not** establish a universal theorem.

## Research implications

**Established mathematically:** Unavoidable repeated numbers in a simultaneous row are *never* the physical reason a FOUR/FIVE/SIX initial deal must fail. The main question is **chronological sequencing**, compounded in real play by private information and lack of communication after dealing.

**Established empirically:** One globally coordinated offline coloring, even with its rows ordered optimally after seeing all hands, wins extremely often in sampled FOUR/FIVE deals. Failure examples of one coloring admit other complete winning schedules. No original FOUR or FIVE deal has yet been proved impossible, but neither player count has a universal-winnability proof.

**Next:** use the exact H563 model to search adversarial original hands at the edges of rank concentration and contiguous ownership. Then seek an integral-flow theorem *with chronological singleton constraints*, upgrading universal collision-free colorability to universal FOUR/FIVE winnability, or obtain a genuine solver-certified physical counterexample. Neither fixed-color false negatives nor time-limited solver uncertainty may be reported as impossible deals.

Existing legal private-information champions remain FOUR H384, FIVE H398, SIX H196; no championship holdouts consumed. H561's negative complete-game FOUR result remains the operative caution against promoting omniscient opening or scheduling ceilings to playable strategy improvements.
