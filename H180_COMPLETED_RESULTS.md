# H180: private-hand hash volunteering FAILS across FOUR/FIVE/SIX STANDARD (2026-12-06)

Frozen pre-observation [protocol](H180_PRIVATE_HASH_CLAIM_PROTOCOL.md); [all seven jobs successful](https://github.com/udeudeude/solving-count-to-10/actions/runs/47673796790), including 6 independently seeded 1,000-deal original physical cohorts, source skeptical tests, full-game audit of the first five seeds per block, and replay. Every actual live opening policy reads only its own hand and public attributed history. Offline original-hand terminal feasibility is an **omniscient ceiling**, NOT actual team wins and NOT grounds for promoting a champion.

## Physically winnable after the opening; counts out of 2,000 per player count

| First-round protocol | FOUR | FIVE | SIX |
| --- | ---: | ---: | ---: |
| **Confirmed champion opening** | **1536 (76.80%)** | **1177 (58.85%)** | **798 (39.90%)** |
| Independent-like hash p-star, duplicate-spare fallback | 1277 (63.85%) | 1050 (52.50%) | 740 (37.00%) |
| Same p-star, high-card fallback | 1234 (61.70%) | 1054 (52.70%) | 712 (35.60%) |
| One-third hash, duplicate-spare fallback | 1259 (62.95%) | 1046 (52.30%) | 742 (37.10%) |
| Every holder plays rank one | 785 (39.25%) | 462 (23.10%) | 292 (14.60%) |
| Only seat zero may claim rank one | 1385 (69.25%) | 1036 (51.80%) | 680 (34.00%) |

For p-star + duplicate-spare versus confirmed champion, **paired feasibility changes** are FOUR **-259/2000 = -12.95 points** (block differences -126, -133), FIVE **-127/2000 = -6.35 points** (blocks -71, -56), SIX **-58/2000 = -2.90 points** (blocks -46, -12). All SIX arms fail to improve feasibility in both independent SIX blocks, including the closest one-third hash (-52 and -4). No physical winner and **no full-game win-rate experiment warranted** for these unanchored policies.

**Unexpected contrast to H179:** FIRST-ROUND exactly-one-rank-one plays (out of 2000) were original champion **1286 FOUR**, **1127 FIVE**, **910 SIX**; for H179 p-star hash **891 FOUR**, **926 FIVE**, **883 SIX**. In particular, the champion achieves **64.3% and 56.35% singleton rates** for FOUR and FIVE, substantially above H179's ~45% benchmark because that mathematical benchmark optimizes a **restricted independent, symmetric Bernoulli claim model**. The benchmark is not an unrestricted optimum! SIX's champion singleton frequency 45.5% is close to that independent benchmark, but better after-opening feasibility still favors it. Hashing own hand does not create independent coin flips under correlated without-replacement physical deals, and it also changes collateral card expenditures and every subsequent opening.

Controls clarify the failure: the apparently favorable anti-collision probability rule changes the first round on **about 94–96%** of sampled deals, more radically than its moderate per-holder claim probability suggests; among SIX 1000-deal cohorts, **140/186 and 168/180** feasible rescues/regressions for p-star spare. Physical ceiling is sensitive to how every nonclaimant spends its *other* card, not only to collision avoidance.

Negative physical witness seeds for p-star spare: FOUR 991400001 / 992400001, FIVE 991500003 / 992500004, SIX 991600002 / 992600002. Positive counterexample witnesses: FOUR 991400003 / 992400032, FIVE 991500000 / 992500022, SIX 991600001 / 992600006. These deterministic seed witnesses can be replayed independently; they are not curated success estimates.

## Ledger and next hypothesis

H179's exact near-invariant theoretical singleton optimum remains correct *within its stated restricted model*. H180 empirically refutes transferring that optimum naively into actual complete-opening play. Crypto hash did not cure crowding, because a local hash threshold is not a good substitute for the already structured champion's choice rule. New counterintuitive direction: instead of **replacing** champion round-one decisions on almost every deal, occasionally **thin** only champion's voluntary rank-one choices using a private hash; preserve all unaffected champion choices and measure the effect on true physical feasibility before attempting full-game Bayesian policy changes. Freeze distinct fresh seeds and enforce zero hidden-opponent-hand reads.
