# H247 completed: coherent SIX authenticated early-bit experiment (negative)

Completed 7 December 2026 Eastern / 8 December 2026 UTC. The [frozen preregistration](H247_FROZEN_COHERENT_SIX_ERASURE_PROTOCOL.md) precedes outcome inspection. [All three original verification and experiment jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47953783865). Six-player STANDARD only, original physical 30-card deals, one simultaneous attributable card per active seat. The seeded original deck is **paired** between H196 and H247; independent cohorts are disjoint.

| Original-deck seeds | Games | H196 wins | H247 wins | H247 rescues | H247 regressions | Changed trajectories | Authenticated bits | Erasures | Paired exact two-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1747600000–1747600199 | 200 | 39 | 39 | 1 | 1 | 13 | 1 (bit 1) | 46 | 1.0 |
| 1748600000–1748600199 | 200 | 56 | 56 | 3 | 3 | 12 | 1 (bit 0) | 47 | 1.0 |
| **Combined** | **400** | **95 (23.75%)** | **95 (23.75%)** | **4** | **4** | **25** | **2** | **93** | **1.0** |

First original discordant examples: seed 1747600070 regresses, 1747600152 rescues; seed 1748600067 regresses, 1748600077 rescues. These are real paired outcomes, not physical-feasibility counterfactuals. The bit/erasure audit passed on each case; **no receiver override counter was reported**, so no evidence of the intended receiver-redirection mechanism was observed. Changes can originate directly from sender's nonneutral erasure decision and from the correctly reconstructed changed opening. We do not attribute four rescues to successful communication without an intervention analysis.

**Interpretation:** The proof of an authenticated bit channel stands, but H247 demonstrated only **2 decoded bits out of 400** true games (2/95 active round-one signal opportunities, approximately 2.1%). Erasure occurred 93 times, vastly more often than useful messages. The real-game strategy has zero observed gain over H196 on both independent blocks; it fails the registered positive-two-blocks and p<0.01 gate. **No promotion**. This does not establish equivalence (only eight outcome discordances; effect uncertainty remains material), nor does it refute other signaling policies.

**Next discriminating test H248:** elect a different sender using the publicly attributable first-round cards, favoring a player who did not spend 1 or 2, and keep the sender/receiver decision rule plus correctly conditioned original-deal posterior. Test paired actual wins on untouched development seeds, alongside H247 as an interpretive arm. Avoid claiming causal gain if the elected sender merely increases erasure costs. FOUR H220 and FIVE H216 remain champions alongside SIX H196. No three-player computation.
