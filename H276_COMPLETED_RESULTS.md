# H276 completed: SIX shifted adjacent, actual original-deck results

Completed 8 December 2026. [Frozen pre-outcome charter](H276_FROZEN_SHIFTED_SIX.md) · [full reproducible code](h276_shifted_six.py) · [three successful independent jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/48070139415) · [raw cohort results](H276_RAW_COHORTS.json).

## Real game evidence

Two independently seeded, preregistered, 600-game blocks compared H196 to H276 on identical original **30-card decks**, one card per active player per round, all plays publicly attributable, with independent physical replay for both policies. No source or seeds changed after observation.

| SIX STANDARD seeds | H196 wins | H276 wins | Rescues | Regressions | Exact paired p |
|---|---:|---:|---:|---:|---:|
| 1971600000..1971600599 | 145 | 143 | 15 | 17 | 0.8600501 |
| 1972600000..1972600599 | 144 | 148 | 18 | 14 | 0.5966149 |
| **Combined, 1,200 games** | **289** | **291** | **33** | **31** | **0.9006532** |

The frozen development promotion gate **fails**: first block negative, pooled paired p far above .01. No holdout was run and **SIX champion stays H196**.

The H276 third-round public trigger occurred 155 and 131 times; 95 and 84 actual histories changed. Post-game only, two authorized target claims plus the private double-copy exception gave unique target claim in 102+89=191 cases, collision 12+11=23, and silence 41+31=72 (286 total). These **local physical labels are not entire-game victories**. Concrete regression seeds 1971600020 and 1972600106; rescues 1971600058 and 1972600020. These are DEVELOPMENT witnesses and cannot be reused as new holdout evidence.

Skeptical checks: [15 engine, algebra, changed-belief and physical tests passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/48070139415); all two full paired original-game jobs passed independent physical replay. [H277 exhaustive arithmetic workflow also passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/48071193739).

**Interpretation:** H273's favorable shifted-pair local collision geometry did not reliably improve actual SIX victories. The 33 rescues and 31 regressions suggest changed later-card resources and changed Bayesian endgame decisions offset local advantages. Do not further tune on these development seeds. The next fundamental question is how much of H196's original-deck defeat rate remains physically winnable by an omniscient retrospective schedule, which would measure the coordination/information gap rather than optimize another one-round proxy.
