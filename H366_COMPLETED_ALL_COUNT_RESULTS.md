# H366 completed: exact higher-order traps exist, but actual champion losses are mostly lower-order or already doomed

**9 December 2026 local (independently verified in GitHub Actions 10 December UTC).** Both [H366 100-original-deal per-count development blocks and skeptical tests PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48463469668). Original source-verbatim six blocks and pooled consistency checks: [H366_VERIFIED_ALL_COUNT_RESULTS.json](H366_VERIFIED_ALL_COUNT_RESULTS.json). [H367 independent authentically seven-round FOUR three-seat construction also PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48463779749). No untouched championship confirmation, no optimization of the three-player special variant.

## One critical conceptual distinction

H366 asks a retrospective **perfect-information upper bound**: suppose we freeze the champion's first five FOUR, first four FIVE, or first three SIX rounds, but then let an omniscient outsider choose all cards played during the final TWO legal rounds, knowing every actual player's remaining cards. How many games could physically be won? This is not a policy that actual players can execute, because live players may use only their OWN remaining cards and attributed public plays. The upper bounds measure **how much lost opportunity survives the opening**, not the demonstrated efficacy of a replacement strategy.

Every one of the 600 original 30-card games was independently physically replayed under the qualified champion, and the tail used the exact one-card engine. FOUR stops after round7; its 8/8/7/7 geometry leaves one unused card at each long seat, even in the offline oracle. FIVE has six full rounds, SIX has five. Two genuinely disjoint development samples of **100 deals each per variant** used fixed starts: FOUR 20243660000 and 20243670000, FIVE 20253660000 and 20253670000, SIX 20263660000 and 20263670000.

## Empirical results on actual champion-generated prefixes

| Primary STANDARD count | Champion actual victories / 200 | Additional losses the omniscient tail could save | Genie upper-bound wins / 200 | Losses already unsalvageable from that prefix |
|---|---:|---:|---:|---:|
| FOUR H262, seven rounds | **154 (77.0%)** | 22 (11.0%) | 176 (88.0%) | 24 (12.0%) |
| FIVE H216, six rounds | **114 (57.0%)** | 30 (15.0%) | 144 (72.0%) | 56 (28.0%) |
| SIX H196, five rounds | **43 (21.5%)** | 48 (24.0%) | 91 (45.5%) | **109 (54.5%)** |

The genie-headroom fractions' descriptive 95% Wilson binomial intervals across 200 original deals each are FOUR **7.38–16.09 percentage points**, FIVE **10.71–20.61**, SIX **18.61–30.37**. These quantify development sampling noise, NOT an achievable no-talk strategy win improvement. The upper bound might be very loose because the genie violates the players' information restriction.

Block-by-block independent replication:

| Count | Block A champion / genie upper | Block B champion / genie upper |
|---|---:|---:|
| FOUR | 77 / 88 | 77 / 88 |
| FIVE | 54 / 72 | 60 / 72 |
| SIX | 27 / 48 | 16 / 43 |

Exactly **109 of 200 six-player deals** were already impossible after H196's first THREE rounds, **even if the players could then coordinate omnisciently for all remaining rounds**. In FIVE the analogous figure is 56/200 after four rounds; FOUR only 24/200 after five rounds. This is strong descriptive evidence that earlier-round feasibility, not more elaborate endgame inference, deserves priority in SIX. The mechanism for those impossible positions is not established by these counts alone.

## The useful negative finding: high-order terminal barriers are possible, but NOT the prevalent recoverable loss

For every champion loss that the genie could rescue, H366 computed the *fewest seats whose first tail-round action must differ from the champion's*. The genie was also allowed to optimize all subsequent final-row cards.

| Count | Genie-rescued losses with 1 seat changed | 2 seats | 3 seats | 4+ seats |
|---|---:|---:|---:|---:|
| FOUR | 22 | 0 | 0 | 0 |
| FIVE | 24 | 6 | 0 | 0 |
| SIX | 39 | 7 | 2 | 0 |

Therefore on these 600 original deals, **no champion-genie rescue required four simultaneous first-tail-seat changes**, despite the legal [H366 six-player four-seat physical construction](H366_HIGH_ORDER_TERMINAL_SYNERGY.md). Only two of SIX's 48 rescued losses needed three first-tail-seat changes; the remaining 46 could be rescued with at most TWO (while still giving the genie omniscient control of final-row play). FIVE and FOUR similarly showed little need for exotic three-seat terminal coordination. These are observed distributional facts of this sample and this oracle definition, not universal impossibility theorems.

**The counterintuitive conclusion:** The mathematically exciting higher-order local-equilibrium barriers are *not* the best immediate research target according to the sampled champion-generated prefixes. To address SIX's more important 109/200 irrecoverable opening prefixes, investigate what is being exhausted or stranded by rounds 1–3. Merely running an exponentially larger endgame table search cannot rescue a physically impossible prefix.

## Exact constructed result, separately from population observations

[H366](H366_HIGH_ORDER_TERMINAL_SYNERGY.md) provides physically complete FIVE and SIX original 30-card public transcripts, independently enumerating all 32 and 64 last-two-round choice profiles. There exist losing positions requiring a **three-seat** joint penultimate move change in FIVE and **four-seat** change in SIX; every smaller local correction fails. [H367](H367_FOUR_THREE_SEAT_TERMINAL_BARRIER.md) supplies the missing authentically legal FOUR witness: original 8/8/7/7, five public attributed rows, **144 exact final two-row continuations**, just three winning schedules, minimum THREE changed seat actions even when long seats freely choose their final card. All seven H367 skeptical tests passed. These constructions prove pairwise search cannot be mathematically complete in the worst case, but they were engineered offline and should NOT be presented as champion-generated failures.

## Skepticism, uncertainty and next falsifier

The source census is exact for the frozen finite samples; extrapolation from 200 per variant has sampling uncertainty, and an offline omniscient upper bound is not a realistic team protocol. H366's one-seat/two-seat intervention metric counts ONLY changed **first** tail-row actions: for FOUR, changes to the long seats' last legal moves are still freely granted to the genie. Do not overclaim that a single player could independently fix the games. Sample-based genie rates are upper bounds on policies sharing the same early champion prefix, not global solvability upper bounds; a changed early policy can avoid positions this conditional oracle cannot save.

**H368 prospectively follows up on the SAME frozen already-observed 600 original deals**, without new championship trials: classify unsalvageable-prefix losses into (1) needed rank physically exhausted, (2) too many ranks for remaining action slots, (3) matching obstruction across seat capacities, and (4) residual temporal/collision constraints. This classification must be independently replayed and may find overlapping necessary obstructions. [H368 independent code](h368_original_loss_anatomy.py) · [skeptical tests](test_h368_original_loss_anatomy.py) · [source workflow](.github/workflows/h368-original-loss-anatomy.yml). **Do not report H368 counts until its jobs pass.**

## Research decision

Keep champions **FOUR H262, FIVE H216, SIX H196** unchanged. No new legal opponent-information-limited candidate was tested or qualified by the genie oracle. Resume original-physical, own-hand/public-only earlier-stage experimentation, especially in SIX and FIVE, using failure-specific mechanism identification rather than proxies such as first-row rank1 success or exotic terminal flip complexity. Preserve all six independent source records and do not retroactively change the December 2–8 seven-day pilot's dated evaluation.
