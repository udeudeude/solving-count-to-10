# H465 completed original H461: bidirectional target mutex across FOUR/FIVE/SIX

**Original source complete as of 2026-12-10 Eastern / 2026-12-11 UTC.** [H461 source workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48697645642) completed **SUCCESS: all seven jobs**, comprising source skeptical verification plus six separately matched original-deck 300-game trials. Each generated original physical deal and independently replayed *every one of its five full-game arms*, preserving seven complete FOUR rounds and two unused cards. [Frozen pre-outcome H461 specification](H461_FROZEN_BIDIRECTIONAL_MUTEX.md), [implementation](h461_bidirectional_mutex_standard.py), and [six literal original 300-game source records](H463_CAPTURED_H461_ORIGINAL_RECORDS.json) permit per-seed independent checking; no source was silently revised after outcomes. A second separately coded H463 archival, physical and tamper audit is submitted at [workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48698450733). Its result is **not assumed successful until verified**.

## Qualified champion versus four new legal no-talk challenger arms

All entries are **actual victories out of 600 new, paired, physically dealt ORIGINAL games per count**, not hidden-hand oracles. The four interventions are *only* at FOUR seventh round, FIVE fifth round, SIX fourth round, preserving the qualified champion's earlier opening, so final FIVE/SIX decisions are then compulsory. "Certified add" means public+private accounting proves zero other physical copies of the current target; this is a severe safety/low-intervention control.

| Original variant | Qualified champion | ADD target | YIELD target | BOTH actions | CERTIFIED ADD |
|---|---:|---:|---:|---:|---:|
| FOUR | **470** (H384) | 452 | 463 | 445 | 470 |
| FIVE | **314** (H398) | 303 | 309 | 298 | 314 |
| SIX | **140** (H196) | 137 | 136 | 133 | 140 |

The two 300-game blocks, reported separately:

| Count | Start seed | Champion | ADD | YIELD | BOTH | Certified |
|---|---:|---:|---:|---:|---:|---:|
| FOUR | 20407640000 | 231 | 222 | 228 | 219 | 231 |
| FOUR | 20407641000 | 239 | 230 | 235 | 226 | 239 |
| FIVE | 20407650000 | 160 | 153 | 158 | 151 | 160 |
| FIVE | 20407651000 | 154 | 150 | 151 | 147 | 154 |
| SIX | 20407660000 | 68 | 68 | 64 | 64 | 68 |
| SIX | 20407661000 | 72 | 69 | 72 | 69 | 72 |

## Exact paired evidence and uncertainty

"Rescue/regress" is relative to the same qualified champion on the identical original deal. Exact two-sided probability is the conditional discordant-pair binomial statistic, **not proof of superiority or a multiple-testing-adjusted discovery**. All challenger advancement gates required **positive net in BOTH separate 300-game blocks** *and* exact pooled p<0.0025; none even achieved positive net in both blocks.

| Variant | Challenger | Rescue / regress | Net victories | Exact two-sided p |
|---|---|---:|---:|---:|
| FOUR | ADD | 1 / 19 | -18 | 0.00004005 |
| FOUR | YIELD | 0 / 7 | -7 | 0.015625 |
| FOUR | BOTH | 1 / 26 | -25 | 0.000000417 |
| FOUR | CERTIFIED | 0 / 0 | 0 | 1 |
| FIVE | ADD | 1 / 12 | -11 | 0.00341797 |
| FIVE | YIELD | **3 / 8** | -5 | 0.2265625 |
| FIVE | BOTH | 4 / 20 | -16 | 0.00154388 |
| FIVE | CERTIFIED | 0 / 0 | 0 | 1 |
| SIX | ADD | 1 / 4 | -3 | 0.375 |
| SIX | YIELD | **1 / 5** | -4 | 0.21875 |
| SIX | BOTH | 2 / 9 | -7 | 0.06542969 |
| SIX | CERTIFIED | 0 / 0 | 0 | 1 |

Because all development blocks are 600 deals, one net victory is 0.1667 percentage points. FIVE YIELD's observed difference of -0.83 percentage points arises from eleven discordant results and is statistically uncertain; **absence of significant change is not equivalence**. FOUR YIELD's -1.17 points is likewise based on seven discordant deals. FOUR ADD and BOTH negative paired directions are individually strong but were compared as a multi-arm research design, not virgin external confirmation. Source differences for other arms remain small and variable. The strict predeclared gate fails every challenger, and no untouched championship seeds are opened.

