# H303 completed: retrospective final-two-round physical feasibility, original STANDARD

**Completed 2026-12-08 (New York evening), all SEVEN original GitHub Actions jobs passed.**
[Frozen protocol](H303_FROZEN_ORACLE_GAP_PROTOCOL.md) ·
[Source](h303_terminal_oracle_gap.py) ·
[Independent skeptic](test_h303_terminal_oracle_gap.py) ·
[Completed original run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562).

All counts below come from literal `H303_COMPLETE` outputs of the six passed original-engine 300-game jobs on the exact preregistered starts:
FOUR 2304300400, 2305300400; FIVE 2304300500, 2305300500;
SIX 2304300600, 2305300600. Original thirty physical cards, three copies of ranks 1..10, exactly one card per active player per round; FOUR 8/8/7/7, FIVE 6/6/6/6/6, SIX 5/5/5/5/5/5. Each game's actual trace independently physically replayed. True residual opponent hands were read **only by the retrospective forbidden oracle**, never by a policy.

| Players, live policy | Genuine wins /600 | Hindsight physical achievable after prefix /600 | Live losses still salvageable at suffix /600 | Irreversible after prefix /600 | Already missing at least one required rank /600 | Impossible despite no missing rank /600 |
|---|---:|---:|---:|---:|---:|---:|
| FOUR H262 | 498 | 500 | 2 | 100 | 77 | 23 |
| FIVE H216 | 309 | 391 | 82 | 209 | 178 | 31 |
| FIVE H295 weak tail | 130 | 404 | 274 | 196 | 158 | 38 |
| FIVE H302 coherent tail | 326 | 404 | 78 | 196 | 158 | 38 |
| SIX H196 | 156 | 245 | 89 | 355 | 354 | **1** |

The frozen suffix cutoff is after FOUR 6, FIVE 4, SIX 3 complete public rounds; each remaining active hand has at most two cards. Every possible penultimate joint-play vector is evaluated (at most FOUR 4, FIVE 32, SIX 64 vectors; FOUR short seats are inactive in the final round). The last round is then fully forced, and a witness must replay successfully through the independent original game evaluator. This is an exact **conditional physical upper bound**, not an executable strategy or a theorem of universal deal feasibility.

Source-job validation: original action run [48195608562](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562) SUCCESS, 7/7:
FOUR [job 147934468465](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562/job/147934468465) and [147934468587](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562/job/147934468587);
FIVE [147934468120](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562/job/147934468120) and [147934468625](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562/job/147934468625);
SIX [147934468605](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562/job/147934468605) and [147934468443](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562/job/147934468443);
skeptic [147934468609](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562/job/147934468609).

### Mechanistic findings, not strategy promotions

1. **FOUR:** Just 2 of H262's 102 losses could be repaired by even omniscient choices in the last two rounds. Late optimization beyond H262 has a near-zero physical opportunity on these deals. The 100 irreversible losses include 77 missing-rank obstructions and 23 more subtle scheduling obstructions.
2. **FIVE:** H302 retained a 78-game retrospective terminal correction gap. It also has 196 games already physically impossible at the cutoff, including 38 without missing ranks. H295 and H302 share the **same first four source rounds**, so their common oracle bound 404 contrasts with genuine wins 130 versus 326 and isolates the power of legal public-history-informed terminal decisions.
3. **SIX:** 354 of 355 physically irreversible losses were caused by **at least one still-needed rank having no unplayed copy** before the final two rounds. This overwhelmingly points toward earlier target-rank resource conservation, not merely a more clever final choice. Still, 89/600 losses had a physically feasible final suffix that a perfect hindsight coordinator could find, so late information remains a secondary opportunity.
4. **Exploratory FIVE comparison:** H302 scored 326 versus H216's 309 on this diagnosis cohort, +17/600, but the H303 protocol was not registered as a champion confirmation and logged no paired discordant counts. This must NOT be advertised as a promotion, significance test, or untouched holdout.

### Concrete source failure witnesses

* FOUR H262: terminal-feasible but lost **2304300450**, physically impossible **2304300410**.
* FIVE H302: terminal-feasible but lost **2304300501**, physically impossible **2304300505**; FIVE H216 terminal-feasible but lost **2304300514**.
* SIX H196: terminal-feasible but lost **2304300603**, physically impossible **2304300600**.
* The first two-block checks additionally found FOUR missed feasible 2305300427, FIVE H302 missed feasible 2305300500, and SIX missed feasible 2305300608.

The H303 skeptic had one initial test-only error concerning a game already complete before the suffix cutoff, corrected **without altering the oracle or any original frozen deals**; the new source-pinned run passed all seven jobs.

### H304 handoff: test the specific earliest resource-death mechanism

Merely knowing that SIX has missing ranks at the cutoff does not tell whether the first impossible loss was due to a publicly known last card prematurely sacrificed, simultaneous two-copy destruction, or unavoidable forced play. H304 examines the **first irreversible extinction round**, public rank-copy count before it, whether the last play was public-certifiably unique, whether that player had another card, and whether the catastrophe happened before the H303 cutoff. All diagnosis uses already completed original deals, not untouched holdout evidence. See [H304 source](h304_extinction_clock.py) and [frozen diagnostic protocol](H304_FROZEN_EXTINCTION_CLOCK_PROTOCOL.md).

**Champions unchanged:** FOUR H262, FIVE H216, SIX H196. No THREE work. Prioritize FOUR early prefix decisions, FIVE public terminal coordination, and SIX early future-rank conservation. Judge seven-day pilot by meaningful understanding and genuine independent new champion victories, not output counts.
