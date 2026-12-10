# H441 completed: H438 exact expected-victory gain is only 0.382 in 600 original SIX games

2026-12-10. **All H440 and H441 focused source workflows PASS**: [H440 complete independent 600-deal original physical replay plus winner tamper checks](https://github.com/udeudeude/solving-count-to-10/actions/runs/48651273085) and [H441 independent exact mass-normalized public-prefix calibration](https://github.com/udeudeude/solving-count-to-10/actions/runs/48651441659).

## Frozen H441 question resolved

Before computing results, [H441's charter](H441_FROZEN_POSTERIOR_CALIBRATION.md) proposed two numerical alternatives: fewer or more than one **expected** extra victory among the already-spent 600 H438 original development deals. The algorithm reconstructed only H196's preagreed first three public one-card rows, and for each eligible state calculated the exact difference between H438 and H196 **weighted Bayesian winning mass divided by total compatible original physical posterior mass**. This is a mathematical *conditional expectation*, not a game winner observed with hidden hands revealed.

| SIX standard original block | Predicted extra wins | Actual difference, H438 - H196 | Strict improved states | Eligible posterior states |
|---|---:|---:|---:|---:|
| 20406560000 (300 games) | 0.212262025 | +2 (82 vs 80) | 28 | 96 |
| 20406561000 (300 games) | 0.169992788 | −2 (72 vs 74) | 26 | 91 |
| **600 total** | **0.382254813** | **0 (154 vs 154)** | **54** | **187** |

Expected population-equivalent improvement over these exact *observed public prefixes*: **0.063709 percentage points**. That predicts **less than half of one victory in 600 games**, not an observable 3- or 10-game improvement. H441-A (sub-one expected win) is quantitatively supported on its **fixed sample**, but does NOT establish a universal bound or replace the need for true independent original-game validation.

H440 independently rereplayed both policies on all 600 original deals and verified literal original winner bytes, first three public rows, and exact 5-round original physical legality. Exactly 18 game transcripts differed, classified across all 600 as **6 changed but both lost, 6 changed but both won, 3 rescues, and 3 regressions**. Twelve of 18 transcript differences were terminal-outcome neutral. Only six actual outcomes changed, cancelling perfectly.

The pairwise observed difference is 0.00 percentage points, exact two-sided matched probability 1.0, approximate 95% paired half-width 0.800834 percentage points. The strongest individual positive conditional public posterior gain was 3.821 percentage points on one prefix, but the **sum** is only 0.382255 expected extra victories across 600 physical deals. Huge exact integer winning-mass changes can normalize to very small probability improvements because the physical posterior has enormous mass.

## Research implication

H438's small original-game uplift was *predicted by the exact model itself*. There is **no evidence here of overfitting or flawed likelihood**, and the neutral finite paired sample does not falsify positive conditional expected-score dominance. The current constrained search makes marginal changes that matter to few actually held private types and leaves 400 of 587 non-early late positions on the same capped fallback. Further polishing of the existing six-player two-bit codebook should be deprioritized relative to enlarging exact posterior coverage, earlier communication-compatible decisions, and stronger safety-aware scheduling, subject to prospective original-game tests.

Both blocks and all H440 physical replays passed; results are reproducible from [source Python](h441_posterior_gain_calibration.py), [frozen charter](H441_FROZEN_POSTERIOR_CALIBRATION.md), [H440 original byte archive](H440_CAPTURED_H438_SOURCE_RECORDS.json), and [machine-readable per-block exact masses](H441_VERIFIED_CALIBRATION_SUMMARY.json). These are already consumed **development** seeds; championship holdouts untouched, all three champions FOUR H384/FIVE H398/SIX H196 unchanged. Historical seven-day pilot not revised.

Statistical distinctions: exact algebraic score dominance is a proof under an assumed correct original-deal likelihood; the 0.382 expected victories is a fixed-sample model prediction; 154/600 actual wins and matched p=1 are empirical; any population improvement requires new genuine games.
