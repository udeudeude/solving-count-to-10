# H204 completed: a simple highest-public-card rule is informative, but not enough

**2026-12-06. All FOUR corrected dedicated GitHub jobs PASS**:
[passing original-engine verification, FIVE/SIX independent blind cohorts, FOUR unequal-hand controls](https://github.com/udeudeude/solving-count-to-10/actions/runs/47728797499).
[Pre-outcome frozen method and seeds](H204_PUBLIC_ORDER_PROTOCOL.md);
[legally playable code](h204_public_order_standard.py);
[skeptical tests](test_h204_public_order_standard.py).
A preliminary run's three experimental jobs passed, but its independent job failed on a mistaken comparison of a Python set to a tuple. The assertion type was fixed *without changing policies, original experimental code, seeded cohorts, or outcomes*, and the entire replacement four-job run passed. No exploratory result was dropped.

## A human-readable rank-one clue

Under the frozen H186 private-multiplicity first-round rule, if *nobody* claims rank one, three of the four noncharter seats possess it. The outside-charter player who publicly discarded the **highest-numbered collateral card** is significantly more likely to possess rank one than a predesignated player. Tie-break by smallest seat. The *lowest*-numbered discard is a deliberately adverse comparison.

On TWO genuinely new, disjoint 40,000-deal validation cohorts for each primary count, with no reuse of H203's training or test seeds:

| ZERO-CLAIM initial public deals | Fixed seat H202 | Highest visible discard H204 | Lowest discard negative control | H203 trained public classifier |
| --- | ---: | ---: | ---: | ---: |
| FIVE: 17,015 eligible out of 80,000 | 12,678 (74.51%) | **14,275 (83.90%)** | 11,403 (67.02%) | **15,009 (88.21%)** |
| SIX: 9,753 eligible out of 80,000 | 7,357 (75.43%) | **8,264 (84.73%)** | 5,562 (57.03%) | **9,042 (92.71%)** |

Highest vs fixed differences: FIVE **4,052 paired rescues / 2,455 regressions**, exact two-sided p≈**5.33×10^-88**; SIX **2,091 rescues / 1,184 regressions**, p≈**3.62×10^-57**. Both independent 40,000-deal blocks had the same direction. Highest ranks recover about **68.5% of H203's extra successes in FIVE** and **53.8% in SIX** (beyond fixed). Learned ranking STILL outperformed simple highest rank, FIVE **15,009 versus 14,275**, SIX **9,042 versus 8,264** (paired p≈4.20×10^-58 and 1.17×10^-69, respectively). Hence human simplicity does not match the full public Bayesian information.

These are first-round **owner-identification successes** conditional on an initial rank-one stall. They are NOT complete-game wins.

## Independent physically possible two-round endings

Two further distinct 1,000-deal original 30-card physical cohorts per FOUR/FIVE/SIX compared complete opening public histories, after which an omniscient external oracle assessed whether the final two rounds still *could* count all ten. That oracle NEVER tells a live policy which card to play. Source engine, independent replay, simultaneous one-card per active player, and FOUR 8/8/7/7 unequal hands passed.

| STANDARD variant, 2,000 physical deals | Current champion opening | H186 rotating | H202 fixed | H204 highest | H204 lowest | H203 trained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| FOUR | **1,562** | 1,562 | 1,562 | 1,562 | 1,562 | 1,562 |
| FIVE | **1,262** | 1,262 | 1,262 | 1,260 | 1,237 | **1,269** |
| SIX | 818 | 926 | 923 | 928 | 913 | **937** |

**SIX high vs fixed**: +5/2,000 physically feasible positions, 25 rescues/20 losses, exact p≈0.551 (inconclusive). SIX trained vs fixed +14/2,000, 26 rescues/12 losses, p≈0.0336 (exploratory; multiple arms). **FIVE high vs fixed** −2/2,000, 62 rescues/64 losses, p≈0.929. The actively adverse low-card rule cost FIVE 25 physically possible endings vs fixed, 23 rescues/48 losses, nominal p≈0.0041, a useful warning against naive use of wrong-way signals.

The early-rank metric again diverges sharply: on the 2,000 SIX physical deals, advancement beyond one by round two was fixed **1,938**, highest **1,963**, trained **1,982**. On FIVE deals fixed **1,902**, highest **1,941**, trained **1,958**. That advancement did *not* establish a proportional physical advantage, much less actual victories. The H196 SIX champion remains superior in independent decentralized actual-win holdouts even though its opening admits a lower omniscient feasible ceiling than these altered openings. The champion's original-deal endgame posterior must NEVER be reused with an incompatible H204 opening.

**Witnesses** (first new block): FIVE highest physical rescue 1163500033 / loss 1163500039; SIX highest rescue 1163600008 / loss 1163600168; SIX high correctly infers rank-one where H202 missed 1161600045, incorrectly changes the claimant 1161600043. Both signs exist, preserving skeptical negative cases.

## Proof / observation / hypothesis ledger

- **Exact combinatorial fact (inherited, independently audited):** zero H186 first-round rank-one claims means three distinct one-holders among four noncharter seats. A failed designated round-two attempt identifies the unique empty seat; select another by round three.
- **Blind empirical result:** highest discarded rank is an informative one-bit-ish public cue, well above an unconditioned 75% choice. Lowest is misleading. The trained H203 table extracts still more information from seat/rank interactions.
- **Physical opening experiment:** no decisive full-ending improvement for highest, and no champion-grade actual win evidence for any new rule. FOUR has no missing noncharter seat in the zero case, so all these decisions are identical.
- **H204-A:** substantially supported, but highest recovers only 54–69% of the learned gain. **H204-B:** supported, lowest strongly hurts identification. **H204-C:** no clear physical-ceiling benefit; FOUR unchanged, FIVE slightly negative and SIX slightly positive. **H204-D:** confirmed, speed and physical outcomes separate.
- **Next:** before investing in expensive fully coherent original-deal Bayesian terminal adaptation, use counterfactual paired physical outcome investigation of H203/H204: which future ranks do newly selected early claimants destroy? A resource-preserving public-card criterion may be better than maximizing rank-one success alone. Independently test actual games with the whole changed opening's proper posterior only after that.

**No new champion.** FOUR H189, FIVE H188, SIX H196. Fourteen historical independently confirmed improvements in original complete games. All H204 research directed at FOUR/FIVE/SIX STANDARD, ZERO THREE-player work.


## Cross-experiment replication of H203's unchanged learned classifier (exploratory pooled calculation)

The H204 experiment's FIVE and SIX physical cohorts were **new independent seeds**, frozen after observing H203's initial 2,000-deal feasibility findings, with the *same unchanged predeal H203 classifier* and frozen H202 fixed baseline. Thus H204 provides a prospective **replication** of H203's resource-preservation result, not just a new human-heuristic evaluation:

| Counts, same H203 learned/fixed policy pair | H203 initial two cohorts (2,000) | H204 follow-up two cohorts (2,000) | All four disjoint cohorts (4,000) |
| --- | ---: | ---: | ---: |
| FIVE H202 fixed feasible | 1,295 | 1,262 | 2,557 |
| FIVE H203 trained feasible | 1,287 | 1,269 | 2,556 (−1) |
| SIX H202 fixed feasible | 986 | 923 | 1,909 |
| SIX H203 trained feasible | 1,003 | 937 | **1,940 (+31)** |

For SIX, original H203 paired differences **30 rescued / 13 regressed** and fresh H204 comparison **26 rescued / 12 regressed**. Pooled **56 rescued / 25 regressed**, **+31/4,000 = +0.775 percentage points**; recalculated two-sided exact paired-binomial p≈**0.0007521261**. Both separately seeded H203 and H204 2,000-deal summaries favored the same fixed classifier, with all four individual 1,000-deal block differences positive. For FIVE, H203 **58/66** and H204 **64/57**, pooled **122/123**, p=1.0. FOUR identical by construction in both experiments.

This pooled combination was calculated AFTER inspecting both frozen experiments, so its p value is descriptive and exploratory rather than a separately preregistered pooled confirmation threshold. The outcome is *physically possible terminal positions* measured by an offline omniscient oracle, **not decentralized actual game victories**. A new H203-compatible conditional original-deal Bayesian terminal and untouched actual complete-game holdouts remain necessary for any champion promotion. H196 remains SIX's genuine game-win champion.
