# H146 completed: 3 in 3,000 FIVE openings exceed 5,000 compatible worlds

[All three original-source H146 skeptic and independently seeded census jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/47608742863), 2026-12-06 UTC. Independent counting from one-card FIVE public attributable histories; no private opposing-hand data used. Source-generated uniformly shuffled original 30-card three-copy decks; H141's actual precommitted LAST four-round opening. This is a **structural census**, not an unblinded endgame strategy comparison.

| Exclusive H141 four-round public-history category | 908500000 n=1500 | 909500000 n=1500 | Pooled n=3000 | Pooled rate |
|---|---:|---:|---:|---:|
| Success before four rounds | 28 | 29 | **57** | 1.90% |
| Success exactly after fourth round | 68 | 68 | **136** | 4.53% |
| Future rank publicly exhausted: already impossible | 495 | 558 | **1053** | **35.10%** |
| 1..1,000 compatible remaining-pair allocations | 822 | 741 | **1563** | 52.10% |
| 1,001..5,000 allocations | 87 | 101 | **188** | 6.27% |
| **5,001..10,000 allocations, true cap-overflow** | **0** | **3** | **3** | **0.10%** |
| >10,000 allocations | 0 | 0 | 0 | 0% |

Eligible positive-world cutoff prefixes: cohort A **909**, B **845**, pooled **1754/3000 (58.47%)**. Publicly impossible 1053/3000 is **351 times more frequent** than genuinely >5,000-world prefixes 3/3000. The two are entirely different failure mechanisms. The three overflow prefixes in cohort B disprove the conjecture that overflow is impossible; the earlier H145 0/320 was simply a small-sample non-detection.

Independent support-size distribution on eligible prefixes: A median **163**, p90 **946**, p99 **2830**, max **4075**. B median **186**, p90 **1146**, p99 **3646**, max **6872**. First verified cap-overflow witness **909500344**. The upper tail is real, but rare. All three jobs passed and source replay and H141 world-count cross-check succeeded on separately audited samples.

## Interpretation and research consequence

H141's reported 148 planner-skipped cutoffs in its original 400-game development sample were **not 148 cap overflows**. The skipped state also arises from a public mathematical impossibility certificate (all copies of a still-required rank already spent). The H146 data show that focusing on a higher world cap may help only around a tenth of a percentage point of deal prefixes, whereas early rank survival is a far larger problem.

**New counterintuitive mathematical consequence:** Because H141 cap 5,000 and cap 10,000 share EXACT same opening and both start from identical anonymous terminal prescriptions, increasing the cap cannot decrease *true conditional expected winning mass* on an eligible previously skipped prefix when the algorithm only accepts positive weighted improvements. Thus the cap increase is weakly superior **in exact original-deal expected probability** under correct posterior support, while it can still sacrifice individual physical wins. This is a conditional-expectation theorem from the code, not an empirically demonstrated 10,000-cap championship improvement. To establish strict inequality, measure actual >5,000 public prefixes' before/after mass, not just their existence.

The next targeted H147 experiment should identify all three over-cap prefixes, measure exact before/after conditional winning mass and actual paired H141-cap5 versus cap10 outcomes, and determine whether the extra computational work has any tangible benefit. Use these **known developmental census seeds as diagnostics only**, not as an independent holdout or source of a promotional significance claim. Source [H146 code](h146_public_world_census_five.py), [skeptical tests](test_h146_public_world_census_five.py), [frozen design](H146_WORLD_SUPPORT_FIVE_PROTOCOL.md). Confirmed champions remain FOUR H129 / FIVE H141 / SIX H126; nine previous independently confirmed strategy improvements.
