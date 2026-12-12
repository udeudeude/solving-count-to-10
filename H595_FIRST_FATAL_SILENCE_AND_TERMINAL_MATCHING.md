# H595-H596: first mathematical failure, delayed public evidence, and terminal matching

December 12, 2026. Original Hunter's Count to 10 STANDARD FOUR/FIVE/SIX only.
This note builds on H593's preregistered source; it does **not** redescribe
H589's previously proved exact residual solver as a new discovery.

## Frozen champion source, now independently verified

[Four-job H593 GitHub run 49016191579](https://github.com/udeudeude/solving-count-to-10/actions/runs/49016191579)
completed **SUCCESS**. [H593's predeclared design](H593_FROZEN_FIRST_FATAL_STANDARD.md)
preceded observation of the outcomes. The exact unmodified full JSON output,
including all per-seed failures, all 120 win flags/count, oracle query counts,
and all finite single-seat intervention results, is now archived as
[H595_CAPTURED_H593_VERIFIED_SOURCE.json](H595_CAPTURED_H593_VERIFIED_SOURCE.json).
Original decks have three copies per numerical rank and are divided
8/8/7/7 (FOUR), 6/6/6/6/6 (FIVE), or 5/5/5/5/5/5 (SIX).
The physical game uses respectively seven, six and five complete rows.
No policy sees any unplayed opponent card; only retrospective mathematical
diagnostics do. Virgin championship holdouts remain untouched.

| STANDARD | Original deals | Champion victories | Defeats | First fatal row with publicly exhausted necessary rank | First fatal row with NO publicly exhausted necessary rank |
| --- | ---: | ---: | ---: | ---: | ---: |
| FOUR H384 | 120 | 88 | 32 | 23 | 9 |
| FIVE H398 | 120 | 63 | 57 | 49 | 8 |
| SIX H196 | 120 | 22 | 98 | 87 | 11 |
| TOTAL | 360 | 173 | 187 | 159 | **28** |

A **rank-silent fatal row** is a complete played row after which the
exact open-hand oracle proves no possible winning remaining schedule,
despite at least one unspent physical card of every still-needed rank.
Thus rank exhaustion, although a valid public necessary-loss warning,
is an **incomplete diagnostic** of irreversibility. These are 28 cases in a
frozen convenience cohort, not 28 additional losses beyond the 187.

First fatal round distributions:

- FOUR: round 2: 3, round 3: 6, round 4: 2, round 5: 7, round 6: 12, round 7: 2.
- FIVE: round 1: 1, round 2: 10, round 3: 11, round 4: 20, round 5: 15.
- SIX: round 1: 4, round 2: 31, round 3: 33, round 4: 30.

Among the 28 silent cases, **21** happen in the penultimate round,
leaving exactly one complete row: FOUR 8/9, FIVE 4/8, SIX 9/11.
The remainder are FOUR 1, FIVE 4, SIX 2, all with two rounds left.
The first visible rank extinction follows the silent fatal row by
one round in FOUR 4 cases, FIVE all 8, SIX all 11; by two rounds in
one FOUR case; the other four FOUR silent cases finish the seventh
round without ever publicly extinguishing a still-needed rank.

For uncertainty, the observed rank-silent share of *defeats*, not all
deals, is FOUR 9/32=28.1% (95% Wilson 15.6%-45.4%),
FIVE 8/57=14.0% (7.3%-25.3%), SIX 11/98=11.2%
(6.4%-19.0%). This is approximate seed-sampling uncertainty; no
population equivalence or causal difference between variants is claimed.

## Constructive counterintuitive FIVE result: deliberately SLOWING down rescues

H593 exhaustively considered every one-seat substitution in the first
four losing source games per count, preserving all other players'
same-row actions. On original FIVE seed **20589350003**, round five
begins at target 7, and the champion's full simultaneous row is
`(2,3,5,5,7)`, advancing to target 8 and making a complete win
impossible even with open hands. Yet seat 4 changing its legally owned
7 to a 10 gives `(2,3,5,5,10)`, **stalls the target at 7**, and the
final complete row `(9,4,10,8,7)` reaches 11.
The actual row changes by only ONE player. This is a strict, physically
verified counterexample to the hypothesis that a winning single-seat
repair must increase or preserve immediate count progress.
It is NOT a protocol a live player could select from omniscient knowledge.

The frozen convenience sample of 12 failed games audited in this way
found 10 with at least one mathematically winning one-seat row
replacement and two FIVE cases with none, but these 12 deliberately
are the *first four losses per count* and **must not** be treated as an
unbiased sample of all losses or advertised as a strategy success rate.

## H595 prospective secondary mechanism audit

[H595 source](h595_silent_capacity_atlas.py) independently replays
all 360 original champion games from the immutable H593 source record,
recomputes public rank exhaustion, then enumerates every subset of
still-needed ranks to search for a **necessary Hall capacity cut**.
For any subset S of still-needed ranks, let N(S) be the players holding
at least one remaining copy of a rank in S, and let R be the remaining
complete-round count. Every victory must reserve a distinct
player-round slot for each rank; therefore

`|S| <= R * |N(S)|`.

A violation proves impossibility without relying on H589. Passing
this necessary test is NOT sufficient for a chronological win, and
rank-silent impossibility may lack a violated capacity cut. The source
also uses [H591's independent physically exhaustive one-round action
enumerator](h591_independent_terminal_bruteforce.py) to recheck the
specific FIVE slower-rescue witness. [H595 independent GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/49022140145).
Its job has now completed **SUCCESS** with independent full physical-game replay and result capture.

## H596 terminal theorem and independent physical test

When exactly ONE complete row remains, a win is possible if and only if
the still-needed ranks `target..10` can be **injectively assigned**
to different players each holding that rank, and every unassigned
player has an *obsolete* rank below the current target to play as
a filler. Necessity: each needed rank must occur exactly once in
the final row and each player acts once; anyone not supplying a
needed rank cannot legally play another needed copy without destroying
uniqueness. Sufficiency: each assigned player plays its rank and each
other player plays an obsolete filler, giving one occurrence of every
needed rank, so the count reaches 11. This is an immediate special
case of H589's broader theorem, NOT an original claim to a new universal
existence result.

[H596 source](h596_terminal_matching_atlas.py) tests this exact
matching criterion against an independently enumerated **entire**
possible final-row action space in all 21 original rank-silent H593
penultimate failures. It distinguishes missing *rank-to-player matching*
from matching available but too few obsolete filler choices.
[H596 independent GitHub workflow](.github/workflows/h596-terminal-matching.yml).
Remote verification subsequently completed SUCCESS; see verified results below.

## Research direction and limitations

The strongest practical implication is that the team can forfeit
mathematical solvability *before* the public transcript shows rank
extinction; many observed failures become irreversible at the
penultimate row. Public-history-conditioned proactive joint timing,
not post hoc individual vetoes, is a serious experimental target.
Changing a shared public action codebook requires correctly
reconditioning any Bayesian model to the **new policy**; old H398
posterior fallbacks must not be interpreted as valid posteriors.

FOUR H384, FIVE H398 and SIX H196 remain champions. There is
no new full-game legal policy improvement or untouched holdout result.
THREE two-distinct-card mode remains secondary. The December 2-8
pilot continues to be judged exclusively from contemporaneous outcomes.


## H596 remote-verified exact result: excess LIVE cards, not missing ranks

[H596 independent GitHub run 49022269191](https://github.com/udeudeude/solving-count-to-10/actions/runs/49022269191)
finished **SUCCESS**. Its matcher independently agrees with direct
enumeration of every possible final simultaneous row in all **21**
rank-silent H593 cases with only one round remaining.

| Variant | One-round-left silent failures | No rank-to-player assignment | Rank assignment exists, but no valid obsolete fillers |
| --- | ---: | ---: | ---: |
| FOUR | 8 | 1 | 7 |
| FIVE | 4 | 0 | 4 |
| SIX | 9 | 0 | 9 |
| TOTAL | **21** | **1** | **20** |

This is a stronger concrete mechanism than merely saying the final
needed ranks were not extinct: in **20 of 21** cases one can assign
distinct holders to EVERY still-needed rank, but the mandatory
remaining players cannot all contribute harmless obsolete cards.
The decisive counterintuitive feature is an **excess of still-live
cards in compulsory player slots**, not insufficient required ranks.
FIVE and SIX have only one physical card remaining per player at this
point, so the final simultaneous row is fully forced.
FOUR's sole pure rank-assignment failure is original seed
**20589340110**, at target 7 with one round remaining; FOUR's other
seven terminal silent cases fail the filler condition.

**Originality limit:** The importance of obsolete fillers and the
live-card/obsolete-filler conservation law were established previously
in [H446](H446_PUBLIC_SURPLUS_FILLER_CONSERVATION_THEOREM.md), and
[H589](H589_EXACT_MIDGAME_ORACLE_AND_RESCUE_ATLAS.md) already proved
the more general exact feasibility criterion. H596 contributes a
new independently verified **empirical classification** of genuinely
observed champion failures, not the first proof that fillers matter.

**New falsifiable intervention hypothesis:** preserving at least one
obsolete card in a player with discretionary hand size before the
penultimate row may prevent some future forced-rank collisions.
A prospective private-hand protocol must test the full legal game on
fresh paired seeds; no retrospective hand knowledge or inferred
individual causal effect from these 21 selected losses is permitted.


## Completed H595 independent rank-holder Hall-capacity audit

[H595 independent GitHub run 49022140145](https://github.com/udeudeude/solving-count-to-10/actions/runs/49022140145)
also finished **SUCCESS**, independently replaying **all 360 original 30-card
champion games**, checking source outcome flags and public-death
timing, and exhaustively enumerating the relevant rank subsets in each
of the **28** silent first-fatal residual positions.

| Standard | Rank-silent fatal cases | Necessary rank-owner Hall capacity violation | No rank-owner Hall capacity violation |
| --- | ---: | ---: | ---: |
| FOUR | 9 | 2 | 7 |
| FIVE | 8 | 0 | 8 |
| SIX | 11 | 0 | 11 |
| **TOTAL** | **28** | **2** | **26** |

Two new exact original-physical midgame capacity certificates
are found, both FOUR. In seed **20589340080**, after round five at
target 6 with two rounds left, required ranks **6, 7, 9** are held
only by seat 1, which has just two future actions: a Hall deficit
of one. In seed **20589340110**, after round six at target 7 with one
round left, needed ranks **7, 8, 10** are collectively held only by
seats 0 and 1, which collectively have two future actions: again
a deficit of one. All original per-seed physical test results are
reproducible with the committed source.

Conversely, **26 of 28** non-extinct first-fatal losses violate
**no** simple rank-owner capacity cut, notwithstanding exact
mathematical impossibility. They arise from richer constraints:
simultaneous filler availability (20 directly identified among
the 21 final-row cases), and/or compulsory chronological rank
appointments. Thus neither public rank extinction nor the
simplest owner-Hall criterion detects most mathematically fatal
positions in this specific original champion cohort.

The FIVE slower-rescue seed **20589350003** independently passed
a *different* brute-force physical last-row enumerator:
baseline row `(2,3,5,5,7)` at target7 goes to8 and has **zero**
winning original final rows; replacing only seat4 with 10 makes row
`(2,3,5,5,10)`, target remains7, and has **exactly ONE**
winning final row, `(9,4,10,8,7)`.
This extra verification does not reuse the H589 exact oracle.

[Full immutable H595 and H596 per-seed independently captured results](H595_H596_CAPTURED_INDEPENDENT_AUDITS.json).
Both verification workflows passed on December 12, 2026. No
original FULL-hidden-hand strategy improvement, no untouched
championship holdout, and no new initially impossible deal
was claimed.
