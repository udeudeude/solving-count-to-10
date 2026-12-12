# H551 research report: H546 original full-game results and H550 exact information tradeoff

Research date: December 11, 2026 (Eastern). Entire focus: FOUR, FIVE, SIX one-card STANDARD; no THREE optimization. The experiment is not a prospective independent championship confirmation.

## H546: completed SIX original physical complete games, 600 distinct development deals

[Preregistered protocol](H546_FROZEN_RISK_SAFE_COHERENT_SIX.md) was frozen BEFORE collecting these winners. [Source](h546_rank_safe_coherent_six.py) uses one private card per seat per simultaneous row, publicly attributable prior plays, exactly FIVE rows maximum, and preserves every physical original shuffled 30-card deck. Source execution and physical replay: [3 of 3 jobs SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48905720506). [Literal per-game winner archive](H548_CAPTURED_H546_ORIGINAL_FULL_GAMES.json), two separate 300-game blocks.

| Complete-game SIX outcome | Block 20412160000 | Block 20412161000 | Combined 600 |
|---|---:|---:|---:|
| Qualified H196 champion | 82 | 74 | **156** |
| H546 changed rank-safe opening, weak fourth-round suffix | 19 | 26 | 45 |
| H546 same opening, correctly policy-conditioned exact fourth-round solver | 81 | 65 | **146** |

Paired *H546 vs champion*: first block 55 rescues/56 regressions; second 48/57; combined **103 rescues, 113 regressions**, exact two-sided binomial **p = 0.5403901087546997**. Difference -10 games / 600, or -1.667 percentage points, statistically inconclusive and BOTH blocks negative. Fails preregistered strict positive-both-block/p<0.0025 qualification. **No promotion.**

Paired *H546 coherent vs same opening, weak continuation*: combined **108 rescues, 7 regressions**, exact paired p **2.2527678876397474e-24**. The correctly changed-policy-conditioned posterior strongly improves the altered opening's fourth-round continuation; it is important but does NOT make the overall game beat H196.

Source H546 first-row data (600 original matched decks): champion fatal needed-rank depletion **61** versus H546 **17**, through rank3 **80** versus **105**, through rank4 **44** versus **66**. This is a confirmed opening advantage without a confirmed full-game advantage. Source planner produced eligible exact posterior in **239** complete-game histories, skipped the model complexity cap **30** times, and strictly improved its own expected fourth-round objective **229** times within eligible histories. These are diagnostic counts, NOT 239 new wins. When a prefix is already irrevocably dead, the solver deliberately does not create an exact plan.

Literal failure example H546 regression versus H196 original seed **20412160006**, rescue original seed **20412160003**. Both examples have actual original physical deck provenance; no teammate's unseen hand is passed to any live agent. Independent aftergame mirror must not be conflated with a playable omniscient strategy.

## H547 retrospective stratification now verified

The previously failed [H547 bit-reproducibility job](https://github.com/udeudeude/solving-count-to-10/actions/runs/48905857882) raised `KeyError` because converting a Python `Counter` to a dictionary silently omitted an explicitly measured zero. [Correction commit](https://github.com/udeudeude/solving-count-to-10/commit/2bb5fbf287e8b6efc0ac59441296a27ba2dd7cd9) preserves zero-valued metric keys; its replacement [verification PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48912894928), both skeptical tests and full archived decomposition. This verifies the earlier SIX H543 fatal-first-row saved 68/introduced14, with just seven saved openings reaching rank3; it does NOT constitute new games.

## H550 exact 4/5/6 mathematical information channel

[Standalone exact weighted rank-multiset enumeration](h550_public_action_information_atlas.py), [three skeptical checks](test_h550_public_action_information_atlas.py), [successful source workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48913233380). Every legal own-hand rank-multiset has exact physical weight product of C(3,multiplicity) over the ten ranks, summing to C(30,hand size), including unequal FOUR 8/8/7/7 seating. For each player, calculate mutual information in bits between their public first action and the private event of retaining rank 4 afterward.

| STANDARD | Risk-safe role mask | Unrestricted throughput role mask | Probability rank4 remains privately held (risk / unrestricted), seat average | Public action information about remaining rank4 (risk / unrestricted) |
|---|---:|---:|---|---|
| FOUR | 5 | 5 | 43.884% / 43.884% | 0.07291 / 0.07291 bits |
| FIVE | 3 | 31 | **41.558% / 30.912%** | **0.06999 / 0.14954 bits** |
| SIX | 7 | 15 | **32.165% / 28.437%** | **0.07963 / 0.10357 bits** |

**Exact within this restricted public-code family:** More conservative FIVE/SIX charts leave rank4 in private hands more often while reducing how much the individual public play reveals about its remaining availability. Information is not necessarily utility, and the prior probability of retention also changes. This is a single-seat marginal, not the fully coupled Bayesian posterior after all players' public actions; it CANNOT by itself causally explain H546's missing win advantage. Potential novel objective: conserve ranks while designing informative *joint* public actions rather than optimizing isolated card survival. [Recorded as testable unorthodox hypothesis](UNORTHODOX_HYPOTHESES_LEDGER.md).

## Independent work and next decision

[H548 independent physical-deck and archival mirror](h548_independent_h546_physical_audit.py) with separate simultaneous-round evaluator and tamper tests: [verification workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48912970431). Skeptical jobs passed; the two 300-deal independent mirrors were still running at first report.

[H549 retrospective complete-game conversion audit](h549_h546_survival_to_victory.py): on the SAME original 600 development deals, classify first lethal public rank exhaustion by round, winners among cases that H546 rescued from early death, and wins lost even though the opening survived. Its [workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48913105834) includes skeptical tests and two physical cohorts. No post hoc analysis is an independent holdout. This is designed to distinguish a true option-value rescue from a later-round coordination failure.

Full-game qualified champions **FOUR H384, FIVE H398, SIX H196**. No championship virgin holdouts consumed, no changed policy sent to THREE, no proof of strategy optimality. Historical December 2–8 pilot must be scored on its own contemporaneous achievements, not retroactively inflated by these December 11 results.
