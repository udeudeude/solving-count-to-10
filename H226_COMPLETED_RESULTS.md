# H226 complete: extinction, computational cap, and genuine team-decision failures separated

7 December 2026. [Frozen-before-outcomes protocol](H226_FROZEN_COVERAGE_PROTOCOL.md) | [original-game source](h226_coverage_atlas.py) | [seven skeptical tests](test_h226_coverage_atlas.py) | [all **7/7** experimental and skeptical jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47809025457).

**Design:** SIX **independent** cohorts, TWO untouched original 250-shuffle-seed blocks per primary player count (1,500 legal full games). Unmodified frozen champions FOUR H220, FIVE H216, SIX H196. The original 30-card deck has three copies of every rank; one card per nonempty seat per simultaneous round; original FOUR has unequal 8/8/7/7 hands. All 1,500 original complete games independently replayed and public plays checked to be attributable. Each game was assigned one mutually exclusive opening state. True remaining private hands were given ONLY to a post-play exhaustive two-round feasibility auditor. They were NEVER passed into the live champion policy or posterior planner.

## Main 1,500-deal decomposition

| Player count; 500 original deals each | Early success | Public extinction of a future rank (certain defeat) | Computational posterior over cap, rank not extinct | Exact posterior usable | Actual complete-game wins | Physically possible wins from opening |
|---|---:|---:|---:|---:|---:|---:|
| **FOUR H220** | 212 | 85 | 0 | 203 | **388 (77.6%)** | **392 (78.4%)** |
| **FIVE H216** | 45 | 147 | 3 | 305 | **248 (49.6%)** | **310 (62.0%)** |
| **SIX H196** | 9 | **296** | **40** | 155 | **113 (22.6%)** | **200 (40.0%)** |

`cap` is FIVE >5,000 original-deal rank worlds or SIX >10,000. FOUR has a separate small exact pair planner, without such a cap.

## Where actual victories were recoverable at the same opening

| Per 500 physical deals | FOUR | FIVE | SIX |
|---|---:|---:|---:|
| Total physically salvageable champion defeats | **4** | **62** | **87** |
| In exact-posterior-eligible states | 4 | 62 | **59** |
| In capped-but-not-extinct states | 0 | **0** | **28** |
| In publicly rank-extinct states | 0 | 0 | 0 |

**The key counterintuitive discovery: all 40 SIX capped states were physically winnable.** A cap is NOT a game-theoretic dead end. With H196's fallback, only 12 of these 40 actually won: **28 missed wins, or 5.6 percentage points of the entire 500-deal sample**, remained physically achievable. By comparison, 59 additional missed wins (11.8 points) were in the 155 computationally eligible states. These are retrospective **omniscient upper bounds**, not practical achieveable improvements; private-information constraints may make some unavoidable.

However, the biggest six-player opening bottleneck remains mathematical: **296/500 (59.2%)** had already publicly exhausted all three copies of at least one still-needed rank. No terminal planner or extra communication can repair those deals after that cut. H217's independent earlier 2,000-SIX observation (1,181 of 1,194 irrecoverable openings missing a needed rank) converges on the same causal diagnosis.

## Independent original-deal blocks

| Count / seed start / n=250 | Actual wins | Physically possible | Early win | Extinct | Capped | Eligible | Missed wins in capped / eligible |
|---|---:|---:|---:|---:|---:|---:|---:|
| FOUR 1571400000 | 196 | 199 | 109 | 41 | 0 | 100 | 0 / 3 |
| FOUR 1572400000 | 192 | 193 | 103 | 44 | 0 | 103 | 0 / 1 |
| FIVE 1571500000 | 118 | 150 | 23 | 71 | 1 | 155 | 0 / 32 |
| FIVE 1572500000 | 130 | 160 | 22 | 76 | 2 | 150 | 0 / 30 |
| SIX 1571600000 | 56 | 97 | 2 | 149 | **22** | 77 | **15 / 26** |
| SIX 1572600000 | 57 | 103 | 7 | 147 | **18** | 78 | **13 / 33** |

SIX capped rank-world counts ranged above 10,000 up to 64,395 in these samples; 37/40 fell in the 10,001–50,000 world bin (21+16), 3/40 above 50,000. Most SIX capped cases are not astronomically large compared with 10,000: intelligently compressed or selectively sampled contingent team optimization is a plausible next experiment. FIVE had only three caps in 500 games; two won despite fallback, one was physically impossible, and none was a recoverable defeat. Larger FIVE posterior budgets are therefore a poor next priority relative to improved team codebooks.

## Hypothesis verdicts, uncertainty, failure witnesses

- **H226-A supported empirically twice independently:** 22/22 and 18/18 SIX capped states were physically winnable, with 15 and 13 recoverable champion losses respectively. It establishes a valuable computational target, NOT proof that decentralized strategies can rescue all 28.
- **H226-B falsified on these samples:** capped SIX states were not predominantly physical dead ends. By contrast, the explicit rank-extinction certificate always correctly identified physical impossibility, checked by exhaustive independent oracle.
- **H226-C supported:** FOUR terminal headroom 4/500 only; FIVE 62/500, all eligible; SIX 87/500, split 59 eligible and 28 capped. The counts require distinct interventions.
- **H226-D intriguing but correlational:** conditional on avoiding public rank extinction, high-belief-count capped SIX positions were 40/40 physically feasible, versus 151/155 for eligible positions. This is not evidence that making the posterior harder improves wins; common causes and selection abound. It contradicts the intuitive heuristic that high posterior entropy is itself a fatal flaw.

Reproducible witnesses: SIX capped-and-recoverable 1571600049, 1572600000; SIX eligible-and-recoverable 1571600003, 1572600002; SIX rank extinction 1571600000, 1572600003. FOUR eligible-but-lost-though-recoverable 1571400033, 1572400236. FIVE eligible recoverable 1571500005, 1572500001; FIVE cap-only 1571500046 and 1572500110.

The sample is not a new champion trial: 500 deals per variant yield sampling uncertainty. No private-hand leaks, silent play restriction respected, no player hand revealed during a game, no three-player computation. Confirmed champions remain **FOUR H220, FIVE H216, SIX H196**, 16 historical independent promotions.

## Concrete research allocation next

1. **SIX primary (two distinct projects):** before the remaining two rounds, protect future ranks against extinction, correctly reconditioning the new opening posterior; then target the **40/500 viable but capped** SIX positions with a deterministic public, private-safe approximate codebook, and independently check actual wins versus the frozen H196 fallback. A more expensive exact solver on every position is not the only approach; sparse factorized beliefs or stratified world sampling may work, but must honor the original physical-deal likelihood. Also improve eligible SIX decisions (59/500 theoretical salvageable).
2. **FIVE:** improve common public-history-conditioned joint contingent private-pair codebooks; do **not** prioritize raising the 5,000-world cap, which had zero missed wins in these two cohorts.
3. **FOUR:** increase opening resource survival; more endgame search cannot capture much on the existing opening. Continue the H220 correctly conditioned last-copy strategy. Any human-playable simplification needs its *own* full-game evaluation and should not inherit the computational champion's win rate.

Evaluate the seven-day pilot by reproducible verified **actual complete-game wins**, valuable mathematical distinctions, negative findings, and validated holdouts. H226 is a diagnostic discovery that identifies where research can matter, not a promoted strategy.
