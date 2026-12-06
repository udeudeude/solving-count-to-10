# H175 frozen multicount champion-mechanism attribution

2026-12-06. Analyze the last independently confirmed improvements in
each of the THREE prioritized one-card STANDARD player counts.

## Exact question

For FOUR H129 -> H154, FIVE H141 -> H156, and SIX H116 -> H126,
how much of an improved decentralized **actual** win rate comes from
preserving physically winnable states after the opening, rather than
converting the feasible states into actual victories?

Fix the opening to 6 rounds (FOUR), 4 rounds (FIVE), 3 rounds
(SIX), when each active player has at most two remaining physical
cards. Define for each real game:
- F = 1 iff an omniscient offline solver could finish with those true
  residual hands in the remaining two rounds.
- W = 1 iff the actual legal original-engine game wins with the
  precommitted strategy and NO access to other hands.
- U = F - W, always 0 or 1.

The identity **delta W = delta F - delta U** is algebraically exact.
The empirical deltas and their frequencies are NOT global guarantees.
SIX H116 and H126 have exactly the SAME opening, so delta F is
identically zero; the empirical H126 gain must be solely conversion.
FOUR and FIVE have differing opening strategies, requiring new matched
original physical deals to quantify the partition.

## Frozen cohorts

Two disjoint 400-deal cohorts PER player count, original shuffled
30-card deck, all three ranks repeated thrice:
- FOUR: 979400000..979400399; 980400000..980400399.
- FIVE: 979500000..979500399; 980500000..980500399.
- SIX: 979600000..979600399; 980600000..980600399.

Every challenger/control pair uses the identical physical deal,
with one card selected per active player per round, publicly
attributed simultaneous plays, no discussion or hidden-hand reveal,
FOUR unequal sizes (8,8,7,7), and no new THREE research.

For each count report actual wins, exact opening feasibility, W/F
paired rescue/regression counts and 95% approximate paired intervals,
unconverted feasible count, algebraic decomposition, exhausted public
ranks, reproducible seeds of wins and regressions. Verify independent
original-engine replay and no postcut oracle leakage.

This is a new descriptive explanatory sample of ALREADY CONFIRMED
champion comparisons, **not** a new champion-selection holdout and
not an intervention. Even if signs differ on this smaller cohort,
existing large preregistered confirmatory holdouts take precedence.

## Unorthodox hypothesis ledger

- FOUR/FIVE could show that the benefits of private duplicate reserve
  are primarily *physical preservation*, while SIX H126 gains via
  *better informational team coordination* alone.
- A counterintuitive possibility is that FOUR/FIVE promotions *reduce*
  the number of feasible-but-lost games, implying more than a reserve
  mechanism. Another is that they increase conversion failures while
  improving feasibility more; either would change research emphasis.
- Avoid interpreting differences in F-W as individual blame or proof of
  information-causal effects. The feasible set itself shifts with the
  opening; paired comparisons are descriptive.

Run:
```
python -m unittest -v test_standard_four_five_six test_h175_champion_conversion_standard
python h175_champion_conversion_standard.py 4 979400000 400
python h175_champion_conversion_standard.py 4 980400000 400
python h175_champion_conversion_standard.py 5 979500000 400
python h175_champion_conversion_standard.py 5 980500000 400
python h175_champion_conversion_standard.py 6 979600000 400
python h175_champion_conversion_standard.py 6 980600000 400
```
