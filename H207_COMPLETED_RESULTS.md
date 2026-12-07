# H207 completed: SIX public-collateral challengers FAIL their preregistered confirmation gate

**Result inspected 2026-12-06, after all three original H207 jobs completed successfully.** [Frozen preregistration](H207_SIX_CONFIRMATORY_PROTOCOL.md) | [All three jobs PASS, original source](https://github.com/udeudeude/solving-count-to-10/actions/runs/47736657282). The scripts ran on the committed independent seeds, not H205's developmental deals. This report reports unfavorable evidence even though the first cohort looked compelling.

## Actual decentralized one-card SIX victories

| Preregistered independently seeded cohort | Frozen H196 | H205 coherent trained public collateral | H205 coherent highest-public-rank |
|---|---:|---:|---:|
| A, seeds 1225600000..1225601999, 2,000 games | 444 | 510 | 505 |
| B, seeds 1226600000..1226601999, 2,000 games | 476 | 469 | 465 |
| Pooled, 4,000 matched original 30-card deals | **920 (23.00%)** | **979 (24.475%)** | **970 (24.25%)** |

Paired discordances **against H196**:
- **Trained:** A rescues238, regressions172, difference+66 (+3.30 percentage points), exact p=0.00129879; B rescues216, regressions223, difference **-7** (-0.35 points), exact p=0.77463741. Pooled rescues454, regressions395, difference+59 (+1.475 points), independent exact paired p=**0.04646612**; approximate matched-normal 95% interval **+0.048 to +2.902 points**.
- **Highest:** A rescues237, regressions176, difference+61 (+3.05 points), exact p=0.00310609; B rescues211, regressions222, difference **-11** (-0.55 points), exact p=0.63087340. Pooled rescues448, regressions398, difference+50 (+1.25 points), independent exact paired p=**0.09199631**; approximate matched-normal 95% interval **-0.175 to +2.675 points**.

**PROMOTION DECISION: neither.** Both candidates violated the *preregistered strict positive gain in EACH n2000 cohort* condition, and neither achieved the *family-corrected pooled two-sided exact p < 0.005* condition. Pooled unadjusted p=.046 for trained is **not** a successful confirmation. FOUR H189, FIVE H188, SIX H196 remain the independently confirmed champions; no fifteenth promotion.

## Independent skepticism and reproducibility

The independent mathematical recalculation used the discordant pair counts from both full GitHub jobs and a separately implemented binomial test. The total rates use actual decentralized wins, **not** physical omniscient openings or early-claim accuracy. No opponent-private information enters the live policies; original-game 1-card FOUR (8/8/7/7), FIVE (6 each), SIX (5 each), physical deck, public attribution, full replay, and no discussion are verified by the skeptical job **10 tests PASS**. Latest full repository-wide suite also [PASS on H207 handoff head](https://github.com/udeudeude/solving-count-to-10/actions/runs/47736689010).

Public changed-opening incidence barely moved between cohorts: trained vs H196 1,334/2,000 in A and 1,343/2,000 in B; highest vs trained 149 and 138. Yet the measured paired gains reversed sign. Post-hoc 2×2 Fisher exact tests for the *rescue-to-regression ratios differing by cohort* give **p≈0.01086 trained / 0.01311 highest**. These are exploratory heterogeneity diagnostics, not proof of real nonstationarity; seeds are nominally independent and a fixed policy's underlying expected performance should be the same in both cohorts. The diagnostics argue for broad independent replication instead of champion promotion from a single favorable block.

Failure witness seeds (full original test script replay):
- A: trained/highest rescue H196 1225600006; trained/highest lose to H196 1225600011.
- B: trained/highest lose to H196 1226600007; trained/highest rescue H196 1226600014.

## Hypothesis ledger and handoff

1. **H207-A:** simpler highest-card can outperform trained complete-game victories. NOT SUPPORTED in these 4,000 deals: trained979, highest970; this difference lacks its own paired discordance test, so no head-to-head claim of superiority.
2. **H207-B:** correct altered-opening Bayesian terminal improves on H196 on fresh independent SIX games. MIXED. Strong first cohort, reversed second; preregistered gate FAILED.
3. **H207-C:** skipped exact-support prefixes dominate. NOT MEASURED by H207; do not assert.
4. **H207-D:** apparent 2–3 percentage point developmental gains can fail prospective replication. SUPPORTED as a warning about model-selection/finite-sample variability, not as proof the true expected effect is zero.
5. **H208 candidate:** blend the learned log-likelihood of public collateral with a precommitted rank-based resource signal; test altered opening **only with its own exact original-deal posterior**, on fresh seeds; evaluate complete-game victories and protect against the H207 sign reversal. This is speculative, not a champion.

**Seven-day pilot assessment:** genuine completed-game discoveries (H190 FOUR/FIVE and H198 SIX) and useful negative validation (H207), not success measured by number of jobs or compliance. No perfect strategy proved; reserve substantial work for FOUR/FIVE/SIX and none for THREE this cycle.
