# H469 completed: H467 global-FOUR optimal codebook is almost never on-path

**2026-12-10 Eastern / 2026-12-11 UTC.** Qualified four-player H384 champion, original STANDARD one-card-per-seat rules, exactly seven full rounds with two unused cards. Frozen H467 challenger and six hundred original-deck development deals were specified *before* results in [H467 charter](H467_FROZEN_EXACT_GLOBAL_FOUR.md). This report is a completed negative-development result, not championship confirmation.

## Primary original results

Source: [H467 original workflow, all 3 jobs success](https://github.com/udeudeude/solving-count-to-10/actions/runs/48705313135). Each of the two nonoverlapping 300-game source jobs independently physically replayed both complete H384 and H467 game histories. Original, exact per-seed winner and changed-game bytes are archived verbatim in [H469 source archive](H469_CAPTURED_H467_ORIGINAL_RECORDS.json).

| Original source start | H384 wins /300 | H467 wins /300 | Rescues | Regressions | Different actual full-game public histories | Prefixes with strictly better global posterior score |
|---|---:|---:|---:|---:|---:|---:|
| 20407840000 | 236 | 236 | 0 | 0 | 0 | 0 |
| 20407841000 | 226 | 226 | 0 | 0 | 0 | 1 |
| **Pooled 600** | **462 (77.0%)** | **462 (77.0%)** | **0** | **0** | **0** | **1** |

Exact paired two-sided discordance probability **p=1**, but zero discordances give no evidence about superiority or equivalence on unseen deals. H467 fails the prospectively preregistered improvement gate (strict net positive in BOTH 300-game blocks and p<0.0025). No promotion and no virgin championship holdout consumption.

H467 exhaustively optimizes a binary contingent codebook over the *same exact original-dealer-conditioned H384 posterior*, rather than settling for H384's multistart coordinate optimum. Nevertheless, across the 600 sampled actual plays the optimizer never changed a played card.

## What happened in the one mathematical improvement?

At seed **20407841224**, the public six-round transcript admits exactly **16** weighted original hidden worlds. Its exact unnormalized posterior mass is **8,266,860**, and H467 increases the global weighted terminal reward by **236,196**. Thus the *conditional* optimal global posterior success gain is precisely **1/35 = 0.0285714286**.

The actual residual hands were:

    seat 0: (5,6), seat 1: (10,10), seat 2: (8), seat 3: (9).

H467 altered three **counterfactual** private-pair prescriptions: seat0 (6,10) from 6 to 10, seat1 (6,9) from 6 to 9, and seat1 (8,10) from 10 to 8. None was the actual private pair held by the corresponding seat. Therefore neither actual play nor the incumbent victory changed. The exact improvement was genuine mathematically, but entirely *off the realized path*.

Summing exact expected improvements over **all** 600 sampled original games yielded just **0.028571 additional expected wins**, or **0.00476 percentage points** when normalized by all 600 seeds. This posterior-based statistic is not a confidence interval or a predicted universal rate: it concerns the observed public prefixes and the exact specified H384 posterior. Its smallness explains the null realized result.

An illustrative, model-dependent upper one-sided 95% binomial bound for an actual **history-change probability** after observing 0/600 is 0.498%; this treats the pseudorandomly generated original deals as independent identically distributed observations and is not a mathematical upper bound on the game-wide strategy difference.

## Independent skeptical audit

[H469 independent workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48712753883): **ALL THREE jobs SUCCESS**, including a separate archival byte-count and exact-paired auditor, deliberately altered source bytes that were rejected, four original-dealer engine tests, and **600 full physical game replays** from original deals. At every seed the independent checker compared BOTH literal winner bits and history-change bits, reconstructed identical public six-round prefixes, checked physical attribution and singleton progression, and independently crosschecked the optimizer's H384 world support/mass/objective. It also rederived the unique off-path witness: original actual pairs and all three counterfactual differences above.

Source: [h469_independent_h467_audit.py](h469_independent_h467_audit.py). This is a distinct audit path of original-game outcomes and arithmetic; it imports the shared H467 optimizer to check its exact objective. Its objective crosscheck is therefore *not* an independent second implementation of the entire global enumeration algorithm. H467's earlier 100 independent tiny-game brute-force tests additionally check global binary optimum, but do not exhaustively recompute the full original posterior.

## Research judgment

**Hypothesis falsified in practical magnitude on these development deals:** locally optimal H384 last-round coordination was already extraordinarily close to fully globally optimal on observed prefixes. A better mathematical objective rarely translates to a different actual card or a victory, and the only strict posterior gain was on unrealized private hands. Continuing to spend most search resources on exact FOUR final codebook optimization currently offers poor expected value. The next frontier is changing the distribution of public prefixes using **earlier**, legally observable coordination, particularly in FIVE/SIX, while maintaining original deal priors, card scarcity and no post-deal communication.

H470 separately preregisters an unexpected potential two-round obsolete-card **order channel** in all 4/5/6 counts, with the caveat that publicly certifying sender eligibility and handling erasures are hard. No claim of a ready-made safe communication code has been made.

Qualified standard champions unchanged: FOUR H384; FIVE H398; SIX H196. Historical seven-day pilot remains judged by established research outcomes and is not relabeled as improved because an auditor passed.
