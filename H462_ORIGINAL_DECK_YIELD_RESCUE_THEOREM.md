# H462 exact theorem: yielding the counted rank can rescue original FOUR, FIVE, and SIX

**December 10, 2026. Mathematical existence result, not empirical champion improvement.**

The intuition "playing the number the team is trying to count must be better than not playing it" is false. There are **fully legal, independently checkable original 30-card deals for all THREE primary STANDARD variants** with a fixed publicly attributable pre-agreed action sequence such that replacing just one player's play of target 8 with an obsolete 2 turns a losing game into a winning one. No player learns anyone else's hand or discusses tactics after dealing. There is no eighth four-player turn.

Reproducible source: [h462_original_reachable_yield_witness.py](h462_original_reachable_yield_witness.py). [Independent real engine skeptical tests](test_h462_original_reachable_yield_witness.py).

## Exact FOUR witness: target collision repair in the final seventh row

The first SIX public rows (seats 0,1,2,3 in order) are:

```
1 2 3 8  => target 4
4 5 6 7  => target 8
1 2 3 4  => target 8
1 3 4 5  => target 8
5 6 6 7  => target 8
7 9 9 10 => target 8
```

Original remaining hands before the final turn: seat 0 **(2,8)**, seat 1 **(8,10)**, seat 2 **(9)**, seat 3 **(10)**. Note this is exactly an 8/8/7/7 full original deal, with no card invented or revealed privately.

- Incumbent final row: **8,8,9,10**. Two eights collide, target stays 8, LOSS.
- Yielding final row: **2,8,9,10**. Unique 8,9,10 advance to 11, WIN. Seat 0 keeps the 8 unused.
- Both cases consume exactly SEVEN full rows and leave **two cards unused**, one each in seats 0 and 1.

This proves that a **single-seat yield** is sometimes the exact opposite of H458/H460's harmful single-seat extra target injection.

## FIVE and SIX witnesses: rescue by un-extinguishing the rank

FIVE's four prior public rows, five seats in order:

```
1 2 3 4 5     => target 6
6 7 1 2 3     => target 8
4 5 6 7 9     => target 8
6 7 9 10 10   => target 8
```

FIVE's remaining private pairs, by seat: **(2,8), (3,8), (4,8), (1,9), (5,10)**.

SIX's three prior public rows, six seats in order:

```
1 2 3 4 9 10  => target 5
5 6 7 1 2 3   => target 8
4 5 6 7 9 10  => target 8
```

SIX's remaining pairs: **(2,8), (3,8), (4,8), (1,9), (5,10), (6,7)**.

For both counts, the incumbent penultimate row has **three eights**: `8,8,8,1,5` (FIVE), or `8,8,8,1,5,6` (SIX). All three target copies collide and are exhausted, so the next compulsory row lacks an 8. Both lose.

Yielding seat 0's 8 to obsolete 2 instead gives **two eights** in that penultimate row, leaving target 8 uncounted but its final physical copy privately saved. In the *compulsory* final row, **8,3,4,9,10** (FIVE), or **8,3,4,9,10,7** (SIX), all of 8,9,10 are unique. Both win. Every rank 1..10 exists exactly three times in the original hands; SIX has 5 rounds, FIVE 6 rounds, all players active each round.

## Precise limits of the theorem

This is an **existence proof** and an information-channel counterexample. It does **not** show that the current H384/H398/H196 champions make these particular choices, that H461's hash elects the beneficial player, or that a player can identify a yielding rescue prospectively from only public history and their private hand.

If FIVE/SIX's penultimate row leaves the current target `t` unchanged, the final round has only `n` plays; therefore `t >= 11-n` is a **necessary** counting-capacity condition for an eventual win. Here `t=8` satisfies that bound in both. Leaving an originally doomed three-copy target collision at two copies matters because a **third copy can still be forced into a unique singleton the following round**.

H461's prospectively frozen one-nominee YIELD trial tests whether any actionable predictive signal exists; the mathematical constructions neither validate its expected efficacy nor consume its independent paired development seeds. Preserve the distinctions mathematical proof, possible private information, and measured win rate.
