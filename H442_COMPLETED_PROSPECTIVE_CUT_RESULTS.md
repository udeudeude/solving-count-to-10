# H442 complete prospective 1,800-original-game FOUR/FIVE/SIX test of private cut diversity

2026-12-10. The hypothesis and cutoff were [frozen BEFORE new source game outcomes](H442_FROZEN_PROSPECTIVE_CUT_TEST.md). The [six new original 300-game source jobs and independent original replay checks PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48651798948). The full original champion winners, true postgame cut masks, and counters are captured in [H443 source archive](H443_CAPTURED_H442_ORIGINAL_RECORDS.json). H443 independent second-source replay and skeptical tamper check [submitted](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h443-independent-cut-audit.yml) and must not be called PASS before all its jobs complete.

## True original-deck champion outcomes

| Standard players | H384/H398/H196 actual wins | Unique-cut champion wins / feasible positions | Multiple-cut champion wins / feasible positions | Multiple minus unique | Exact two-sided Fisher p |
|---|---:|---:|---:|---:|---:|
| FOUR | 463/600 | 48/62 (77.42%) | 249/305 (81.64%) | +4.22 points | 0.4784 |
| FIVE | 348/600 | 121/161 (75.16%) | 178/209 (85.17%) | +10.01 points | **0.01685** |
| SIX | 145/600 | 22/43 (51.16%) | 117/205 (57.07%) | +5.91 points | 0.5027 |

**Prespecified FIVE confirmation decision: NOT CONFIRMED at corrected 5% level.** The direction was positive in both independent 300-game blocks, but the pooled exact p≈0.016848 is just **above** the frozen 0.0166667 familywise threshold (0.05/3). This is an informative near miss, not permission to change the threshold after seeing the data.

FIVE cohort A first 300: 61/72 unique vs 103/120 multiple; cohort B: 60/89 unique vs 75/89 multiple. H439's earlier retrospectively selected FIVE association was stronger (+16.73 points, p=.000296 on 600 earlier independent games); the genuinely prospective new FIVE difference was +10.01 points. Do not pool exploratory H439 into the primary H442 p as though prospectively analyzed.

The all-count stratified Mantel-Haenszel unique/multiple odds ratio is approximately **0.654**, secondary stratified test p approximately **0.0161**. This preserves the direction after separating different FOUR/FIVE/SIX baseline victory rates, but does not establish causal mechanism. The **true** number of winning temporal cuts is calculated from all private residual hands *after the game*: no live participant can observe it, so this is a measured hardness marker, **not** a playable instruction or strategy improvement.

## Failure geometry and where to go next

The hypothesis that a unique private temporal cut makes winner conversion less robust is directionally repeated in all three counts and in each FIVE block, but larger 600-game samples reveal less striking differences than the original post-hoc association. It remains a plausible structural vulnerability, especially FIVE, but *not confirmed* under the prespecified adjusted criterion. A better next model should identify public/own-hand **observable proxies** and test their calibration in new games, rather than pretending an omniscient counterfactual cut count is accessible or building a public fixed timetable (H434 decisively failed).

All trials use the original original 30-card three-copy deck, one active card per seat, public attributable simultaneous rounds, FOUR seven complete rows and two unplayed cards, FIVE six and SIX five; no three-player optimization or untouched championship holdout consumption. Qualified strategies FOUR H384, FIVE H398, SIX H196 remain unchanged. Mathematical exact postgame feasibility, empirical measured association, and prospective causal effects are separate claims.

## Independent archive verification protocol

[H443 arithmetic/cut-mask auditor](h443_independent_cut_archive_audit.py), [negative tamper tests](test_h443_independent_cut_archive_audit.py), [all literal 1800 original source records](H443_CAPTURED_H442_ORIGINAL_RECORDS.json). Audits every source winner flag, oracle/unique/multiple/early mask consistency, original sample identity, reported aggregate statistics, exact Fisher probability, stratified odds ratio and primary threshold, then independently replays all 1800 physical champion games and exhaustive final two-row true-hand cuts through a separate job matrix. The source H442 workflow is already green, but second-source H443 verification status must be inspected separately.
