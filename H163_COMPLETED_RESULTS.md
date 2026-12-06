# H163 complete: duplicate-backed SIX opening DECREASES private uncertainty (2026-12-06)

**All three H163 original-source jobs PASSED**: [workflow 47627759573](https://github.com/udeudeude/solving-count-to-10/actions/runs/47627759573) including 21 skeptical/original-engine tests and BOTH fresh n160 paired physical original-deal cohorts. [Frozen protocol](H163_SIX_PUBLIC_INFORMATION_PROTOCOL.md); [exact prior and Shannon calculation](h163_public_entropy_six.py); [independent tests](test_h163_public_entropy_six.py). Historical H158 promotion holdout was NOT used to choose this hypothesis or tune any parameters.

## New substantive discovery: the information-bottleneck conjecture points in the WRONG direction

When the two openings BOTH admit an exactly computed original-deal public posterior and BOTH remain omniscient-feasible, H155 changed-reserve opening has **LOWER** uncertainty about opponents' hands after conditioning on each acting seat's own two remaining cards and on public history.

| Fresh ORIGINAL SIX paired deals | Comparable openings | H155 minus H126 private conditional entropy (bits) | Approximate 95% halfwidth | H155 less / more / equal entropy |
| --- | ---: | ---: | ---: | ---: |
| 953600000..953600159 | 46 | **-0.365995** | 0.170333 | 21 / 4 / 21 |
| 954600000..954600159 | 51 | **-0.417355** | 0.190060 | 29 / 6 / 16 |
| **Combined** | **97** | **-0.392999** | **0.127936** | **50 / 10 / 37** |

These 97 physically feasible paired observations are a subset of 320 NEW physical deals, not an unconditional win-rate comparison. The zero differences occur where the same publicly compatible contingency can remain unchanged. Across changed observations, the exact two-sided sign-test probability for 50 negative and 10 positive is approximately 1.6164e-7. For scale, 0.393 bits corresponds to an effective opponent-rank-world ambiguity multiplier of approximately **0.762**, or about 24% fewer effective possible worlds conditional on the seat's observations. This is a descriptive Shannon conversion, not a victory percentage.

**The actual calculation is exact conditional on each public history.** The sampling uncertainty is about its average across physical deals. For each compatible complete rank-world W, use integer original labeled-deal weight `6**10 / product_{seat,rank} factorial(initial_hand_rank_count)`. Enumerate all worlds if their support is at most the public cap 10,000. Compute each seat's conditional uncertainty `H(other five pairs | own actual pair, first three public rounds)`, and average six seats within a physical deal. The independent Shannon identity `E[H(W|own pair)] = H(W) - H(own pair)` passed in skeptical tests. The real opponent hands are never revealed to live policy.

## Denominators and exclusions

| Physical deals, n320 | H126 unchanged opening | H155 reserve-crowded opening |
| --- | ---: | ---: |
| Exact omniscient final-two-round feasible | **137** | **146** |
| First-three-round already won | 5 | 5 |
| Future rank publicly exhausted | 182 | 173 |
| Public posterior measured at <=10,000 rank worlds | 109 | 124 |
| Public posterior above 10,000 rank worlds | 24 | 18 |

A public posterior can be computable even for an externally infeasible position, so the categories are **not all mutually exclusive**. Two cohort results:

* Cohort A: H126 62 feasible, H155 71; 98 vs 89 publicly exhausted; 51 vs 64 entropy-measured; 11 vs 6 over cap; 0 vs 1 won by cutoff.
* Cohort B: both 75 feasible; both 84 publicly exhausted; 58 vs 60 entropy-measured; 13 vs 12 over cap; 5 vs 4 won by cutoff.

First qualifying witnesses: 953600005 and 954600003 with lower H155 private entropy, and 953600038 and 954600028 with higher H155 entropy. The exact independent jobs show the full per-cohort counts and paired uncertainty.

## What follows (and what does not)

**Falsified as a simple explanation:** H155 does NOT generally leave SIX seats with more uncertainty on the jointly measurable, viable positions. It instead leaves less private conditional uncertainty on these selected states, whether through informative choices or different residual rank geometry, despite its prior [H158 independent holdout](H160_H157_H158_H159_CONFIRMED.md) finding 873 actual wins vs H126's 904 in 4,000 physical deals (p=0.2855), and [H161](H161_COMPLETED_RESULTS.md) observing more physically viable openings but fewer real wins. Better information can be accompanied by worse card-rank geometry or inferior final-round conditional plans.

**Not proved:** information is the causal reason for any win/loss, or H155 wins fewer games in this small cohort. The posterior comparison is observational and excludes publicly fatal/over-cap situations; each strategy induces a different residual physical deck and different history. Shannon entropy alone does not determine win probability.

**New counterintuitive research direction:** For SIX, a protocol may communicate MORE about private cards but still be worse because it communicates the *wrong thing*. Test rank-specific sufficient statistics and the exact expected conditional victory margin, not aggregate entropy as a proxy. A legal same-opening multi-start or safe tactical-team planner would distinguish poor conversion from physical collision geometry. FOUR H154 and FIVE H156 remain confirmed champions along with SIX H126. Eleven independent confirmed historical improvements, no new promotion.

The new independent mathematical finding and the negative explanation are substantive research outcomes even without a promotion.
