# H281 exploratory: can all ranks be counted in five fixed pairwise rounds?

**Exploratory exact integer schedule feasibility only, December 8, 2026.** [Executable reproduction](h281_pair_rounds_exploratory.py). This deliberately stronger retrospective schedule is **NOT** a privately executable live no-discussion team strategy, and no universal claim is proved.

## Unexpected asymmetry by player count

Require each fixed round to display exactly one copy of two consecutive ranks: round1 ranks1+2, round2 ranks3+4, round3 ranks5+6, round4 ranks7+8, round5 ranks9+10. FOUR has eight possible rounds with its 8/8/7/7 hands, but the target ranks must still appear in these first five prescribed rounds; FIVE has six; SIX five. This is stronger than H280's arbitrary nondecreasing counting times. The source solves a binary linear feasibility program with one physical card per active seat per round, exactly one prescribed copy of each target in its paired round, and independent original engine physical replay for every found witness.

| Original-deal construction | FOUR fixed-pair schedule | FIVE fixed-pair schedule | SIX fixed-pair schedule |
|---|---:|---:|---:|
| 600 pseudorandom uniform original decks per count | 600/600 feasible | 600/600 feasible | 600/600 feasible |
| 600 rotated, rank-clustered original deck arrangements per count | **402/600** feasible; 198 solver-infeasible | **516/600** feasible; 84 solver-infeasible | **600/600** feasible |

Further exploratory SIX stress cases: 3,000/3,000 fixed-pair feasible, comprising 1,000 uniform, 1,000 jitter-clustered, 1,000 block-clustered original physical decks. These were run with local Python/SciPy integer feasibility and real rule simulation; independent GitHub experiment verification is still appropriate. They are **exploratory, not untouched holdout data**, because the hypothesis and setup were examined before this record. Source command: `python h281_pair_rounds_exploratory.py 6 stress 3000`.

### Provable FOUR/FIVE obstruction, absent in SIX

If a single player holds all three copies of both ranks 1 and 2, the paired rank1+2 first round is impossible: that player cannot play two cards at once, and nobody else has either rank. FOUR permits a player with at least six cards; FIVE permits exactly six; SIX holds only five per seat, so this **specific obstruction is impossible** in SIX. Explicit valid FOUR physical partition:

- Seat0: [1,1,1,2,2,2,3,3]
- Seat1: [3,4,4,4,5,5,5,6]
- Seat2: [6,6,7,7,7,8,8]
- Seat3: [8,9,9,9,10,10,10]

Explicit FIVE partition: one seat holds each complete consecutive triple pair [1,1,1,2,2,2], [3,3,3,4,4,4], [5,5,5,6,6,6], [7,7,7,8,8,8], [9,9,9,10,10,10]. The fixed pair schedule is impossible for both examples, but the H280 unrestricted exact full-game integer solver independently found WINNING PHYSICAL SCHEDULES for both. Thus **failure of a rigid timetable must never be confused with impossibility of winning the game**.

For SIX, even an extreme triple-cluster arrangement [1,1,1,2,2], [2,3,3,3,4], [4,4,5,5,5], [6,6,6,7,7], [7,8,8,8,9], [9,9,10,10,10] has a verified fixed-pair winner:

- Seat0: [1,1,2,1,2]
- Seat1: [2,3,3,4,3]
- Seat2: [4,4,5,5,5]
- Seat3: [7,6,6,7,6]
- Seat4: [8,8,7,8,9]
- Seat5: [9,10,10,9,10]

This exact full original physical winner counts consecutive rank pairs after five rounds; it is a centralized hindsight schedule, not a decentralized policy.

## Mathematical route and next skeptical experiments

Interpret each player-to-rank card as a bipartite multigraph edge. Edge coloring and decomposing a regularized bipartite graph into matchings explain why schedules can often be constructed; see [König's bipartite edge-coloring theorem](https://opentext.uleth.ca/Combinatorics/sect_colouring-Edges.html). **Ordinary edge coloring does NOT prove the prescribed rank-pair color requirement**, so it would be an error to infer a universal fixed-pair SIX theorem from the general theorem. Seek a full Hall/matching construction, or adversarial concentration counterexample, for SIX; test fresh prereregistered allocations and an independently implemented solver. Separately test whether a public *tempo* protocol that aims to count rank pairs can improve lawful actual no-talk victories. Compare FOUR and FIVE to SIX instead of transferring a strategy without analyzing different hand capacities. No three-player computation. Existing live champions unchanged FOUR H262, FIVE H216, SIX H196.
