# H488 completed original 4/5/6 terminal-ten opportunity ceiling

December 11, 2026. This is a COMPLETED 1,800-game original physical-development experiment, frozen before outcomes in [H488 charter](H488_FROZEN_TERMINAL_TEN_CEILING.md). [All seven original source and skeptical jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48763292159). All six literal 300-deal arms, event flags, and AFTERGAME oracle flags are preserved in [H489 source capture](H489_CAPTURED_H488_ORIGINAL_RECORDS.json). [All seven H489 independently implemented original physical, archived outcome and deliberate-tamper jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48764019202). H489 imports neither the original game engine nor H488 nor previous physical replay code, and recomputes each of the 1,800 original champion/challenger games, exact aftergame oracle flags, and public-only proxy coalitions from scratch.

## Decisive result: the terminal-ten subproblem is nearly exhausted

Every ORIGINAL game has the standard shuffled 30-card deck (three each of 1..10), publicly attributable simultaneous one-card decisions, no discussion after dealing, correct unequal FOUR 8/8/7/7 with exactly seven full rounds and two unused cards, FIVE six rows, and SIX five rows. Qualified champions FOUR H384, FIVE H398 and SIX H196 were unchanged throughout the comparison.

There were **two fully distinct blocks of 300 physical original deals per player count**.

| Standard players | Qualified champion wins / 600 | Games reaching public target 10 at final selectable stage | Champion wins in those situations | Aftergame all-seat choice oracle wins in those situations | Maximum extra wins in those 600 deals |
|---|---:|---:|---:|---:|---:|
| FOUR | **482** | 98 | 89 | 89 | **0** |
| FIVE | **301** | 29 | 28 | 29 | **1** |
| SIX | **140** | 11 | 9 | 11 | **2** |

The oracle acts only at the unchanged champion prefix's final selectable stage **when target is already 10**. It enumerates EVERY remaining legal joint card selection while seeing all remaining hands **only after the original game**. FOUR receives one final simultaneous row; FIVE/SIX receive the penultimate two-card row and the compulsory last row. No playable agent has this secret information, and the oracle is not a full-game or all-target ceiling.

**These results establish, for these specific 1,800 development deals, an empirical maximum possible benefit from perfect inference and perfect coordination limited to this target-ten intervention: 0 / 1 / 2 extra wins out of 600.** As exploratory exact binomial uncertainty intervals (95%, assuming independent shuffled deals), the underlying per-game restricted oracle-rescue frequencies are FOUR 0/600 [0,0.61%], FIVE 1/600 [0.004%,0.93%], SIX 2/600 [0.040%,1.20%]; the fixed sample-specific attainable ceilings in the table above remain exact. No better public Bayesian model can exceed that *fixed-prefix restricted* upper bound on those deals. The much larger H475 aftergame headroom at earlier targets cannot be dismissed or combined as if all intervention stages were identical.

Block detail: FOUR source 20408940000 234 champion/234 oracle, source20408941000 248/248. FIVE 20408950000 155/155; 20408951000 146/147. SIX 20408960000 70/71; 20408961000 70/71. Concrete exact-oracle-only rescue witnesses: FIVE seed **20408951078**, SIX **20408960173** and **20408961011**. These are aftergame opportunities, **not achieved champion-beating plays**.

## Playable public-only heuristic test, FIVE/SIX only

H487 correctly reduced an equal-two-card penultimate target10 coalition to a tiny weighted graph/triple-hypergraph cut, but its weights require the *real* common public-history posterior under the actual champion opening. To probe a counterintuitive shortcut, H488 prespecified an **uncalibrated proxy** that gives seat i weight 1/(1+2k), where k is the number of publicly attributable tens that seat previously played. Pair and triple proxy weights are products. Exactly H487's public finite exhaustive optimizer then chooses an eager group; those seats play their own ten if held, all others their own minimum. Earlier rounds remain identical to the champion, and final forced cards are played physically. No teammate's hidden cards or post-deal communication enter the coalition selector.

| FIVE/SIX 600 original games | Champion | H484 fixed balanced coalition | New H488 public proxy |
|---|---:|---:|---:|
| FIVE | **301** | 298 | 297 |
| SIX | **140** | 138 | 138 |

FIVE proxy: **1 rescue, 5 regressions**, paired exact two-sided probability 0.21875. SIX proxy: **0 rescues, 2 regressions**, probability 0.5. The fixed balanced comparison is FIVE 1 rescue/4 regressions (p=.375), SIX 0/2 (p=.5). Each proxy fails the frozen both-block-positive AND pooled p<.0025 advancement gate; in fact FIVE proxy loses both blocks (154 vs155, 143 vs146), SIX ties its first and loses the second (70 vs70, 68 vs70).

Crucially, the proxy **really did change its choice of public coalition** on 22 of FIVE's 29 target10 opportunities, and on 5 of SIX's 11. The null is not simply because the candidate never differed. **Across all 40 FIVE/SIX target-ten events, 27 changed the public cut yet only ONE changed the fixed-balanced policy's actual winner byte, a FIVE regression at seed 20408950193; no SIX winner changed.** Reproducible genuine FIVE proxy regression seed **20408950193**, second-block regression **20408951058**, and SIX regression **20408961034**. The earlier public-ten counts influence H488's surrogate but do NOT constitute a correct posterior: under a random position-discard null, remaining two-card seats would be exchangeable after conditioning on the public cards, whereas champion's actual rank-dependent action selection must be modeled to justify an asymmetric posterior.

All 98 FOUR target-ten opportunities retained at least one ten, but 9 were completely impossible even with full information because the short-hand collision geometry constrained the final seventh row; the champion had zero missed winning responses in those 98 cases. All 29 FIVE and all 11 SIX target-ten opportunities retained at least one ten and were theoretically solvable; the champion missed only 1 and 2 of them respectively.\n\n## New FOUR exact theorem

Independently of these source games, H489 proved and checked the 2/2/1/1 one-final-row rank-ten criterion. An omniscient FOUR team fails if no ten remains, if both short seats are forced to play ten, or if exactly one short seat must play ten and a long seat has double ten. Otherwise there exists a unique-ten seventh-row play.

On an **unweighted labeled six-slot physical allocation** with m remaining tens, the numbers of feasible states are m=0 **0/1**, m=1 **6/6**, m=2 **14/15**, m=3 **12/20**. More remaining tens can make terminal victory less feasible because collisions become compulsory. These are conditional slot allocations, not original-game winning rates. [Proof](H489_EXACT_FOUR_TERMINAL_TEN_GEOMETRY.md) and [independent exhaustive test](test_h489_independent_terminal_ceiling_audit.py).

## Interpretation and next step

The experiment is NOT evidence that H487's exact cut theorem is false. It shows that at the measured target-ten boundary, its strategic relevance is tiny even for an unrealistically omniscient chooser. The legitimate posterior is still unsolved, but constructing it solely for that stage is now a lower priority than testing earlier FIVE/SIX rank bottlenecks and pretarget decisions. Prior H475 complete terminal choice oracle was often able to rescue losses at *other* public targets, and those windows now deserve a genuinely target-stratified, public-only information assessment.

No qualified champion changed. No championship holdout was consumed. THREE two-distinct-card mode was not optimized. The December 2–8 pilot is evaluated on actual validated wins rather than number of experiments or mathematical discoveries.

[Executable primary original game](h488_terminal_ten_ceiling.py) · [skeptical source tests](test_h488_terminal_ten_ceiling.py) · [seven source jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/48763292159) · [independent H489 audit source](h489_independent_terminal_ceiling_audit.py) · [all seven independent jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/48764019202).
