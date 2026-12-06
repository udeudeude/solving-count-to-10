# H134: How much of the STANDARD game is lost before the last two rounds?

## Frozen research design, 2026-12-05

For FOUR after 6 simultaneous opening rounds, FIVE after 4 and SIX
after 3, each active seat has at most two cards. The official H129/H127/H126
champions use the frozen H110/H75/H116 openings respectively.

A last-two-round *omniscient* selector is given the physical remaining
cards of every player and exhaustively enumerates all legal simultaneous
one-card choices followed by all forced final cards. This is an
**offline diagnostic upper bound**, emphatically NOT a playable strategy
and never permitted to influence a real player's move.

For each count, two independently seeded 4,000-deal original-shuffle
cohorts, 8,000 per count (24,000 physical deals in all), identify:

- Already victorious at the cutoff.
- Unable to win even with full future-hand omniscience.
- Able to win with full-hand future coordination (but not necessarily
  under decentralized private-hand policies).
- Among impossible states, exhausted unattained rank as a simple
  public impossibility certificate, versus subtler resource conflicts.

The oracle is exact because there are at most two remaining rounds.
Each seat has at most two choices in the first of these; the second is
forced, giving at most 64 joint first-round combinations in SIX.
This is a **mathematical possibility test**, not an estimate of how
likely any strategy is to coordinate those choices. If a rank at or
above the current target has exhausted all three physical copies,
winning is impossible, because advancement to 11 must eventually
pass through it as a unique rank in a subsequent round.

The study asks whether scarce SIX victories chiefly reflect already
unrecoverable three-round openings or poor late coordination. Its answer
influences whether to prioritize early public-protocol search, or
further exact endgame optimization.

[Source](h134_prefix_ceiling_standard.py) ·
[Independent original-game skeptical tests](test_h134_prefix_ceiling_standard.py) ·
[Preregistered cohorts](.github/workflows/h134-prefix-ceiling-standard.yml).

These physical cohorts do not select a strategy and are not new
independent strategy holdouts. A high omniscient upper bound is no proof
of a realizable private-hand team protocol. A low bound is decisive
evidence that terminal optimization alone cannot solve the game.
