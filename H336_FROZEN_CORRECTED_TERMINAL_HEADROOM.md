# H336: exact remaining-round feasibility after true 4/5/6 champion prefixes

**Prospective research registered 9 December 2026, before outcomes.** [Code](h336_independent_terminal_feasibility.py) and [skeptical tests](test_h336_independent_terminal_feasibility.py).

## Structural theorem: FOUR has exactly ONE final simultaneous round

The real FOUR 30-card deal leaves capacities (8,8,7,7). After six complete rounds the players have (2,2,1,1) cards. Exactly **one** more simultaneous **four-seat** round is legal. Seats 0 and 1 each have two feasible actions, seats 2 and 3 forced. Thus a centrally omniscient offline selector has at most 2×2=4 possible final action combinations (fewer if duplicates). The original H134 old FOUR oracle incorrectly granted an additional two-seat round. Even an omniscient controller may lose if none of the four legal combinations can count through 10. This is a **proof** about final physical feasibility, not a legal live-information strategy.

FIVE has (6,6,6,6,6), cut after round four, 2 cards each and two full rounds remaining. SIX has six 5-card hands, cut after round three, two each and two full rounds remaining. For these counts the offline perfect coordinator enumerates at most 2^5=32 and 2^6=64 first-round allocations, with a forced last round. In every count, the oracle is an **unplayable diagnostic** because its offline controller sees the other real hidden hands. Strategies themselves never do.

## Frozen experiment

Two disjoint original 30-card blocks of **600 deals each** per player count, with independently physically replayed *complete games* using the current recommended original-deck terminal policies: FOUR provisional H262 under the corrected legal horizon, FIVE confirmed H216, SIX confirmed H196. Starts: FOUR 6334000000 and 6334100000; FIVE 6335000000 and 6335100000; SIX 6336000000 and 6336100000. Source original-deal seeds and rule checks fixed; no virgin championship holdouts. At each cut, reconstruct actual residual hands **after live game** and evaluate separately coded exact finite-state oracle, checking every result against corrected `h134_prefix_ceiling_standard.omniscient_two_rounds`.

Report separately each count: real completed-game wins; wins already achieved before cutoff; physically impossible after opening; salvageable losses attributable to imperfect final coordination; immediately destroyed necessary rank certificates; and FOUR phantom eight-round win witnesses. A physically feasible-but-lost game documents a gap in later *distributed decisionmaking*, not an improvement achievable by revealing hidden hands. Compare proportions within count; do not compare their win probabilities as if all variants had equal coordination geometry. FIRST four-player result has an independent counterexample in [H334](H334_SEVEN_ROUND_CORRECTION.md).

## Wild hypothesis

**FOUR might be harder for reasons *earlier* than endgame:** removing the invalid eighth round decreases resource slack so much that nearly all corrected legal losses may be physically impossible already after six rounds. This is plausible, but not guaranteed. A large count of offline-feasible legal failures falsifies the conjecture and points to further private terminal codebook optimization; near-zero feasible losses would shift research toward early rank conservation and nominee coordination. No verdict is asserted until independent jobs complete.
