# H310 completed SIX private/public mosaic: complete-game negative result (2026-12-09)

## Design and reproducibility

[Prospectively frozen H310 protocol](H310_FROZEN_PUBLIC_MOSAIC_SIX.md), [actual code](h310_public_mosaic_six.py), [independent skeptical tests](test_h310_public_mosaic_six.py). Four independently executed original physical SIX STANDARD cohorts, 300 seeds each, with identical deals and legal privately chosen one-card actions, public attributable reveals, no postdeal speech, 5 cards per player. Both seeds (2508100600 and 2509100600) were frozen before observing any outcomes. Full trace independently replayed for every game. Original 30-card-weighted posterior replay uses the *specific* H310 opening. [Five verified successful source jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/48220419397). This run supersedes an earlier failing intermediate checkout that had not registered H310 in the hypothetical-world solver; that was an integration failure, not negative game evidence.

| Mode and seed | H196 incumbent | H307 reference | Same-opening weak tail | H310 coherent | Rescues/regressions vs H196 |
|---|---:|---:|---:|---:|---:|
| Concentrated 2508100600 | 78 | 72 | 52 | 72 | 16 / 22 |
| Concentrated 2509100600 | 64 | 79 | 43 | 64 | 14 / 14 |
| **Concentrated pooled /600** | **142** | 151 | 95 | **136** | **30 / 36**, p=0.538583 |
| Dispersed 2508100600 | 78 | 72 | 43 | 81 | 41 / 38 |
| Dispersed 2509100600 | 64 | 79 | 33 | 66 | 30 / 28 |
| **Dispersed pooled /600** | **142** | 151 | 76 | **147** | **71 / 66**, p=0.732684 |

All p values two-sided exact discordant-pair binomial probabilities. Concentrated vs H307: rescues 60, regressions 75, p=0.228103; dispersed vs H307: 57/61, p=0.782556. Compared to an **identical first-three-round opening** but weak terminal continuation, concentrated H310 rescues 55 and regresses 14, p=6.92e-7; dispersed rescues 83 and regresses 12, p=3.21e-14. This confirms a meaningful posterior-reconditioned terminal continuation benefit **without** proving a champion improvement. No untouched championship holdouts used. Both preregistered candidates fail the championship gate; H196 remains SIX champion.

H310 first round differs from H196 in 193/600 concentrated, 352/600 dispersed; first-round stall on 1 occurred 337/600 concentrated and 283/600 dispersed, indicating distinct public branches. Forty of each mode's 600 posteriors exceeded 10000 compatible residual worlds and used its announced fallback. The [H311 exact physical low-rank multiplicity theorem](H311_EXACT_MOSAIC_GEOMETRY.md) was independently verified by [the repository job](https://github.com/udeudeude/solving-count-to-10/actions/runs/48220643827). H311 predicts which private codebook is consulted, not that wins improve.

## Failure/rescue witnesses from independently replayed games

- Concentrated seed 2508100603: rescues a H196 defeat. Seed 2508100607: loses a H196 victory.
- Concentrated seed 2509100611: rescues a H196 defeat. Seed 2509100608: loses a H196 victory.
- Dispersed seed 2508100601: rescues a H196 defeat. Seed 2508100608: loses a H196 victory.
- Dispersed seed 2509100600: rescues a H196 defeat. Seed 2509100604: loses a H196 victory.

These witness seeds are now *development-consumed*, never independent holdouts. A policy's improvement in its own conditional optimizer's objective is neither a proof of globally optimal private strategy nor an observed complete-game gain over H196. These results rule out promotion of both present H310 implementations, **not** all private/public prescription mosaics.

## Research consequence

H308's impossible hindsight-selection union remains an upper diagnostic, not a strategy. H310 provides a legal private-hand/public-history mixing mechanism but fails to convert complementary wins into a robust champion gain. A defensible next test is the FIVE counterpart with all altered four-round actions reconditioned in an original-card posterior, separate fresh paired development cohorts, and exact physical checks. Also investigate interventions that prevent simultaneous extinction of future ranks, not merely local first-round counting. Favor genuinely independent holdout wins over enlarged local proxy objectives.

All findings here are empirical except exact H311 combinatorial geometry, simulator invariants, and the exact within-sample paired tests.