## Mechanism and exact theoretical interpretation

The source records' physical changed-seat target multiplicities explain the collisions without leaking secret hands into playable policies:

- FOUR YIELD changed exactly seven games and **regressed all seven** by changing an incumbent singleton target **1 -> 0**. FOUR ADD changed 22 games: **19 actual regressions by creating 1 -> 2 target collisions**, one real 0 -> 1 rescue and two neutral changes. A public nominee by itself cannot know whether the other players are about to produce the current rank.
- FIVE YIELD changed 15 games: **three true rescues** all changed 2 target copies to exactly 1, while **eight regressions** removed the only target (1 -> 0), plus four neutral changes. Winning rescue example seed **20407650069**; another **20407651238**. Five-player duplicate-to-singleton repair is physically real, but the blind rule chooses it too often when the champion's 8 was already unique.
- SIX YIELD changed 15 games: **one real 2 -> 1 rescue** (seed **20407661110**) and five regressions, with other changes neutral. The first block got zero rescues and four regressions, second one rescue and one regression. ADD had one rescue and four regressions. Neither arm advances.
- CERTIFIED ADD preserved champion victory on all 1,800 original games while changing only a handful of decisions; **zero measured rescues**. This does not show zero collision certificates are useless universally, only that the evaluated sparse same-stage rule gives no benefit here.

The new [H462 exact original-deck construction](H462_ORIGINAL_DECK_YIELD_RESCUE_THEOREM.md) independently proves that *a specific unilateral target yield* changes a legal losing outcome into a win in **all three counts**, including the paradoxical FIVE/SIX saving the third 8 from extinction in the penultimate row for a compulsory final 8/9/10 singleton chain. [H462 independent actual original-game proof workflow SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48698169207).

The companion [H464 exact FOUR terminal-decision identity](H464_FOUR_TERMINAL_YIELD_POSTERIOR_THEOREM.md) proves that if seat s holds target t and obsolete o<t, yielding o beats playing t precisely when the other three planned card choices contain exactly one t and every subsequent needed rank as a singleton. Playing t wins when the others contain zero t with the same suffix condition. Therefore correctly posterior-conditioned target YIELD expected benefit is **P(other target count=1 AND suffix singletons | own/public observations) minus P(other target count=0 AND suffix singletons | own/public observations)**. For t<=7, FOUR final-round yielding cannot win because at least four required target/suffix cards cannot fit among three other seats. This is a mathematical filter and possible decision feature, not a new qualified strategy. H464's deliberately uniform independent-action toy model is *not* the current champion's public-history-conditioned behavior; do not extrapolate its ratios to real play.

## Integrity and next research

1. Exact source per-seed individual winner/change vectors are preserved in [H463 literal archive](H463_CAPTURED_H461_ORIGINAL_RECORDS.json) and were independently compared with the source summaries before archive publication. [H463 independent audit code](h463_independent_h461_archive.py) checks original-deck engine physics, per-seed five-arm winner/change flags, individually elected one-seat changes, exact paired arithmetic, all original forensic mechanisms and first witnesses, plus deliberate byte corruption. Its workflow outcome must be inspected independently of H461 source passes before describing it as complete.
2. The test demonstrates why **the relevant unobservable quantity is other players' *planned simultaneous target plays*, not just their target card holdings**. A correct posterior must condition on the *same legal policy charts* other seats actually use and on full public attribution; naive ownership or action-independence is not enough. Develop public-history and own-private-card estimators of this actionable collision probability, test earlier FOUR sixth, FIVE fifth, SIX fourth decisions on entirely new disjoint paired seeds. Avoid H410 terminal-guard rediscovery.
3. No champion promotion, no three-player optimization, no virgin 2x3000 championship holdouts, and no recalculation of the historical December 2–8 pilot. Source code and negative results preserved exactly. The old broad unit suite still includes stale invented FOUR eighth-round assertions, and is not declared globally green.

**Qualified champions remain FOUR H384, FIVE H398, SIX H196.**
