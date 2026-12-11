# H489 exact FOUR terminal-ten forced-collision theorem

December 11, 2026. Independently derived 4-player STANDARD terminal geometry, distinct from FIVE/SIX's H487 two-round hypergraph cut. Verified by a separate finite 6-slot mathematical enumeration and implemented in independent H489 physical audit tests. This is a **conditional mathematical theorem**, not a new legal victory policy or original-game win rate.

At the start of legal FOUR's seventh and FINAL simultaneous row, its undealt-to-row geometry is (2,2,1,1): seats 0/1 each choose one of two remaining cards; seats 2/3 must play their only card. There is **no eighth round**. Suppose the public target is exactly 10 and let c_i be the number of tens in each seat's remaining cards. Original deck conservation requires sum(c_i) <= 3.

**Exact omniscient feasibility criterion:**

- If no ten remains, victory is impossible.
- If both short-handed seats 2 and 3 must play ten, victory is impossible: two copies always collide.
- If exactly one short-handed seat must play ten AND a long-handed seat has two tens, victory is impossible: that seat must also play ten, causing a collision.
- In every other state containing at least one remaining ten, an omniscient seventh-row selection can arrange **exactly one ten** and win.

Proof: The first three bullet cases prevent a unique ten regardless of the selectable long cards. Otherwise, if a short seat is forced to play ten, choose non-tens from both long seats; these exist because neither can have two tens. If neither short seat is forced to play ten, select one long seat with a ten to play it and the other to avoid ten; at most three tens exist, so a pair of double-ten long seats cannot coexist. This constructs a unique ten and proves sufficiency.

Independent combinatorial cross-check: treat the six remaining labeled card slots as exchangeable, of occupancies (2,2,1,1), and select m slots for tens, m in {0,1,2,3}. Exact number of slot placements permitting a winning seventh row:

| Remaining tens | Winning slot placements | All slot placements |
|---|---:|---:|
| 0 | 0 | 1 |
| 1 | 6 | 6 |
| 2 | 14 | 15 |
| 3 | 12 | 20 |

**Counterintuitive conclusion:** Adding a third ten can LOWER the chance that even an omniscient team can finish on that one row, from 14/15 to 12/20 under an exchangeable final-six-slot toy allocation. The extra ten can create an unavoidable forced collision. These exact fractions are NOT the actual champion-conditioned original shuffled-game success rates.

FIVE/SIX differ sharply. Their penultimate target-ten response has exactly two cards PER player and another compulsory row. H487 establishes that every allocation with one to three remaining tens admits some joint two-row action that wins. That information is unavailable to the players, but the after-game oracle ceiling is always one whenever any ten survives.

[H488 frozen original experiment](H488_FROZEN_TERMINAL_TEN_CEILING.md) | [H489 independently formulated physical checker](h489_independent_terminal_ceiling_audit.py) | [independent finite tests](test_h489_independent_terminal_ceiling_audit.py).
