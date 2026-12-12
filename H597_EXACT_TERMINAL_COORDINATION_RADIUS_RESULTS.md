# H597: exact original STANDARD terminal coordination-radius atlas

**December 12, 2026.** [Frozen protocol written before outcomes](H597_FROZEN_TERMINAL_COORDINATION_RADIUS.md) · [complete physical enumerator](h597_terminal_coordination_radius.py) · [skeptical original-game tests](test_h597_terminal_coordination_radius.py) · [complete source-value archive](H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json) · [four-job GitHub verification, all PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/49027772439).

## Result: coalition thresholds differ by STANDARD player count

On the **previously frozen** 120 original-deal champion games per variant from H593, there are exactly 57 defeats whose first open-hand mathematically fatal complete row is the **penultimate row**, despite an open-hand victory remaining feasible immediately BEFORE that row. Keep the earlier physical prefix unchanged, and exhaustively enumerate every actual possible penultimate joint row and every subsequent physical final row. Define the coordination radius as the MINIMUM number of actors whose penultimate action must change simultaneously to recover an original-deck victory, with arbitrary legal last-round choices allowed afterward.

| Variant, qualified champion | Eligible first-fatal penultimate losses | Distance 1 | Distance 2 | Distance 3 |
|---|---:|---:|---:|---:|
| FOUR H384, 7 complete rows | 12 | **12** | 0 | 0 |
| FIVE H398, 6 complete rows | 15 | **13** | **2** | 0 |
| SIX H196, 5 complete rows | 30 | **24** | **5** | **1** |
| **TOTAL** | **57** | **49** | **7** | **1** |

Thus **eight of 57** real champion penultimate first-fatal cases provably cannot be repaired by ANY one player's independent substitution with the other players' same-round moves held fixed. SIX has an exact three-actor barrier. These are *fixed public-prefix, actual-physical-hand* results, not evidence that an independently designed full-game codebook cannot prevent the situation earlier.

Out of **1,840** distinct physically legal penultimate joint rows exhaustively checked, precisely **346** permit some full physical victory, but most lie outside distance one from the existing champion choice. Denominators by variant: FOUR 296 examined / 93 winning, FIVE 400 / 67, SIX 1,144 / 186. The candidate joint rows need not be equiprobable under any hidden-hand policy.

## Strongest finding: a THREE-player correction is necessary and sufficient

Original SIX seed **20589360029**, pre-fatal target **6** with two complete rounds remaining. The actual H196 penultimate row:

`(10, 10, 8, 7, 9, 8)` leaves target at **6** and makes a win impossible, although **NO still-needed rank has become publicly extinct**. Every zero-, one-, or two-player change fails even with the best possible physical final row.

Exactly **one of 16** legal joint penultimate rows can still win:

- **Corrected penultimate:** `(10, 10, 8, 6, 7, 9)` (seats 3, 4 and 5 all change), counting uniquely through 6,7,8,9 and reaching target 10.
- **Forced winning final:** `(10, 6, 8, 7, 9, 8)`, uniquely counting 10 and finishing the fifth full round.

The new construction explicitly preserves actual original ownership; it neither fabricates cards nor uses a sixth round. The triple-barrier is a precise local mathematical statement. A legal private-hand team cannot read this omniscient winning row after dealing.

## FIVE offers two additional strict two-actor obstructions

- Original seed **20589350000**: actual penultimate `(7,7,9,7,3)`, at target7, becomes unsalvageable; simultaneous two-seat correction to `(7,9,6,7,3)` preserves a possible final `(8,7,9,10,4)`. The five-seat terminal row counts the complete target sequence to11.
- Original seed **20589350008**: actual penultimate `(6,6,5,10,3)`; exactly **one of 32** available joint replacements preserves any win, namely `(6,8,5,10,7)`, followed by `(10,6,9,5,3)`. Changing only seat1 or only seat4 is provably inadequate. The evidence is exact exhaustive enumeration, not the estimated chance that a decentralized legal policy would choose correctly.

These provide independent original-deal examples beyond the earlier H590 fixed-prefix two-actor witness.

## Deliberate deceleration and invisible coordination

Of 21 **rank-silent** first-fatal penultimate cases, **three** require at least two simultaneous corrections (all SIX, including the triple case); of 36 rank-visible penultimate cases, **five** do. Among the 57 cases, **ten** permit a minimum-radius winning correction that initially advances the count *less* than the original doomed row: FOUR four, FIVE two, SIX four. This replicates the H593/H594 tempo paradox on more original frozen champion histories. Slower progress is not categorically superior, only occasionally necessary or viable.

## Exactness, skepticism, scientific scope

Every source case is reconstructed from the original 30-card `game.deal`, with the actual H384/H398/H196 private/public-only champion. Original reference flags, fatal row, target, and publicly extinct ranks are checked against the immutable H593 archive. The brute enumerator does **not** import H589's general oracle or H593/H595/H596 mathematical implementations, and it independently replays its winning replacements as real physical games. For FOUR, both seven complete rounds and the two intentionally unplayed original long-hand cards are respected. The five focused skeptical tests all passed in the same four-job GitHub workflow.

All 57 original seed-level records, minimum-distance winning witnesses, exact joint-row counts, and tempo categories are in [the reproducible source archive](H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json). A **separate second implementation** [H598](h598_independent_terminal_radius_audit.py) re-enumerates every case without importing H597, with [dedicated workflow](.github/workflows/h598-independent-radius.yml). All three independent source jobs PASSED; the full 57-case per-seed mirror results and source job identifiers are archived in [H598_VERIFIED_ORIGINAL_TERMINAL_RADIUS.json](H598_VERIFIED_ORIGINAL_TERMINAL_RADIUS.json).

**Limitations:** This is a purposively selected retrospective subset of defeats, not an independently sampled success probability, a playable strategy, a new general existence theorem, or a universal lower bound on decentralized protocols. Previous H590, H594 and H596 established local multiactor obstructions and the filler mechanism. H597's actual contribution is the exhaustive **57-case distribution and three-seat original-champion barrier**, plus an independently archiveable collection of strictly physical winners. No untouched championship holdouts or three-player optimization. Seven-day December 2–8 pilot not rescored.

**Next evidence-driven experiment:** An *early* legal public-attribution-conditioned joint codebook must coordinate at least three participants in some SIX histories; one-person endgame veto cannot address every failure. Prospectively test complete games on paired independent FOUR/FIVE/SIX development seeds and explicitly recalibrate any policy-conditioned Bayesian inference. Emphasize preserving final obsolete filler slots, but contrast tempo acceleration versus stalling without hindsight. Promotion only after independent confirmation, not from these omniscient constructions.


## H598 full independent second-source closeout

**All three [GitHub jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/49028011968)**. [H598 separate program](h598_independent_terminal_radius_audit.py) imports neither H597's enumerator nor its count step, stock reconstruction, or replay functions. It independently reconstructs ALL 57 original H384/H398/H196 doomed champion histories and enumerates all physical penultimate actions and final rows, checking each individual source winning sequence, minimum Hamming radius, witness, direction of progress, winning-row count, no needed-rank-extinction classification, and FOUR's seven-round original-deal limit.

FOUR: independently verified 12×radius1. FIVE: 13×radius1, 2×radius2. SIX: 24×radius1, 5×radius2, 1×radius3. The SINGLE SIX three-seat needle seed20589360029 is confirmed by this genuinely separate source implementation. [Verbatim independently captured summaries and original job identifiers](H598_VERIFIED_ORIGINAL_TERMINAL_RADIUS.json). This validates the original fixed-prefix complete-information mathematical facts, not any newly playable policy or future strategy improvement.
