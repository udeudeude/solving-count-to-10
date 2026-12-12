# H593: withholding paradox in **every** STANDARD player count (FOUR/FIVE/SIX)

December 12, 2026. [Executable original-game skeptical certificate](test_h593_withholding_paradox.py).
This is an **offline mathematical counterexample**, not a new hidden-hand policy.

**Theorem (strict original 30-card counterexamples).** For each STANDARD
player count 4, 5 and 6, there is a legal originally dealt game and an
identical fully played public prefix with two physically possible penultimate
full-row actions differing in only ONE seat's chosen card:

* **FAST** increases the counting target from 8 to 9 on the penultimate
  round, yet makes a complete victory impossible even with omniscient future
  cooperation.
* **SLOW** leaves the target at 8 on that round, but makes a fully physical,
  rules-compliant victory possible in the final round, reaching 11.

Thus immediate counting progress is **not monotone in remaining mathematical
winnability**, even with a single-seat intervention, and the phenomenon
holds under all three different original STANDARD round caps.

## Exact witnesses

Rows list cards simultaneously played by seats in ascending seat order.
The listed residual holdings are physically held **just before** the
penultimate round. The initial deal is reconstructed for each seat by
concatenating its public-prefix column and its listed residual hand.

### FOUR (8/8/7/7, exactly seven full rounds; two unplayed)

First five original rows:

    (1,2,5,6)    1 -> 3
    (3,4,2,7)    3 -> 5
    (5,3,6,9)    5 -> 7
    (6,4,7,10)   7 -> 8
    (7,5,9,10)   8 -> 8

Residual hands by seat: (8,10,1), (8,1,4), (8,2), (9,3).

Penultimate **FAST** (10,8,2,3) advances 8 -> 9 and irreversibly
exhausts the last rank-10 card. There are exactly four legal final rows,
and NONE can reach 11.

Penultimate **SLOW** (8,8,2,3) remains at 8; last row (10,1,8,9)
counts ranks 8,9,10 in order, reaching 11. Seats 0 and 1 each retain
exactly one unplayed card.

### FIVE (6 cards each, six rounds)

First four original rows:

    (1,2,9,9,10) 1 -> 3
    (3,4,1,2,10) 3 -> 5
    (5,6,7,7,3)  5 -> 7
    (7,6,6,4,5)  7 -> 8

Residual hands: (8,10), (8,1), (8,2), (9,3), (4,5).

**FAST** (10,8,2,3,4) advances 8 -> 9 but exhausts rank 10;
the compulsory last row (8,1,8,9,5) only reaches 10.

**SLOW** (8,8,2,3,4) remains 8; the compulsory last row
(10,1,8,9,5) reaches 11.

### SIX (5 cards each, five rounds)

First three original rows:

    (1,2,3,6,7,9) 1 -> 4
    (4,5,1,2,9,10) 4 -> 6
    (6,7,3,4,5,10) 6 -> 8

Residual hands: (8,10), (8,1), (8,2), (9,3), (4,5), (6,7).

**FAST** (10,8,2,3,4,6) advances 8 -> 9 but exhausts rank 10;
the compulsory last row (8,1,8,9,5,7) only reaches 10.

**SLOW** (8,8,2,3,4,6) remains 8; the compulsory last row
(10,1,8,9,5,7) reaches 11.

## Independent verification and epistemic scope

1. Every reconstructed original full deal has exactly three copies each of
   ranks 1 through 10, 30 physical cards, proper hand lengths and one card
   per active player per complete row.
2. The official \`game.play\` and an independently implemented rank-count
   interpreter agree. \`independent_replay\` independently verifies original
   card ownership and the winning and losing trajectories.
3. ALL legal final actions following FAST are enumerated: exactly four
   possible last rows in FOUR, and one each in FIVE and SIX. Each fails.
4. The SLOW winners are valid full original games, with no invented eighth
   FOUR round and exactly two original FOUR cards unused.

This does NOT imply that a player could privately diagnose the paradox.
The only changed player is seat 0, holding ranks 8 and 10; two earlier
rank-10 cards are publicly spent, but seat 0 does not privately monopolize
rank 8. The *other seat's simultaneous choice* to play 8 is what turns
seat 0's withholding into a winning coordinated action. The witnesses
therefore defeat the general intuition that greedier immediate counting is
always beneficial, but do **not** improve the current genuine hidden-hand
champions FOUR H384, FIVE H398 and SIX H196. No original-game holdouts
are used. Three-player two-card mode is not involved.

**Cross-disciplinary hypothesis:** A preannounced congestion-control
protocol might intentionally permit a controlled current-rank collision
to delay consumption of a public last-copy high rank, when a private
one-seat rescue is otherwise impossible. Test this only with correct
policy-conditioned original-deal posteriors and actual matched full-game
wins; prior late solo-veto experiments mostly failed.
