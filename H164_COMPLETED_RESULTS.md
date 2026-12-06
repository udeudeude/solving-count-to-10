# H164 complete: payoff-relevant SIX decision ambiguity (2026-12-06)

**All three skeptical and experimental jobs PASSED:** [H164 source and paired physical run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47633468581). Includes 22 skeptical/original-engine tests and TWO fresh independently seeded 120-deal original physical SIX STANDARD cohorts. Preregistered before outcomes: [protocol](H164_PAYOFF_INFORMATION_PROTOCOL.md). [Exact code](h164_payoff_information_six.py), [tests](test_h164_payoff_information_six.py), [mathematical identity and counterexample](H164_PAYOFF_INFORMATION_IDENTITY.md).

## Exact identity, stronger than undirected entropy

After three public rounds, a six-player seat holds two unplayed cards. Hold its other five teammates' already committed public-contingent fourth-round choices fixed. Among all posterior-compatible ORIGINAL labeled physical deals sharing that seat's own pair, let A be the weighted count of hypothetical worlds in which ONLY playing its first card wins the remaining two rounds, and B in which ONLY the other card wins. Even the best own-hand-plus-public choice loses min(A,B) weighted victories relative to an illegal seat seeing the entire residual deal. This is the **exact one-seat payoff-relevant information tax**; it is a hypothetical counterfactual, not an admissible communication mechanism. Independently enumerate all compatible initial 30-card deal masses using 6**10 divided by the product of all initial seat-rank count factorials. The new auditor verified the existing H122/H155 planner's exact world mass AND weighted current victory score on every measured public prefix.

The taxpayer may have high Shannon uncertainty but zero tax if every opponent configuration agrees on the better action. Conversely, even one bit of entropy can produce nonzero tax if the two possibilities demand contradictory choices. An explicit rigorous toy counterexample is included in the linked identity.

## Preregistered original physical cohorts

| Cohort (120 identical deals for both strategies) | H126 victories | H155 victories | H126 / H155 exact physical feasible | H126 / H155 publicly fatal | Joint feasible and measurable |
| --- | ---: | ---: | ---: | ---: | ---: |
| 955600000..955600119 | 37 | 38 | 53 / 56 | 67 / 64 | 37 |
| 956600000..956600119 | 22 | 23 | 49 / 44 | 71 / 76 | 33 |
| **Combined 240** | **59** | **61** | **102 / 100** | **138 / 140** | **70** |

These 240 DEVELOPMENT deals do not supersede H158's frozen independent 4,000-deal outcome: H126 904 versus H155 873, paired p=0.2855. The H164 2-game observed margin is noisy and NOT a promotion.

Public-posterior states across all 240 deals: H126 measured 78, over 10,000 world cap 21, publicly fatal 138, won by cutoff 3; H155 measured 83, over cap 13, publicly fatal 140, won by cutoff 4. For this sample all jointly measurable states happened to be jointly physically feasible. That is a cohort observation, not a theorem of feasibility.

## Exact-public measurement, sampled by independently shuffled deals

Each paired difference is H155 minus H126 on the same physical deal, restricted to the **70 jointly physically feasible, under-cap measured positions**. The conditional probabilities at a given public record are exact; only their average over deal samples has sampling uncertainty.

| Diagnostic | Cohort A, n37 | Cohort B, n33 | Pooled n70, approximate paired 95% interval |
| --- | ---: | ---: | ---: |
| Mean opposing-hand Shannon entropy, bits | -0.4614 | -0.4490 | **-0.4556 ± 0.1997 bits** |
| Probability that switching one seat's card changes victory, percentage points | +1.7816 | +3.0859 | **+2.3965 ± 1.7970 points** |
| **Payoff-relevant information tax**, percentage points | +0.0824 | -0.3091 | **-0.1021 ± 0.4174 points** |
| Regret of frozen table versus a new local Bayesian best response, percentage points | +0.0888 | -0.0091 | **+0.0426 ± 0.0338 points** |
| Current plan's own conditional expected victory, percentage points | +1.6150 | +1.8555 | **+1.7284 ± 2.1337 points** |

Mean entropy is lower under H155, replicating H163 on genuinely new physical deals. **Yet H155 makes a seat's choice pivotal MORE often.** Crucially that does NOT translate into reliably more contradictory pivotal configurations: its *payoff-relevant information tax* is experimentally indistinguishable from H126's. Thus the preregistered hypothesis H164a (more consequential information conflicts after reducing entropy) is **not supported**, although greater pivotality is an exploratory finding. The H164b possibility of lower tax is also unconfirmed. The measured third-round local-best-response regret is small for both policies. These multiple exploratory metrics should not be treated as independent confirmatory tests; in particular, the positive pivotality interval is not a pre-registered victory result.

Pooled paired signs: information tax higher/lower/equal in 30/32/8 deals; entropy higher/lower/equal in 6/38/26; pivotality higher/lower/equal in 47/20/3. Actual opposing hands are accessed only by the OFFLINE feasibility/observation auditor. They are never fed to a live player's decision or the public planner. Every actual victory was replayed against the original source game on audited seeds, all move transcripts retain attributable simultaneous one-card plays, and the general 4/5/6 STANDARD engine tests checked FOUR's unequal 8/8/7/7 deal.

Witnesses: first positively taxed H155 difference 955600002 (A) and 956600001 (B); first negatively taxed differences 955600007 (A) and 956600022 (B). The complete per-cohort integer masses, statuses and sample quantities remain in the passing workflow logs.

## Interpretation, uncertainty, and next hypothesis

H163's "H155 made private hands harder to infer" explanation remains falsified. H164 further shows **pivotal choices and irreducible opposing-hand conflict are different**: new opening conventions can alter how often another play matters without changing the value of learning the other hands enough to explain an observed overall win deficit. Differences in physical rank geometry and multi-seat coordination remain viable competing explanations, but are not established causally.

**Next unorthodox test (H165 proposal):** optimize simultaneous TWO-seat changes to public private-pair codebooks, rather than repeatedly applying a single-seat best response. A Bayesian team can be trapped in a joint-action basin even if no individual player's hypothetical action has meaningful regret. Exhaustively evaluate a suitably bounded subset of two-seat paired flips under the correct original-deal posterior, first on SIX and with small FOUR/FIVE mathematical sanity controls. Compare exact conditional expected gains and then full legal original-game victories on development seeds; only an independently frozen holdout can promote a strategy. Do not use information-tax oracle in live decisions.

**Champions unchanged:** FOUR H154, FIVE H156, SIX H126. Eleven independently confirmed historical improvements in the seven-day pilot. H164 adds a new exact cross-disciplinary measurement and a verified non-promotion result; it does not count as a twelfth win-rate improvement.
