# H475 exact terminal-response hypercube theorem (ORIGINAL STANDARD 4/5/6)

**Scope:** This theorem conditions on an already-realized, publicly attributable champion prefix; hidden residual hands are used only by the *after-game analyst*, never by any player. It concerns the actual three-copies-each 30-card deck, one simultaneous attributed card per active seat, no discussion after the deal, and exactly seven / six / five complete rows for FOUR / FIVE / SIX. FOUR leaves two long-hand cards unplayed.

## Theorem

Fix a legal prefix ending just before FOUR's seventh row, FIVE's fifth row, or SIX's fourth row. If the game is already won, no response is required. Otherwise the physical residual hand sizes are respectively `(2,2,1,1)`, `(2,2,2,2,2)`, and `(2,2,2,2,2,2)`. For each seat with exactly two **distinct** physical ranks, let a binary choice mean playing the lower or higher rank in the next simultaneous row. Every duplicate-only two-card hand and every one-card hand is forced. There are exactly `2**d` distinct numerical joint response profiles, where `d` is the number of seats with a genuine choice, bounded by 2, 5, and 6 respectively.

Let `f(b)` be the exact result of playing response profile `b`: apply the singleton counting rule to that simultaneous row, and, if FIVE/SIX have not yet won, play the one remaining card from every seat simultaneously in the compulsory final row. For FOUR, stop after its seventh row, irrespective of two leftover cards. The winning set `W = {b: f(b)=1}` is therefore **exhaustively computable** (at most 4/32/64 candidate profiles, respectively) given the fixed prefix and complete *after-game* residual hands. Its complement contains every losing permissible continuation from that same prefix.

Given the champion's actual joint numerical response `b0`, define `D = min_{b in W} Hamming(b,b0)`, with `D=infinity` if W is empty. Then:

1. If the champion wins, `D=0`. The full-information oracle cannot lose an original champion win.
2. If the champion loses and `D=1`, exactly one seat's response rank can be changed to rescue this fixed-prefix game, while other seats' response ranks remain unchanged; any final FIVE/SIX row is then forced.
3. If the champion loses and `D>=2`, **no unilateral response substitution** can win with other seats' responses fixed. At least `D` numerical response choices must differ from the actual champion row, under this fixed-prefix model.
4. If `W` is empty, **not even a perfect-information central coordinator** can rescue the game without changing an earlier row. Receiving arbitrary hidden-hand information *after* the fixed prefix cannot help.

**Proof:** There is exactly one card choice at each short or duplicate-only hand, and two ranked alternatives at each distinct two-card hand, so the Cartesian product enumerates all legal joint responses without duplication. The simultaneous singleton count update is deterministic; for FIVE/SIX all players have exactly one remaining card after that row, so the last row is forced. For FOUR no row follows the seventh. Exhaustive evaluation of every profile is therefore necessary and sufficient for existence of a winning fixed-prefix continuation. Inclusion of the actual champion's profile and the definition of Hamming distance prove statements 1–4. QED.

## Explicit skeptical FOUR witnesses

With target eight and residual hands `(2,8), (2,8), (9), (10)`, actual joint response `(8,8,9,10)` loses because the two eights collide. Changing *either one* long seat to play two instead yields a unique eight, then nine, then ten. Distance one, two distinct winning profiles.

With target eight and residual hands `(2,8), (3,9), (7), (10)`, actual joint response `(2,3,7,10)` loses, and the sole winning response is `(8,9,7,10)`. Distance two, not one. Replacing the short seat's ten with seven makes eight-to-ten advancement impossible, so the winning set is empty.

These small residual configurations witness the logic of the terminal scorer; they are not asserted to be complete reachable actual-deal champion prefixes. The experimental H475 script uses actual fully replayed original-deck histories instead.

## Information theory and interpretive limits

Hamming distance is a count of **players needing different simultaneous decisions**, NOT the number of communication bits necessary to coordinate them. A single public bit generally cannot identify an arbitrary recipient among five or six seats without an existing codebook, and a player may act on a message only if it arrives before the relevant row. Nor does `W` supply a game-wide upper bound: deliberately changing earlier signaling cards changes the prefix and thus the feasible set. An oracle using secret cards is an **unplayable benchmark**, not a viable rule-consistent champion.

The useful research question is whether the privately and publicly available information and a preagreed (possibly bit-coded) communication protocol can close any of the observed oracle-versus-champion gaps. H475 prospectively measures that gap on fresh 2×300 original development seeds per player count, independently replays all actual moves, and never consumes a championship holdout.
