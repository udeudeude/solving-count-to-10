# H144: Frozen H142 independent confirmation and FIVE H141 promotion

2026-12-06 UTC. [H142's three independent source-audited jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47603323181), including independent original-source tests and physical replay. [Prospective H142 protocol](H142_FROZEN_FIVE_HOLDOUT.md) was frozen before results, following developmental candidate selection on 400 separate deals.

| FIVE original-deal paired cohort | Frozen H127 wins | H141 wins | Rescues | Regressions | Change | Exact paired p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 901500000, n=2000 | 781 | 842 | 286 | 225 | +3.050 percentage points | 0.007886917932 |
| 902500000, n=2000 | 797 | 897 | 316 | 216 | +5.000 percentage points | 0.000016769809 |
| **Combined n=4000** | **1578 (39.450%)** | **1739 (43.475%)** | **602** | **441** | **+4.025 percentage points** | **0.000000691809619** |

The pooled exact two-sided discordant-pair binomial test uses 1,043 discordant original physical deals and 602 rescues. Approximate paired 95% halfwidth 1.578 percentage points. These are sampling estimates, NOT pointwise safety claims: 441 genuine previous victories become defeats. Both untouched cohorts independently favor H141 and pooled p passes the preregistered 0.01 criterion.

## Rules and reproducibility

Original 30-card uniform physical shuffle with three copies of each rank 1..10, FIVE six-card hands, one simultaneous card per active seat per round, all past plays publicly attributable, no post-deal discussion and no access to opponents' unplayed cards. Frozen H127 control: CorrectedChampionFive(2), now named pre_h141_five(). Challenger H141TrueOpeningFive("last",5000,2) saves publicly endangered ranks during its opening and reweights hypothetical remaining-pair worlds using the likelihood of that exact changed opening; worlds are built solely from public history and each player's private pair. Each seat independently computes the same public contingent table. States exceeding 5,000 compatible worlds use a preagreed anonymous fallback. Independent physical source replay checked all changed traces in both cohorts.

First rescue/regression witnesses A 901500000 / 901500008, B 902500002 / 902500006. Source [H142 paired audit](h142_independent_five.py), [skeptical tests](test_h142_independent_five.py), [Actions logs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47603323181).

**PROMOTED** champion_standard(5) to H141, retained H127 as immutable pre_h141_five(), and changed the original H141/H142 research harnesses to keep referring to the frozen control after promotion. FOUR H129 and SIX H126 remain unchanged. Pilot now contains NINE independently confirmed incremental improvements.

## H143 SIX: a negative developmental counterexample to direct transfer

[Five H143 jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47603371965). Two disjoint 140-deal SIX ORIGINAL one-card development cohorts produced H126 27+28=55/280, LAST-with-self-consistent-posterior 25+28=53/280 (23 rescues,25 regressions), and UNTOUCHED-with-alternate-posterior 29+24=53/280 (18 rescues,20 regressions). The two alternate corrected strategies both improve on their matched deliberately weaker anonymous terminals, but neither surpasses the actual H126 champion. No holdout promotion.

## New unorthodox hypotheses ledger

1. **H144a, confirmed empirically for FIVE:** a protection opening that is poor with anonymous endgame may become effective with an exact posterior conditioned on that opening.
2. **H144b, not supported in SIX development:** identical last-copy conservation and corrected joint posterior transfer to SIX as a useful improvement.
3. **H144c, open:** increasing FIVE's publicly shared cap from 5,000 to 10,000 worlds may improve exact conditional expected victories on newly admitted prefixes but might sacrifice pointwise incumbent wins and be costly.
4. **H144d, open:** SIX's early rank exhaustion might require rotating rank protection weighted by proximity to the target instead of preservation based only on observed copy counts.

The seven-day pilot should be judged on nine verified incremental improvements, negative reproducible tests and exact structure, not the number of cycles completed. New opponents' actual hidden cards must never enter live policy decisions.
