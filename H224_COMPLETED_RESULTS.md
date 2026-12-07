# H224 completed: exact final-two-round coordinated repair atlas, FOUR/FIVE/SIX STANDARD

7 December 2026. [Frozen original research protocol](H224_FROZEN_TERMINAL_REPAIR_PROTOCOL.md) | [source](h224_terminal_repair_atlas.py) | [skeptical tests](test_h224_terminal_repair_atlas.py) | [7/7 GitHub jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47799051505).

**What was independently checked:** Each of the three player counts received TWO independent 500-original-physical-deal cohorts with the unchanged frozen H220/H216/H196 champion and H223 mathematically nonregressing terminal veto. The skeptic ran **12 successful tests** including source simultaneous one-card rules, unequal FOUR 8/8/7/7 hands, independent original-game replay and sharp exact-two-round witnesses. All **3,000** original paired games passed independent physical replay and exact reconstruction of the champion and veto outcomes. Source code replayed each actual plan, then used the real private residual hands **OFFLINE ONLY** to enumerate every legal penultimate group action and its forced final action. These private hands NEVER enter live policy actions; the oracle is an impossibility/feasibility diagnostic, not a playable strategy.

## Main result

| STANDARD players | Frozen champion actual wins / 1,000 | Upper bound if final two rounds were perfectly coordinated | Salvageable champion failures | H223 changed complete-game traces | Changed traces still physically salvageable |
|---|---:|---:|---:|---:|---:|
| **FOUR H220** | **803** | **811** | **8 (0.8 points)** | 30 | 0 |
| **FIVE H216** | **501** | **629** | **128 (12.8 points)** | 74 | **2** |
| **SIX H196** | **238** | **414** | **176 (17.6 points)** | 97 | 0 |
| **Total, distinct player-count trials** | 1,542/3,000 | 1,854/3,000 | **312** | **201** | **2** |

The upper bound is **conditional on keeping the actual unchanged opening**, and it assumes omniscient coordination of the final two rounds. It is NOT an achievable private-information policy or a new champion. The FOUR/FIVE/SIX rows are different games and must not be read as one comparable win-rate population.

**Minimum number of players whose penultimate card choice must change** to rescue every physically salvageable champion loss:

| Number of seats changed | FOUR | FIVE | SIX |
|---|---:|---:|---:|
| 1 | **8** | **95** | **132** |
| 2 | 0 | **29** | **42** |
| 3 | 0 | 3 | 2 |
| 4 | 0 | 1 | 0 |

This fully resolves the H223 paradox. The certified doomed-card veto really changed 201 original traces, but **199 of those were already physically unwinnable by the final-two-round cut**. TWO FIVE changed positions were still mathematically winnable; one needed **two** jointly changed seats and the other **four**. A safe individual veto cannot independently repair either.

## Prespecified independent cohort breakdown

| Cohort (500 each) | Champion wins | Salvageable champion losses | H223 trace changes | Changes physically salvageable |
|---|---:|---:|---:|---:|
| FOUR 1531400000 | 399 | 3 | 16 | 0 |
| FOUR 1532400000 | 404 | 5 | 14 | 0 |
| FIVE 1531500000 | 258 | 61 | 41 | 0 |
| FIVE 1532500000 | 243 | 67 | 33 | 2 |
| SIX 1531600000 | 118 | 86 | 51 | 0 |
| SIX 1532600000 | 120 | 90 | 46 | 0 |

**Failure/rescue diagnostics:** FOUR exemplar salvageable one-seat repair 1531400011; FIVE exemplar 1532500163 changed by H223 but still theoretically winnable only with coordinated others, and seed 1532500204 needing four altered seats; SIX exemplar salvageable multi-seat endgame 1531600032 (two seats) and 1532600026 (three seats). Fatal/irrecoverable H223 intervention witnesses FOUR 1531400053, FIVE 1531500013, SIX 1531600000.

## Hypotheses and next research

- **H224-A multi-agent repair barrier SUPPORTED:** FIVE two H223-triggered winnable positions require 2 and 4 seats to change; many other FIVE/SIX failures also require >1.
- **H224-B all H223-triggered outcomes were already doomed REJECTED** (2 FIVE exceptions), but supported for observed FOUR/SIX.
- **H224-C strongly different bottlenecks by player count SUPPORTED:** FOUR late coordination nearly saturated (0.8 point gap); FIVE/SIX have substantial salvageable capacity (12.8/17.6 points) under their respective original openings.
- **H224-D individual safe veto cannot fix an inherently joint choice CONFIRMED as a valid explanation of those two FIVE examples**, not a proof of an unavoidable information-theoretic limit.

Next: for FIVE and SIX, improve *shared public-history-conditioned private-hand codebooks*, not unilateral terminal vetoes. H225 separately freezes an expanded four-order SIX codebook search and prospective actual-game trials. FOUR should emphasize preserving resource viability earlier. For SIX distinguish posterior cap failure from already-extinct rank as in H222. Don't use omniscient winning assignments as actual player decisions; they are offline upper bounds.

**Champions unchanged:** FOUR H220, FIVE H216, SIX H196, sixteen historically independently confirmed actual-game promotions. **Zero THREE simulation** in H224. The 7-day pilot should value this falsifiable causal diagnosis, not an inflated claim of winning improvement.
