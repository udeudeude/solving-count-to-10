# H376 FROZEN BEFORE RESULTS: does public attribution predict remaining private ranks?

**Prospective experiment, December 10, 2026.** This is new independent development on FOUR/FIVE/SIX STANDARD only, no THREE optimization or untouched champion holdouts.

## Mathematical prior and wild contradictory hypotheses

Consider only the original uniformly shuffled physical deck, BEFORE observing a policy-mediated decision. Conditional on a particular one of a rank's three physical cards occupying one of a seat's original slots, the remaining two copies are sampled uniformly from 29 slots. Thus the seen seat's expected additional copies are exactly `2(h_i-1)/29`; an unseen different seat's expectation is `2h_j/29`. Since the original hands are 8/8/7/7, 6x5, or 5x6, `h_i-1 <= h_j` for any two distinct seats. So, in this *unconditioned allocation experiment*, a seat known to have one copy has no greater expected additional copies than any particular other seat.

**Crucial distinction:** an observed *choice to play that rank* is not a random identified card; existing policies choose selectively. Behavioral conditioning can reverse the naive prediction. H376 prospectively tests two contradictory, genuinely decentralized heuristics: nominate a seat that has NOT publicly played that rank (`avoid_seen`) versus nominate the MOST RECENT public contributor to that rank (`favor_seen`). A positive result is empirical, not proof of Bayesian optimality.

## Controlled experiment

Hold exactly H375's unmodified `reference` opening for FOUR's first six rounds, FIVE's first four and SIX's first three. Freeze H375's terminal rule including its private two-copy target monopoly certificate, public last-copy override, obsolete filler, and public fallback. Change **ONLY** which seat nominally owns each rank:

1. `cyclic`: unchanged H375, owner = (rank-1+round) mod players, pointwise control.
2. `static`: owner = rank-1 mod players.
3. `inverse`: owner = rank-1-round mod players.
4. `stalled`: owner rotates only with consecutive current-target stalls.
5. `cover`: owner = rank-current_target+round mod players, consecutively covering needed ranks.
6. `avoid_seen`: cyclic owner moved to nearest seat not previously publicly seen playing that rank.
7. `favor_seen`: assign last publicly observed player of that rank; otherwise cyclic owner.

All decisions are solely own cards, seat, current target, and publicly attributed prior simultaneous plays. No discussion/reveals or omniscient live actions. 30 original physical cards with exactly three copies each; FOUR 7 full rounds leaving two cards unused, FIVE 6, SIX 5. Exact omniscient post-opening possibility is evaluated **only offline** as a ceiling. Every full game physically independently replayed and compared to existing qualified H262/H216/H196.

**Frozen fresh development:** two disjoint 300-original-deal blocks each: FOUR 20375600000 and +10000; FIVE 20375620000 and +10000; SIX 20375640000 and +10000. Distinct from earlier H375/H373/H366 and untouched holdouts. All seven protocols on exactly matched physical seeds. Source records all per-deal win flags, exact discordant-pair tests, trace divergences and first failure examples. Strict promotion gate: outperform qualified champion on BOTH disjoint blocks and pooled exact paired p < .0025, then separately preregister untouched validation before qualifying. Within-family exploratory selection requires correction for multiple comparisons.

**Predictions recorded before outcomes:** avoid_seen should help over favor_seen if the static-deck negative-evidence effect survives policy selection, particularly SIX; favor_seen may instead win if selective playing indicates private rank concentration. Both can lose against cyclic because a nominal owner lacking that rank delays indispensable counting. `cover` may improve complementary seat/rank coverage or destroy effective learned cyclic timing. No direction is asserted as verified.

[Implementation](h376_public_attribution_terminal.py) · [skeptical tests](test_h376_public_attribution_terminal.py) · [source workflow](.github/workflows/h376-public-attribution-terminal.yml).
