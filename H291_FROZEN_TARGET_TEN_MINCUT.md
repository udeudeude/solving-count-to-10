# H291 preregistered exact target-10 cut: FOUR STANDARD

**Registered December 8, 2026, before any H291 original-game results.**

The H262 FINAL action after six public one-card rounds is a pair of
simultaneous private choices by the two long-hand seats; the two
short-hand seats each have one forced card, and the long-hand seats each
have a forced eighth-round leftover if not already won. When the public
target entering the seventh round is 10, each long hand's only relevant
binary action is whether to spend a 10 now. Conditional on both long
hands having one 10 and one non-10, the two-seat success matrix is XOR
if no short seat has a 10, and NAND if one short seat has a 10. Their
sum is anti-coordination; complement one of the long-seat decision
variables and every weighted pair contribution becomes supermodular.

**Exact theorem:** For target 10, maximizing the original-initial-deck
posterior expected whole-game victory over every private hand-type
binary decision is an s-t minimum-cut problem with nonnegative INTEGER
edge capacities and signed unary preferences. No external solver
required, no sampling/approximations. H291 uses H262's UNCHANGED first
six rounds and exact original prior, exactly reconstructs the same
hypothetical posterior worlds, and adopts the global cut plan ONLY
when it strictly beats H262's H262-plan weighted score. For other
public targets it preserves the exact H262 response table.

[Implementation](h291_graphcut_four.py),
[synthetic and physical skeptical tests](test_h291_graphcut_four.py).
Original FOUR capacities 8/8/7/7, one card per active seat,
public attributed history, no postdeal speech and no hidden opponent
hand read by the live policy.

**Frozen matched real-game evaluation:** two disjoint 600-game ORIGINAL
development blocks, starting 2034919100 and 2034929100, exact same dealt
30-card partition and policy random seed for the unchanged H262 champion
and H291 challenger. Independent physical replay, strict opening
identity, altered rank10 public-prefix count, graph-edge count, exact
posterior-score strict improvements, real rescues/regressions, exact
paired two-sided p, and early failure seeds must be archived.
Gate to untouched holdout: BOTH blocks strictly favorable AND pooled
paired p<0.01. No champion change without independently untouched
holdouts. A complete mincut proof is NOT a proof of whole-game solved
status or a measured population gain.

No THREE research. This investigates an exact global graph algorithm
rather than another local risk proxy or illegal omniscient calendar.
