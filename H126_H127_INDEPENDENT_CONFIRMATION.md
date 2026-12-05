# H126/H127: Two independently confirmed corrected-posterior STANDARD champions

**2026-12-05.** Both previously frozen untouched experiments completed successfully: [H123 SIX](https://github.com/udeudeude/solving-count-to-10/actions/runs/47565912098) and [H125 FIVE](https://github.com/udeudeude/solving-count-to-10/actions/runs/47566437045). The mathematical analysis predates the held-out deals: [H122](H122_PHYSICAL_POSTERIOR_SIX.md) and [H124](H124_CORRECT_FIVE_THEOREM.md).

| STANDARD variant | Independent cohort | Old wins | Corrected wins | Rescues | Regressions |
|---|---|---:|---:|---:|---:|
| SIX H116 vs corrected cap10,000 | 990600000, n2000 | 404 | 436 | 78 | 46 |
| SIX | 991600000, n2000 | 399 | 429 | 69 | 39 |
| **SIX pooled** | **n4000** | **803 (20.075%)** | **865 (21.625%)** | **147** | **85** |
| FIVE H75 vs corrected two-pass | 998500000, n3000 | 1186 | 1216 | 78 | 48 |
| FIVE | 999500000, n3000 | 1193 | 1210 | 76 | 59 |
| **FIVE pooled** | **n6000** | **2379 (39.650%)** | **2426 (40.433%)** | **154** | **107** |

**SIX:** +1.550 percentage points, approximate paired 95% confidence interval +0.805 to +2.295; exact two-sided sign test on discordant pairs p=0.0000564836. Both cohorts separately p≈0.005. SIX historical incorrectly weighted planner: 835/4000, vs 803 for H116; corrected vs legacy 121 rescues/91 regressions, +0.75 points, unadjusted p≈0.0461. That head-to-head result is comparatively weak in a three-arm study.

**FIVE:** +0.7833 percentage points, paired approximate 95% interval +0.256 to +1.311; exact two-sided paired p=0.00431914. Cohort A p=0.00950, cohort B individually p=0.1683; the second cohort was positive but not separately persuasive.

**Skeptic checks:** H123 38 original-game, physical-support, privacy, weighted-plan and holdout tests passed; H125 34 passed. Both independent physical cohorts replayed changed traces with original game engine, checking one publicly attributable card per active player, each card in the actor's own hand. SIX has 5 cards each, FIVE 6 each, and FOUR unchanged unequal 8/8/7/7.

**Mechanism and limits:** The earlier residual-deck probability assignment falsely assumed earlier rank-dependent card choices did not select for different initial physical hands. The correct weight for a compatible hypothetical initial allocation is proportional to the product over numbers of 3! divided by the product over players of their *original* count factorials of that number. The opening is fixed and public conditional team-coordinate optimization cannot reduce its exact expected winning mass under true initial-deal sampling; this is not a pointwise no-regression theorem. The empirical regressions prove that distinction. There is no universal solution.

**Preserved historical controls:** `pre_h127_five()` is old H75, while `champion_standard(5)` is `CorrectedChampionFive(2)`; `pre_h126_six()` is old H116, while `champion_standard(6)` is `CorrectedTeamSix(10000,False,2)`. SIX `exact_public_team_plan_six(reference_id="h116")` and old experiment runners explicitly freeze original controls. FOUR remains H110. Evidence witnesses: SIX rescue seed 990600083 and regression 990600064; FIVE rescue 998500022 and regression 998500140.

## Unorthodox hypotheses ledger

1. **Supported by two independent experiments:** Fixing statistical weights can improve play without conveying any new information. The gain comes from choosing better publicly coordinated actions, not changing what players observe.
2. **Supported by older historical comparisons:** A wrong probability model can produce a surprisingly effective strategy; knowing the actual odds improves expected optimization, but not necessarily each individual game.
3. **Reproducibility invariant:** A moving champion registry must not silently redefine a historical experiment's reference policy or candidate-world support.
4. **Untested:** Correcting rank-dependent selection bias in FOUR's owner-rotation and private-monopoly inference may uncover better earlier moves.
5. **Untested:** Jointly optimizing SIX's public early actions and its exact last-round continuation may yield substantially larger gains without costly explicit signaling.

Next development runs must use completely new seeds and keep FOUR/FIVE/SIX STANDARD primary. Never reselect a candidate on these H123/H125 holdout deals. Seven-day pilot total: **seven** independently confirmed incremental improvements, no solved universal strategy.
