# H535: completed H533 original selective second-round results

December 11, 2026. Prospectively frozen [H533 protocol](H533_FROZEN_SELECTIVE_SECOND_ROW_THINNING.md) and implementation [h533_selective_second_round_thinning.py](h533_selective_second_round_thinning.py) were committed before any H533 source results. [All seven original-source and skeptical tests PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48879426580). Six fresh original **500-game** matched cohorts, exactly **1,000 original 30-card physical deals per STANDARD count**. Every arm has the identical unmodified genuine first row and locally recomputes its own champion second-row offer before any voluntary thinning. No player sees another hand, another simultaneous proposed card, or talks after dealing. [All 90,000 original per-game metric bytes and six full unmodified original source payloads are permanently preserved](H535_CAPTURED_H533_ORIGINAL_SECOND_ROUNDS.json). Independently checked in a separate source capture step: source metadata, actual bytes 0/1, per-shard metric sums, and every individual matched rescue/regression pair.

## Actual second-round progress in 1,000 matched deals/count

**These are two-round local outcomes, NOT complete-game victories.**

| STANDARD | Qualified champion | Cap two, obsolete only | Cap two, duplicate-future filler | Cap three, duplicate | Cap two only after stall |
|---|---:|---:|---:|---:|---:|
| FOUR | **801** | 637 | 519 | 801 | 801 |
| FIVE | **697** | 697 | 697 | 697 | 697 |
| SIX | 726 | 721 | **730** | 729 | **730** |

FOUR's cap-two obsolete arm changed 182 *individual seat choices*; it rescued **9** progress flags and regressed **173**, exact paired two-sided p **1.699e-40**. Adding duplicate-future fillers changed 320 seat cards, rescued **19**, regressed **301**, p **1.886e-66**. This is strong evidence the tested filters DAMAGE second-round progress in FOUR. Cap three and only-after-stall made **zero changes** in FOUR.

FIVE had **zero changed seat cards for ALL four interventions** across 1,000 actual champion second rows. Thus it cannot establish either success or failure of the underlying claimant-cap intuition in FIVE; it establishes that this policy's conjunctive eligibility gate is inert under actual H398 second-row choices in these cohorts. No assumption about all other possible FIVE policies follows.

SIX's cap-two duplicate arm changed 53 seat cards, rescued **25** progress flags, regressed **21** (exact two-sided p **0.658738**). Each 500-deal block improved locally by 1 and 3, but the signal is extremely weak. Cap-three duplicate changed 31 cards, rescue/regression **15/12** (p **0.701108**). Stall-only duplicate changed 14 cards, rescue/regression **8/4** (p **0.387695**), with blocks **-1 and +5**, failing precommitted two-positive-block criterion. Obsolete-only SIX changed just nine and regressed by five progress flags. None passes frozen advancement.

## Publicly irreparable rank exhaustion

| STANDARD | Champion | Cap two obsolete | Cap two duplicate | Cap three duplicate | Stall-only |
|---|---:|---:|---:|---:|---:|
| FOUR | 6 | 6 | 6 | 6 | 6 |
| FIVE | 59 | 59 | 59 | 59 | 59 |
| SIX | **333** | 333 | 335 | 336 | 333 |

H533's supposedly **safe duplicated future filler** increased SIX's publicly irreversible second-row necessary-rank deaths from 333 to 335 despite leaving another copy of its *own substituted rank* privately held. This is the counterintuitive mechanism formally resolved in new exact [H534 cascade-reversal theorem](H534_SAFE_FILLER_CASCADE_REVERSAL_THEOREM.md): target suppression can strand a *different* fully spent rank that other players would otherwise have counted.

Actual original SIX seed **20411460190** is a particularly clear independent prospective witness. First-row public play `(4,1,9,4,2,7)` reaches target 3. Champion second row `(6,3,4,5,10,1)` counts 3,4,5,6 to target **7**; cap-two duplicate substitutes seat 1's 3 with privately duplicated 5, yielding `(6,5,4,5,10,1)`, which stalls at **3** and makes **rank 4 irrecoverable** (three publicly expended copies). Source archive records both actual original trajectories; H534 supplies additional fully legal complete 30-card FIVE witnesses and a general proof.

## Verification, uncertainty, and decision

The [H533 original-source run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48879426580) has all seven source jobs passing, and [H535 frozen literal outcome archive](H535_CAPTURED_H533_ORIGINAL_SECOND_ROUNDS.json) independently passed all original flag validation. A [SECOND independently implemented full physical replay/tamper audit H536](https://github.com/udeudeude/solving-count-to-10/actions/runs/48879867306) has now passed **all seven jobs**, independently validating each of 90,000 archived binary outcome flags and successfully rejecting deliberate source-bit and provenance tampering. [H532 independent audit of prior H529](https://github.com/udeudeude/solving-count-to-10/actions/runs/48869487116) has already finished all seven jobs SUCCESS.

The attempted more selective adaptation of H528/H530 multi-rank coordination did not produce a credible new challenger to the full game. Proven claims, isolated second-row empirical outcomes, and full-game outcomes remain strictly separate. **Qualified full-game champions stay FOUR H384, FIVE H398, SIX H196; no virgin championship holdout was touched.** The three-player variant was not optimized. H534 cautions that even privately nonexhausting filler choices can destroy a teammate's cascade, suggesting that future protocols must coordinate **whole contiguous prefixes** and not merely minimize collisions on the current target.
