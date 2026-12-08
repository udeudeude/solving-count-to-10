# H254 completed: natural value of resource-free truthful rank-1 markers

All **seven of seven** independently executed H254 jobs passed [original 4/5/6 workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47977806845): one skeptical engine/information job and **six independent original-deck cohorts**. This report is observational; all 1,500 full games actually used their original champions. H251 and H253 are only early-round retrospective counterfactual card choices, independently replayed as physical two-round prefixes. [Preregistered protocol](H254_FROZEN_NATURAL_SIGNAL_CENSUS.md) | [full six raw outputs](H254_RAW_COHORTS.json) | [source](h254_natural_signal_census.py) | [skeptical tests](test_h254_natural_signal_census.py).

## Original-deck results

Each count has two disjoint independently seeded 250-game cohorts. The first postopening target must be >=3 to qualify. H253 only swaps an existing obsolete incumbent card for obsolete rank 1 in a target-holding hand; all false rank1 markers of H251 are preserved.

| STANDARD count | Champion wins (incumbent only) | Qualifying games | H251 true rank1 plays | H253 true rank1 plays | False rank1 plays (both) | Games newly truthful | Defeats newly truthful |
|---|---:|---:|---:|---:|---:|---:|---:|
| FOUR H220 | 410/500 | 238/500 | 33 | **55 (+22, 1.67x)** | 15 | 21 | **1/90 losses** |
| FIVE H216 | 264/500 | 198/500 | 49 | **64 (+15, 1.31x)** | 30 | 15 | **6/236 losses** |
| SIX H196 | 101/500 | 130/500 | 25 | **30 (+5, 1.20x)** | 39 | 4 | **2/399 losses** |

The denominator for `Defeats newly truthful` is **all incumbent losses**, not merely qualified postopenings. There are 22/15/5 newly truthful *plays*, but only 21/15/4 source games respectively. One FOUR lost game contains two new true plays; in SIX, one losing game contains two. Three-player variant received zero computation.

Both independent cohorts show increased true rank1 markers but **only one FOUR defeat and two SIX defeats** have a newly truthful signaling opportunity. The unweighted bounded-state H253 gain of 2.594x does not transfer to actual H220/H216/H196 behavior; the empirical increases are 1.67x, 1.31x, and 1.20x.

Rank1-marker positive precision on actual eligible seat observations:
- FOUR: H251 33/(33+15)=68.75%; H253 **55/(55+15)=78.57%**.
- FIVE: H251 49/79=62.03%; H253 **64/94=68.09%**.
- SIX: H251 25/64=39.06%; H253 **30/69=43.48%**. More than half the SIX markers remain *false* statements of target possession. A receiver may still extract probabilistic evidence by comparing with a correctly conditioned prior; marker prevalence alone is not an actual-game posterior.

The **pooled, descriptive** mutual information between the sender's target possession and the binary rank1 marker is FOUR 0.00237 -> 0.01210 bits, FIVE 0.00642 -> 0.01491 bits, SIX 0.000807 -> 0.00288 bits. These tiny pooled values mix different public prefixes and seats. They are NOT the conditional mutual information available to a receiver observing the entire public transcript; they cannot justify ranking full strategies or computing exact future win probability.

## Strong negative result and witnesses

H253 adds free truthful messages but creates very few extra messages in the *games that the champions actually lose*: FOUR 1.11% of champion losses, FIVE 2.54%, SIX 0.50%. Thus a policy whose only advantage is reacting to **new** H253 markers has very limited empirical opportunity to surpass H251, especially SIX. No actually rescued game has been demonstrated.

Witness original-deck seeds: FOUR new signal in defeat 1763600195; FIVE 1765600001 and 1766600102; SIX 1768600229. Full first-seed witnesses are retained in [raw cohorts](H254_RAW_COHORTS.json). Retained full original-deck replay, public identity attribution, no hidden opponent hand exposure in the acting rule, and FOUR's 8/8/7/7 inactive-seat behavior. The skeptical job also independently checks original STANDARD and H253 physical theorem suites. No counterfactual was called a complete-game victory.

## Next experiments

H255 proves that even increasing true messages with zero extra false positives **need not improve information in every hidden-information situation**, so optimizing message quantity is not enough. Compare receiver-conditioned exact original-card expected win value per public prefix, especially FIVE's six qualifying *losses* with new markers; SIX's two losing games are too rare to justify another costly large altered-posterior rollout without an alternative stronger source of signal. Still retain count-specific FOUR/FIVE/SIX actual-win champion holdouts.

**Actual-win champions unchanged:** FOUR H220, FIVE H216, SIX H196. The seven-day pilot has added a meaningful negative frequency bound and information-theoretic targets, not a new winning strategy.
