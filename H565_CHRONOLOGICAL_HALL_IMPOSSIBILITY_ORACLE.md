# H565: exact chronological Hall obstruction oracle for 4/5/6 original deals

**December 11, 2026.** Generalize H564's sharp-time lower bound into a standard-library exact dynamic program that works on *any* physically legal FOUR/FIVE/SIX deal. Its purpose is to search for genuine impossible initial deals, not to optimize the real hidden-hand play strategy.

## Mathematical definition and guarantee

For an initial physical deal, let `S_r` be the set of seats holding at least one copy of rank `r`. A contiguous run `[a,b]` of needed ranks can be counted in **one** simultaneous row only if ranks `a,...,b` have **distinct representative seats**. This is a finite Hall matching condition on supports `S_a,...,S_b`.

Let `L(H)` be the *minimum number of consecutive rank blocks* into which one can partition ranks 1 through 10 such that each block separately admits such an injective rank-to-seat assignment. Every actual winning game creates exactly such a block partition: its successive productive rounds count disjoint consecutive runs, and any one row can play at most one card per seat. Empty-progress rows are omitted.

Therefore:

**Theorem:** Every full-information winning game on original deal `H` requires **at least `L(H)` full simultaneous rounds**. If `L(H)` exceeds the official available number, that legal physical deal is **provably unwinnable**, regardless of card collisions, private information, advance planning, communication, or cheating.

**Converse is FALSE / not asserted.** `L(H) ≤ R` does **not** guarantee a winning schedule. Rank-block matchings may demand the same physical card or seat's scarce copies in incompatible rounds, and filler cards in non-designated seats must also be played. A timed-out exact solver is not evidence of unwinnability.

## Exact algorithm

[H565 chronological Hall source](h565_chronological_hall_lower_bound.py) represents each rank's physical seat support as a small 4-, 5-, or 6-bit mask. For each starting rank, a subset-state matching dynamic program adds consecutive ranks until no injective seat assignment remains. An outer ten-rank shortest-partition dynamic program computes the minimum number of matchable blocks, and reconstructs an optimal rank-block partition. The whole procedure has tiny bounded complexity for these fixed parameters, uses Python standard library only, and has **no sampling approximation** in a single-deal result.

[Independent skeptical test](test_h565_chronological_hall_lower_bound.py) implements an unrelated complete brute-force check: all `2^9=512` possible ways to cut the ten consecutive ranks into blocks, and every seat permutation for each candidate block, then compares the exact minimum with H565. It additionally checks original 30-card physical conservation and agrees with H564's exact clustered adversarial deals (lower bounds **7/6/5** for FOUR/FIVE/SIX). [Four-job GitHub audit and 90,000 new original physical-deal cohort workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h565-chronological-hall.yml), queued at initial inspection.

## First original-deal survey (local computation)

A frozen, reproducible **30,000 new original shuffled decks per count** (90,000 total, no championship holdouts) gave these *exact per-deal lower-bound values*:

| Variant | Number of deals with Hall lower bound 2 | Bound 3 | Bound 4 | Bound at full legal horizon | Hall-certified impossible deals |
|---|---:|---:|---:|---:|---:|
| FOUR (30,000) | 0 | **29,938** | 62 | 0 at 7 | **0** |
| FIVE (30,000) | **27,392** | 2,608 | 0 | 0 at 6 | **0** |
| SIX (30,000) | **29,972** | 28 | 0 | 0 at 5 | **0** |

FOUR original seeds `20417900000–20417929999`; FIVE `20418000000–20418029999`; SIX `20418100000–20418129999`. The table measures only the *theoretical* lower bound, not complete-game victories or probabilities of impossibility. The gap between typical random deals and H564's carefully clustered worst-case deals is exceptionally large, making random searching a poor way to find a short Hall obstruction certificate.

For the H564 clustered adversarial deals (not sampled above), the same exact H565 lower-bound algorithm returns precisely **7 FOUR**, **6 FIVE**, **5 SIX**, matching their rigorous pigeonhole lower bounds and explicit winning schedules.

## Status and next experiment

**Proved:** The single-deal lower-bound algorithm and the condition that any `L(H)>R` witness is a complete-game impossibility certificate. The H564 worst-case round limits are precisely reproduced. Local original-deal sample found **no** certified impossible deals. This is NOT a universal winnability theorem for FOUR or FIVE.

**Next:** Deliberately optimize legal ownership configurations to make `L(H)` as large as possible, starting from the clustered deadline-tight H564 examples, using seat-card swaps and adversarial search. Find an actual `L(H)>R` deal, or prove an extremal combinatorial upper bound `L(H)≤R` across all legal physical deals. Even if an upper bound holds, independent complete-game integer models are still needed to address global physical card usage and filler constraints. All such work stays outside legal post-deal communication, with no changes to qualified private-hand champions H384 FOUR, H398 FIVE, H196 SIX.
