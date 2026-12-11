# H492 completed original playable rank-certificate and rotating-claim comparison

December 11, 2026. [Prospectively frozen charter](H492_FROZEN_CERTIFIED_RANK_CASCADE.md), [reproducible source](h492_certified_rank_cascade.py), [source original 7/7 jobs SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48772918496), [all six literal source job outcomes and 300-seed winner vectors captured](H493_CAPTURED_H492_ORIGINAL_RECORDS.json).

**These are 1,800 genuinely NEW matched original-deck development deals, 600 per primary STANDARD player count**, 4 live legal policy arms per deal, each with independent strategy state and matching deal/random seed. This is not H491's reused after-game oracle census. The H492 candidate strategies never inspect other private hands, simultaneous teammate choices or later information. Original 30 cards, three copies of each 1..10, one attributable card per player per simultaneous row; FOUR 8/8/7/7 seven full rounds with two never played, FIVE six rounds, SIX five.

## Original whole-game victories

| Variant | Qualified champion | Certified current target | Certified future cascade | Rotating public claimant |
|---|---:|---:|---:|---:|
| FOUR | **466/600** | 466 | 466 | 466 |
| FIVE | **318/600** | 318 | **301** | 314 |
| SIX | **137/600** | 137 | **135** | 132 |

All three challengers **FAIL** the frozen both-blocks-positive and paired p<0.0025 advancement requirements. No champion promotion; no untouched championship holdouts consumed. Qualified champions remain FOUR H384, FIVE H398, SIX H196.

Against champion, the certified-future `cert_cascade` generated **ZERO rescues and 19 actual regressions**, 17 in FIVE and 2 in SIX, while FOUR tied. FIVE's pooled 0 rescue / 17 regression paired exact two-sided p=**0.0000152588**, strong evidence this intervention is harmful on these development deals, not merely inconclusive. SIX's two regressions give p=.5. The nominated rotating claimant yielded FIVE 0 rescues / 4 regressions and SIX 0 / 5. The certified-current-target rule tied the champion on all **1,800** seeds: it truly changed chosen cards in some games without changing the winners.

## How often these policies actually intervened

| Diagnostic, across 600 original games | FOUR | FIVE | SIX |
|---|---:|---:|---:|
| Public target 4–7 at final selectable row | 74 | 364 | 286 |
| `cert_target` changed seat-card choices | 1 | 12 | 2 |
| `cert_cascade` changed seat-card choices | 13 | 107 | 22 |
| `rotate_claim` changed seat-card choices | 1 | 8 | 12 |

These are **changed individual decisions**, not changed whole games or wins; two or more players can act in one game. The cascade changed hundreds of actual actions in FIVE and SIX, so its negative result is not explained by a no-op experiment. It deliberately replaced only a champion-selected **obsolete** rank at target 4–7; it never replaced a champion-selected useful rank. Earlier champion public histories are byte-identical across all arms, avoiding the known H479 changed-policy Bayesian model bug. The FIVE/SIX final row was physically compulsory and did not reuse a wrongly conditioned posterior.

Concrete full original-deck regression witnesses: FIVE seed **20409150068** and **20409151007**, SIX seed **20409161223**. Concrete intervention without rescue: FOUR seed **20409141019**.

## Why correct information gave bad decisions

[H494's exact extinction theorem](H494_NO_PREMATURE_MONOPOLY_THEOREM.md) identifies a structural danger: if two copies of rank `v` have already been publicly played, then holding the only remaining `v` proves that it will be unique when played. Yet playing it at a current target **below v** is fatal if this row does not also deliver every intervening rank exactly once. If the row's target stops at or below v, the final copy is gone and future victory is mathematically impossible. The [H494 exhaustive 28,160-case test passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/48773446283).

This directly falsifies the intuitive notion that *certified unique future cards are safe to inject*. It does **not yet** establish that each actual H492 regression occurred through premature rank extinction. The separately implemented [H493 physical and archive audit](H493_FROZEN_INDEPENDENT_CERTIFICATE_AUDIT.md) classifies every actual intervention as counted or premature, and must complete before stronger claims.

The current-target certificate arm avoids premature extinction of its chosen rank by construction, but its scarcity (FIVE 12 and SIX 2 changed choices in 600) and exact unchanged winners indicate that it alone is not a large winning improvement.

## Statistical boundaries and next path

The p-value above measures matched discordant outcomes under these frozen development cohorts; it is not an independent championship confirmation, and the three challenger variants were explored simultaneously. H491's target-4-to-7 after-game oracle headroom remains correct and large in FIVE/SIX, but legal individual certificates do not solve the **coordination of actual simultaneous intended rank chains**. Next efforts should either preserve certified future cards until the target reaches them or infer the joint probability of lower-rank coverage from public attributed history under the actual champion opening. Earlier-round policy changes need a new correctly conditioned posterior, not stale H479 opening assumptions.

H493 independent engine/tamper auditor is separate from the source results; its launch is [here](https://github.com/udeudeude/solving-count-to-10/blob/main/.github/workflows/h493-independent-cert-cascade-audit.yml). Do not treat source completion as independent audit completion.

**Seven-day pilot discipline:** Re-score December 2–8 only for actual independently verified champion gains, not for these 1,800 new tests or H494's proof. No FOUR eighth round, no three-player variant optimization, no virgin holdout consumption.
