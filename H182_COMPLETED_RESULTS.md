# H182: coherent SIX rank-one thinning loses actual wins (2026-12-06)

[All three skeptical/original-engine jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47678836376). The independently seeded 300-deal cohorts were developmental, **not confirmatory holdouts**.

| SIX one-card STANDARD | 997600000 (+300) | 998600000 (+300) | Pooled / 600 |
| --- | ---: | ---: | ---: |
| H126 actual wins | 67 | 68 | **135 (22.50%)** |
| Thin opening, naive safe terminal | 19 | 17 | 36 (6.00%) |
| Thin opening, correctly conditioned Bayes | 73 | 54 | 127 (21.17%) |
| H126 physical feasible after opening | 133 | 117 | 250 |
| Thin opening physical feasible | 134 | 112 | 246 |

Coherent thinning **rescued 54 H126 losses, sacrificed 62 victories**: net **-8/600 (-1.333 percentage points)**, exact two-sided paired binomial p=**0.515913**. Signs reversed across cohorts (+6/-14). No promotion. Relative to naive terminal control, recalculating the complete *altered-policy* public posterior recovered **91 actual wins** on the identical deal samples (127 versus 36). Exact matched accounting: -8 wins = -4 feasible openings and -4 additional failures to convert feasible openings. H126 left 115 feasible-but-lost, thinning 119. Do not interpret identity as causal proof.

In the two cohorts, coherent posterior plans were tractable on 109+94 public prefixes, with 106+92 locally improved exact objectives; the rest were unavailable/capped. Trace audit, original one-card simultaneous play, true own-pair support, independent replay, public attributable history and 5 cards per SIX player passed. Positive rescue witnesses: 997600004, 998600012; negative witnesses: 997600014, 998600014. Source: [H182 policy](h182_selfconsistent_thinning_six.py), [preregistration](H182_COHERENT_SIX_PROTOCOL.md).

**Conclusion:** H181's weak +26/2400 physical-feasibility screen did not survive H182 end-to-end decentralized victories. Champions unchanged FOUR H154/FIVE H156/SIX H126; 11 historical independently confirmed promotions. Next mathematical H183 charter experiment investigates heterogeneous, rotating rank-one claimant assignments. No three-player study.
