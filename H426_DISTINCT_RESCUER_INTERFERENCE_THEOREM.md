# H426: Two independently certain rescues can jointly destroy victory

**Exact finite theorem, December 10, 2026.** Under the ORIGINAL
30-card deck (three physical copies of each 1–10), for **each of FOUR,
FIVE and SIX** players in the standard one-card-per-active-seat variant,
there is a legally reachable penultimate-round information state and a
joint incumbent action that loses, such that either seat 0 or seat 1
**independently** switching to an alternative card guarantees victory
with the other seats following the incumbent action, but BOTH seats
switching together necessarily loses. Their alternative ranks are
**different: 7 and 8**. This counterexample remains true for the
FOUR standard rule of exactly seven full rounds; no invented eighth round.

An independently executable physical original-game proof is in
[h426_distinct_rescuer_interference_theorem.py](h426_distinct_rescuer_interference_theorem.py).
It validates the threefold original 30-card multiplicities, full hand
sizes, rank-target evolution, availability of every played card,
publicly attributed one-card choices, engine replay and EVERY
legal last-round choice. The scripted winning choices can be agreed upon
before the deal and require no postdeal discussion or extra information.

## Physical witness for FOUR

Five public rows, columns are seats 0 through 3:

| Row | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Target after |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 9 | 10 | 3 |
| 2 | 3 | 4 | 5 | 10 | 6 |
| 3 | 6 | 7 | 8 | 1 | 9 |
| 4 | 2 | 3 | 6 | 7 | 9 |
| 5 | 4 | 5 | 6 | 8 | 9 |

True remaining private cards, disclosed **only as a postgame proof
witness**, not available to a playable policy: seat 0 has 9,7,4;
seat 1 has 9,8,5; seat 2 has 10,2; seat 3 has 1,3.

Incumbent sixth row (9,9,10,1) loses because 9 collides.
Changing ONLY seat 0 to 7 gives (7,9,10,1), with unique 9 and 10 in
order, hence immediate victory. Changing ONLY seat 1 to 8 gives
(9,8,10,1), likewise immediate victory. Changing BOTH gives
(7,8,10,1): 9 is absent from the sixth row, and rank 10 has already
been consumed. Even though the seventh row could contain a unique 9,
it cannot also contain the needed 10. Exhaustive testing of all legal
seventh-row combinations confirms defeat.

## Physical witnesses for FIVE and SIX

FIVE has four public prefix rows:
(1,2,3,4,9), (5,6,7,8,10), (2,4,5,6,7), (4,5,6,8,10).
Remaining hands: (9,7), (9,8), (10,2), (1,1), (3,3).
The incumbent fifth row (9,9,2,1,3) fails. Either seat 0 switching
to 7 or seat 1 switching to 8 produces 9 as the unique fifth-round
card and leaves 10 as a unique sixth-round card, winning. If both
switch, neither fifth nor sixth round can uniquely advance through 9.

SIX has three public prefix rows:
(1,2,3,4,9,10), (5,6,7,8,10,2), (5,5,6,6,7,8).
Remaining hands: (9,7), (9,8), (10,2), (1,1), (3,3), (4,4).
Exactly the analogous construction holds for the fourth and fifth rows.

In every case, concatenating each seat's own prefix cards and
remaining hand yields a valid untouched initial original-deck deal
with exactly three copies of each rank. No opponent sees private hands
during actual play.

## Consequence and limits

**Theorem:** A "use every independently winning rescue" rule is NOT
pointwise safe. Independently validated successful unilateral actions
do not compose monotonically, even when their replacement ranks differ.
Distributed coordination must avoid simultaneous over-corrections, not
merely detect several acceptable alternative seats.

This is a constructive existence result. It is **not** evidence that
either seat can infer its winning substitute from its own information,
nor a claim that any current champion actually enters this precise
prefix state or loses at measurable frequency.

The companion preregistered [H425 census](H425_FROZEN_RESCUER_INTERFERENCE.md)
separately tests how frequent incompatible rescuer pairs really are
under frozen H384/H398/H196 champion prefixes on 1,800 new physical
deals. Its results must not be inferred from this theorem alone.
