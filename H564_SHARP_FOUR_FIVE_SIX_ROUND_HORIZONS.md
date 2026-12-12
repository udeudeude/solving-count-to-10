# H564: the official FOUR/FIVE/SIX round limits are all mathematically SHARP

**December 11, 2026. New rigorous extremal theorem.** For each one-card STANDARD player count FOUR, FIVE and SIX there exists a legal initial 30-card deal that cannot possibly count 1 through 10 in fewer than the *entire* permitted number of rounds, **even with open hands, an omniscient coordinator and perfect communication**. Explicit legal collision-free schedules show success in precisely that many rounds. This is a constructive mathematical theorem about the time required, not an empirical probability or a claim that any original deal is impossible.

| Standard players | Legal complete simultaneous rounds | Exactly this many **necessary** for the explicit adversarial deal | Is the round limit sharp? |
|---|---:|---:|---|
| **FOUR**, 8/8/7/7 cards, two permanently unused | 7 | **7** | PROVED |
| **FIVE**, six cards per seat | 6 | **6** | PROVED |
| **SIX**, five cards per seat | 5 | **5** | PROVED |

The same deceptively simple adversary works in all variants: sort the original thirty physical cards by rank, with three copies of ranks1–10, then deal consecutive blocks to the seats until each seat reaches its exact legal capacity. This is a valid though highly nonrandom initial deal in every variant.

## The mathematical lower-bound mechanism

Let `t_r` be the earliest round in which the game actually **counts** numerical rank `r`. Every successful game has the nondecreasing sequence

`1 ≤ t_1 ≤ t_2 ≤ ... ≤ t_10 ≤ R`,

where `R` is the maximum legal number of rounds. Since a player can supply only one card in any round, if a consecutive interval of `k` ranks has all its physical copies held by fewer than `k` seats, those `k` ranks **cannot all count in the same round**. Consequently at least one strict chronological increase must occur somewhere between consecutive ranks in that interval.

We exhibit `R−1` such intervals whose *internal adjacent-rank boundaries are pairwise disjoint*. Thus there must be at least `R−1` different strict increases in the sequence `t_1,...,t_10`, forcing `t_10 ≥ R`. All statements follow from the one-card-per-seat rule and Hall's pigeonhole principle; duplicates or exotic filler choices cannot bypass the lower bounds.

### FOUR: six independent forced chronological separations

The physical clustered deal is:

| Seat | Eight/seven-card hand |
|---|---|
| 0 | 1,1,1,2,2,2,3,3 |
| 1 | 3,4,4,4,5,5,5,6 |
| 2 | 6,6,7,7,7,8,8 |
| 3 | 8,9,9,9,10,10,10 |

Six obstructed consecutive rank intervals:

| Rank interval | All physical copies in seats | Forced strict boundary belongs to |
|---|---|---|
| 1–2 | {0} | 1/2 |
| 2–4 | {0,1} | 2/3 or 3/4 |
| 4–5 | {1} | 4/5 |
| 5–7 | {1,2} | 5/6 or 6/7 |
| 7–9 | {2,3} | 7/8 or 8/9 |
| 9–10 | {3} | 9/10 |

Every row in this table requires at least one strict increase in `t_r`, and its possible boundaries are disjoint from those of every other row. Thus there are at least six increases, giving **at least seven rounds**. This does *not* require playing an illegal eighth row or making either long seat discard two cards in an individual turn.

### FIVE: five forced separations

Five six-card hands: `111222`, `333444`, `555666`, `777888`, `999(10)(10)(10)`. Each adjacent pair `(1,2),(3,4),(5,6),(7,8),(9,10)` is wholly owned by one player. Since the owner cannot play both numbers in one row, each pair forces one strict increase. These five disjoint boundaries imply **at least six rounds**.

### SIX: four forced separations

Six five-card hands:

`11122`, `23334`, `44555`, `66677`, `78889`, `99(10)(10)(10)`.

The four obstructed consecutive intervals are **1–3** (only seats 0,1), **3–5** (only seats 1,2), **6–8** (only seats 3,4), and **8–10** (only seats 4,5). Each three-rank interval is confined to two seats and therefore cannot all count in one row. Their internal boundary sets are respectively `{1/2,2/3}`, `{3/4,4/5}`, `{6/7,7/8}`, and `{8/9,9/10}`, disjoint. Thus at least four strict increases, requiring **at least five rounds**. In particular, H560's unconditional SIX five-round win construction is sharp: no universal four-round SIX theorem is possible.

## Explicit upper-bound winning certificates

The following rows are actual seat-ordered simultaneous card choices, each with **no duplicate ranks in a row**. Each row was independently checked against the original physical hand, every copy count, the required target progression, and the actual `game.play` engine.

**FOUR (rounds 1–7):**

```text
seat0 seat1 seat2 seat3     after row, next target
  1     4     7    10                2
  2     3     7    10                4
  2     4     6     8                5
  3     5     6     9                7
  1     5     7     9                8
  2     4     8     9               10
  1     5     8    10               11 (WIN)
```

Exactly one card remains unused in each long seat (seat0 and seat1); each short seat exhausts its seven cards.

**FIVE (rounds 1–6):**

```text
seat0 seat1 seat2 seat3 seat4     next target
  1     4     6     8     9             2
  2     3     5     7    10             4
  1     4     5     7    10             6
  1     3     6     7     9             8
  2     3     5     8     9            10
  2     4     6     8    10            11 (WIN)
```

**SIX (rounds 1–5):**

```text
seat0 seat1 seat2 seat3 seat4 seat5     next target
  1     2     4     6     7    10             3
  2     3     4     6     9    10             5
  1     3     5     6     8     9             7
  2     4     5     7     8     9            10
  1     3     5     7     8    10            11 (WIN)
```

The lower bounds and these exact upper-bound certificates establish all three claimed equalities.

## Reproduction and independent testing

- [Self-contained exact adversarial deals, Hall interval proof certificates and physically verified schedules](h564_sharp_horizon_witness.py). Uses only Python standard library, and invokes original `game.play` for independently rechecking full game behavior.
- [Independently implemented skeptical test](test_h564_sharp_horizon_witness.py) reconstructs the deck, identifies all owners, tests the disjoint boundary sets, checks how the ten counted-rank timestamps progress, tracks original physical card conservation and untouched FOUR leftovers, then replays the actual standard engine.
- [H564 workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h564-sharp-horizon.yml), queued at initial inspection; do not conflate code/checks with completed independent remote verification until green.

The explicit winning rows were discovered by the independently formulated [H563 integer scheduler](h563_exact_open_hands.py) and then recertified separately. The rigorous **lower bounds do not depend on trusting that solver**.

## Consequences and limits

**This settles whether the permitted number of rounds is needlessly generous in the unrestricted cheating game:** for FOUR, FIVE and SIX, **no shorter fixed universal horizon could suffice for every initial deal**. Pathological owner concentration creates exactly sharp deadline pressure.

**It does not settle whether every deal can win within the actual legal time limit.** SIX is proved universally winnable by H560. The FOUR and FIVE universal-winnability conjectures remain open. All these exact H564 winning schedules use omniscient information and are expressly forbidden as actual post-deal communication protocols in the legal game. They demonstrate a physical combinatorial fact, not any improvement to qualified decentralized private-hand champions FOUR H384/FIVE H398/SIX H196.
