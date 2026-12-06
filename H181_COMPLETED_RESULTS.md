# H181: selective rank-one thinning gives tentative SIX feasibility gains (2026-12-06)

[All seven skeptical and original physical cohort jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47678652887). Frozen [protocol](H181_ANCHORED_CLAIM_PROTOCOL.md), [source](h181_champion_anchored_thinning_standard.py), [skeptical tests](test_h181_champion_anchored_thinning_standard.py); two independently seeded 1,200-deal cohorts for each of FOUR/FIVE/SIX, 7,200 NEW deals. Every actual opening uses only own hand and public attributable previous choices. The last two rounds are evaluated by an OMNISCIENT **offline feasibility auditor only**, not by acting players. Source-game trace replay, simultaneous legality, and FOUR's 8/8/7/7 hand sizes were tested.

## Physically winnable after the opening (out of 2,400 per count)

| Precommitted policy | FOUR | FIVE | SIX |
| --- | ---: | ---: | ---: |
| **Champions H154/H156/H126** | **1820 (75.83%)** | **1451 (60.46%)** | 986 (41.08%) |
| Thin 20%, discard own duplicate if possible | 1742 (72.58%) | 1359 (56.63%) | **1012 (42.17%)** |
| Thin 40%, duplicate collateral | 1657 (69.04%) | 1258 (52.42%) | 976 (40.67%) |
| Thin 20%, high-card collateral | 1738 (72.42%) | 1346 (56.08%) | 1005 (41.88%) |
| Thin 40%, high-card collateral | 1653 (68.88%) | 1239 (51.63%) | 969 (40.38%) |
| Boost 20% of champion nonclaims | 1722 (71.75%) | 1400 (58.33%) | 928 (38.67%) |

**The one promising development case: SIX thin20_spare.** Cohort A 993600000: baseline 483, changed 490 (57 rescues, 50 regressions); cohort B 994600000: baseline 503, changed 522 (71 rescues, 52 regressions). Pooled **+26/2400 = +1.083 percentage points of physical feasibility**, 128 paired rescues vs 102 regressions, exact two-sided paired p≈**0.09905** (unadjusted, exploratory, 5 candidates × 3 variants). Approximate 95% paired interval: **-0.15 to +2.32 points**. It is NOT statistically confirmed and NOT a win-rate improvement. SIX `thin20_high` also positive (+19/2400) but weak and derivative of the same hash decisions. FOUR and FIVE lose feasibility under every arm on both independently seeded cohorts, and should not advance.

**Counterintuitive mechanism:** merely *reducing* the frequency with which rank-one holders voluntarily play 1 can *increase* the chance of exactly ONE rank-one play under heavy collision. SIX original champion had first-round rank-one singleton **1077/2400 (44.875%)**; SIX thin20_spare produced **1138/2400 (47.417%)**, an increase of **61 games**. Both independent SIX cohorts increased singleton frequency (+42 and +19). Contrast FOUR: 1530→1266 and FIVE: 1398→1220, each decreasing sharply. The small SIX physical gain may reflect this crowding effect, but no causal link to eventual decentralized success has been established. The original champion can already encode subtle signaling, so changing its decisions may also destroy informational coordination in the endgame.

Negative SIX physical witness seeds for the promising arm: 993600029 and 994600008. Positive rescues: 993600002 and 994600023. They are not cherry-picked performance estimates, only reproducible counterexamples.

## Decision and next step

Leave proven champions **FOUR H154, FIVE H156, SIX H126**. **No H181 promotion.** Conduct a new fully self-consistent original-labeled-physical-deal SIX terminal posterior under the WHOLE first-round thinning rule; H126's old posterior is illegal after this alteration. Compare true end-to-end complete-game victories against H126 on fresh paired development deals, record feasible-but-unconverted positions, and only allocate untouched independent confirmation after a credible actual-win advantage. No THREE research this cycle.
