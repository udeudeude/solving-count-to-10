# H165 completed development: SIX public two-seat joint codebook update (2026-12-06)

**All three H165 jobs PASSED**, including skeptical/one-card original physical tests and two independently seeded 150-original-deal development cohorts: [GitHub Actions 47638625938](https://github.com/udeudeude/solving-count-to-10/actions/runs/47638625938). This experiment is DEVELOPMENTAL. Nothing here authorizes changing H126 as the SIX independently confirmed champion. FOUR H154 and FIVE H156 are unchanged; THREE's two-card game was not optimized.

## Actual full-game paired results

| SIX STANDARD 150-deal cohort | Frozen H126 wins | H165 wins | Rescues | Regressions |
|---|---:|---:|---:|---:|
| Seed 961600000 | 29 | **31** | 3 | 1 |
| Seed 962600000 | 37 | **39** | 3 | 1 |
| **Pooled 300** | **66 (22.00%)** | **70 (23.33%)** | **6** | **2** |

Observed net +4 of 300, **+1.333 percentage points**. Approximate paired 95% halfwidth **1.845 percentage points**; exact two-sided paired sign/binomial p = **0.2890625**. The two blocks agree on direction but the sample is much too small and selective to establish any true win-rate improvement. Both regressions are real original-deal losses, not mistakes hidden by a conditional expected-value proof. Early rescue/regression witnesses: 961600002/961600107 and 962600042/962600123.

## Exact conditional-decision evidence

Each run independently reconstructed the exact ORIGINAL labeled-thirty-card posterior from the public six-seat opening and verified its total physical likelihood and H126 conditional winning score exactly. It then evaluated every legal two-seat private-pair table-entry joint flip. Algebraic interactions were independently checked by recomputing the exact entire posterior payoff.

| Measurement after unchanged opening | Cohort A | Cohort B | Combined |
|---|---:|---:|---:|
| Eligible measured public histories | 51 | 51 | **102** |
| Histories with strictly positive public conditional joint gain | 26 | 25 | **51** |
| Full single-information-set local traps escaped | 16 | 16 | **32** |
| Public states with a strict pair even though those two individual gains are nonpositive | 20 | 21 | **41** |
| Mean exact gain among measured histories | 0.337883 points | 0.266705 points | **0.302294 points** |
| Skipped states (dead or computationally over cap) | 97 | 95 | **192** |

The other SIX positions were won before the terminal cut (2 in A, 4 in B). The 51/102 conditional-improvement frequency **does not mean 51 observed games were rescued**. The mean mathematical gain across all 300 deals, counting no-change and skipped positions as zero, is **0.10278 percentage points**. It is a conditioned expectation over H126's original-deal distribution in the observed public histories, not an unconditionally proven population win gain or an empirical win estimate.

This is a first concrete, verified answer to H164's team-coordination hypothesis: **reachable H126 opening histories can exhibit genuine joint codebook deviations even when NO single private-pair table entry has a profitable unilateral deviation**. All 32 full-trap detections were on actual dealt public histories, although each trap's mathematical payoff is posterior-weighted across hypothetical private deals. Individual physical hands are never shown to the public planner.

## Limitations and next decision

The observed +1.33-point sample difference (p 0.289) is not independent confirmation. The mathematically measured mean improvement is small, suggesting any long-run gain could be around a tenth of a percentage point, so large promotion holdouts may be poor research-resource allocation compared with better SIX openings or multi-round coordination. H165 currently makes exactly ONE best joint flip; investigate targeted extended multi-pair escape and new opening protocols as alternatives, but never retune on previous H158 independent holdout. Do not promote H165 without a separately frozen untouched independent holdout with meaningful power.

**Proof versus observation:** The interaction identity and per-public exact score nonregression are mathematical, with finite exhaustiveness and independent score verification. The number of reachable posterior traps and physical results are empirical on fresh seeds. The H166 full-game construction proves game-wide two-seat complementarity for all 4/5/6, but not champion-policy reachability for FOUR/FIVE.

[Implementation](h165_joint_codebook_six.py) · [Skeptical tests](test_h165_joint_codebook_six.py) · [Frozen design](H165_JOINT_CODEBOOK_PROTOCOL.md) · [Independent complete logs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47638625938).


### Holdout power and research triage

Using the eight discordant pairs among 300 developmental deals as a rough disagreement-rate estimate (8/300) and the +0.10278-point average conditional effect as an illustrative long-run effect size, a two-sided 5% paired normal approximation needs **roughly 198,000 original deals** for 80% power; if the true effect is +0.30 points, roughly **23,200** are needed. These are *scenario-dependent*, extremely uncertain planning calculations, not evidence about the true effect. Consequently an immediate small promotional holdout would be predictably inconclusive if the conditional estimate is representative. Allocate experimental resources preferentially to higher-leverage FOUR/FIVE/SIX candidate changes while keeping this tested H165 joint escape available as a mathematically valid component.

The independent [H166 FOUR/FIVE/SIX original-physical verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/47638963495) has now PASSED, with no game-rule anomalies.
