# H439: terminal temporal-cut diversity predicts champion conversion, especially FIVE

December 10, 2026. New **retrospective** independent calculation of all 1,800 archived, original physically replayed H433 STANDARD games. Original source winner and full true-hand temporal-cut flags were already verified and tamper-audited in [H435](H435_COMPLETED_H433_H434_RESULTS.md). H439 recomputes the conversion contingency tables and *exact two-sided Fisher probabilities from scratch*, rather than trusting reported aggregations.

At each unchanged champion prefix with exactly two rows left, label whether the **actual secret remaining hands** admit precisely ONE winning first-row temporal cut, or MULTIPLE. Among such *physically recoverable* positions, the champion either converts to a win or loses. Early victories are excluded from the cut stratification. This is **forensic postgame information unavailable to any legal live player**.

| Players | Unique cut: champion wins / feasible | Multiple cuts: champion wins / feasible | Multiple minus unique success | Fisher exact two-sided p |
|---|---:|---:|---:|---:|
| FOUR | 35/48 (72.92%) | 257/308 (83.44%) | **+10.52 points** | 0.103596 |
| FIVE | 93/139 (66.91%) | 184/220 (83.64%) | **+16.73 points** | **0.00029622** |
| SIX | 28/59 (47.46%) | 110/190 (57.89%) | **+10.44 points** | 0.178567 |

For FIVE, both separate original 300-game cohorts have the same direction: seed20406350000 unique47/72 (65.28%) vs multiple84/104 (80.77%); seed20406351000 unique46/67 (68.66%) vs multiple100/116 (86.21%). Their separately calculated Fisher p values are approximately .02332 and .006957. Across three evaluated counts, the elementary Bonferroni-adjusted FIVE nominal p is .00088866.

**Interpretation, not causal claim:** when the exact physical endgame allows more winning public temporal boundaries, a fallible independent team protocol has more ways to succeed. Restrictive unique-cut positions correlate with poor conversion. The FIVE association is present in both original cohorts. But this analysis discovered the pattern *after viewing existing source data*: the small p is descriptive/exploratory, not a preregistered confirmatory test, and cut multiplicity is latent true-hand information, not publicly observable. The result is **not** grounds for changing champions or for using an omniscient cut in live play.

**Counterintuitive point:** H433 showed most recoverable SIX losses had *multiple* winning cuts. H439 shows, even conditional on physical feasibility, those multiple-cut states still lose at a high rate (80/190). Thus mere availability of redundant winning temporal schedules is not sufficient for communication-free coordination.

**Prospective falsifier:** Re-run the unique-vs-multiple association on fresh original-deck cohorts with exactly the same fixed H384/H398/H196 openings, without tuning the protocols to these prior results, and audit winner/cut masks independently. A useful legal predictor would have to estimate cut diversity using only public attributed play and one's own hand, not actual hidden opponents' pairs. Avoid fishing among public summaries after seeing those labels.

Reproducible [independent byte decoder and exact integer test](h439_cut_diversity_conversion.py) with [skeptical source tests](test_h439_cut_diversity_conversion.py). This preserves H438's independent playable SIX experiment unchanged. No new championship holdout consumption, no THREE work, no retroactive seven-day pilot regrading. Qualified champions FOUR H384, FIVE H398, SIX H196.


## Stratified all-count association (independent cross-check)

Combining FOUR/FIVE/SIX **without conflating their radically different baseline rates** using a player-count-stratified Mantel–Haenszel test gives a common unique-versus-multiple conversion odds ratio **0.500168**, chi-squared **16.8044**, two-sided asymptotic p **4.14363 × 10⁻⁵**. This uses the independently decoded original 1,800 winner/cut flags and the exact fixed-margin first two hypergeometric moments, without an external statistics dependency. The direction agrees in all three counts and both FIVE blocks. This provides a compact quantitative summary: a unique physical cut corresponds to approximately **half the odds** of converting a feasible endgame compared with having several cuts, conditional on player count.

This is **post hoc association** discovered from the H433 archive, not an ex ante test, causal intervention, or legal observable. No claim of improvement in actual champion wins or playable hidden-hand inference follows. [Source routine](h439_cut_diversity_conversion.py) and an independent expected-value/unit test reproduce the stratum-adjusted statistic.
