# H307 completed: SIX opening repair recovers weak tail, ties champion
**Completed 2026-12-08/09 in New York; all THREE source-pinned original-game jobs successful.** Frozen prospectively before either cohort: [protocol](H307_FROZEN_RECONDITIONED_SIX_PROTOCOL.md), [implementation](h307_reconditioned_six.py), [independent skeptical tests](test_h307_reconditioned_six.py), [original workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48205688298).

Original 30 physical cards (three copies each rank 1..10), SIX 5 cards per seat, exactly one simultaneous attributable card played by each seat each turn. No postdeal communication. H307's first three turns *exactly* equal H295's legal opening; its final two-round action tables infer the complete original-deal posterior conditioned on **that opening**, not H196's different policy. Each actual hand and trace independently replayed, including every original-deal source cohort game. Skeptic 6 tests passed.

| SIX policy / matched original deal block | Start 2406300600 (300) | Start 2407300600 (300) | Total wins /600 |
|---|---:|---:|---:|
| H196 current champion | 77 | 76 | **153** |
| H295 same opening, weak continuation | 32 | 34 | **66** |
| H307 exact posterior continuation | **77** | **77** | **154** |

Paired H307 versus champion H196: **86 rescues / 85 regressions**, exact two-sided McNemar/binomial p=**1.0**; first block 44/44 and second 42/41. The observed gain is only +1/600 (0.167 percentage points), nowhere near the frozen gate, and does **NOT** justify promotion or fresh holdouts. H307 versus H295, with **identical first three public rounds**, yielded **96 rescues / 8 regressions**, exact p=**2.765282829763092e-20**, a substantial statistically persuasive improvement for repairing the *same* opening's terminal decisions. This is an empirical achievement over the weak same-opening control, **not** over H196.

H307 had 227/600 eligible original exact fourth-round public posteriors, 36 capped cases, 226 strictly better exact conditional plans, and **200 actual fourth-round changes** versus H295. The forbidden retrospective physical last-two-round oracle rated H307's opening **275/600 feasible**, of which H307 converted 154; 320/600 were missing a still-needed rank by the three-round cutoff (5 more impossible for other reasons). Thus **121/600** losses were still physically recoverable after the opening by an omniscient scheduler, while 325/600 were already physically impossible. All early feasibility numbers refer strictly to the H295/H307 opening, not an H196 matched comparator.

Source literal blocks:
- [job 147968900029](https://github.com/udeudeude/solving-count-to-10/actions/runs/48205688298/job/147968900029): H196 77, H295 32, H307 77, rescue/regress H196 44/44, H295 51/6; feasible136; missing162; fourth changed100; posterior eligible116, capped14.
- [job 147968899862](https://github.com/udeudeude/solving-count-to-10/actions/runs/48205688298/job/147968899862): H196 76, H295 34, H307 77, rescue/regress H196 42/41, H295 45/2; feasible139; missing158; fourth changed100; posterior eligible111, capped22.
- [skeptic job 147968899623](https://github.com/udeudeude/solving-count-to-10/actions/runs/48205688298/job/147968899623): six tests pass, including original one-card STANDARD engine tests.

Concrete SIX seeds: 2406300602 H307 rescued versus both H196/H295; 2406300605 H307 regressed versus H196; 2407300603 rescue versus H196; 2407300604 regression versus H196. Reproducible through `python h307_reconditioned_six.py 2406300600 300 --audit 300` (and 2407300600). Cohorts used only for development; untouched independent championship holdouts preserved.

**Scientific conclusion:** The catastrophic SIX H295 (66/600) result was predominantly a *continuation modeling* failure, rather than evidence that its early rounds are categorically unusable. Properly conditioning an exact physical posterior restored 88 victories, reaching parity with H196 on these frozen observations. There is no verified new champion. More informative next question: on the **same physical deals**, do H196 and H307 openings lead to distinct physically feasible suffixes? H308 freezes matched all-count crossover decomposition and explicitly separates early opportunity from late private-coordination error.

**Champions remain FOUR H262, FIVE H216, SIX H196.** No THREE effort, no virgin holdout use.
