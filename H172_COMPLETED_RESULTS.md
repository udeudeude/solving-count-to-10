# H172 completed: SIX changed-opening Bayesian planning recovers victories but does not beat H126

2026-12-06. **All three H172 skeptic and original-physical development jobs PASSED:** https://github.com/udeudeude/solving-count-to-10/actions/runs/47661065550

## Exact research design

After H171 separately trained a PRIVATE seat-zero first-round action lookup from 600 original SIX deals, H172 froze two legally precommitted changed-opening policies: learned scout, and a first-seat high duplicated future-rank sacrifice (far). All players select only one physical card simultaneously per round. Every decision depends on the acting player's own hand and publicly attributable past actions. No postdeal communication or hidden opponents' cards. The unchanged champion H126 was the matched control.

For each altered opening, H172 re-enumerates every compatible residual pair allocation consistent with the actual changed pre-agreed opening rule, weighted by the exact original labeled 30-card physical deal prior. Public pair-to-action codebooks are improved with two deterministic bounded coordinate-ascent passes, at most 10,000 physical rank-worlds. When the cap binds, all seats use an anonymous legal terminal rather than H126's mathematically incompatible original-opening-conditioned posterior. This posterior is true and self-consistent, but coordinate ascent is not a global optimality guarantee.

Two independent 600-original-deal developmental blocks were frozen before execution: seeds 975600000..599 and 976600000..599. Every focused source-skeptical, physical, and original-engine replay job passed; THREE two-card received zero computation.

## Actual physical game victories

| SIX STANDARD | H126 champion | Learned + anonymous terminal | Learned + exact true-conditioned posterior | Far + anonymous terminal | Far + exact true-conditioned posterior |
|---|---:|---:|---:|---:|---:|
| Cohort A (600) | 121 | 56 | 111 | 48 | 107 |
| Cohort B (600) | 131 | 62 | 115 | 54 | 121 |
| **Combined 1,200** | **252 (21.00%)** | **118 (9.83%)** | **226 (18.83%)** | **102 (8.50%)** | **228 (19.00%)** |

Paired matched-seed outcomes relative to H126:

| Challenger | Rescues | Regressions | Win delta | Approximate 95% paired confidence range | Exact paired two-sided p |
|---|---:|---:|---:|---:|---:|
| Learned exact | 109 | 135 | -2.17 percentage points | -4.72 to +0.38 | 0.1093 |
| Far exact | 110 | 134 | -2.00 points | -4.55 to +0.55 | 0.1407 |
| Learned anonymous | 55 | 189 | -11.17 points | -13.64 to -8.69 | 2.16e-18 |
| Far anonymous | 41 | 191 | -12.50 points | -14.89 to -10.11 | 2.47e-24 |

The TWO independent original-deal blocks separately disfavored both new exact-terminal strategies. Neither negative estimate is statistically conclusive, but neither supports a promotion. No new champion.

**Striking positive finding inside an otherwise failed challenger:** Consistent true-physical Bayesian public planning rescued 108 victories over the same altered opening's anonymous endgame for the learned strategy (+9.00 percentage points), and 126 victories for far (+10.50 points). Exact reconstruction of the public posterior makes a large practical difference, even though the new complete strategies still fail to outperform H126.

## Conditional mathematical guarantee, physical opportunity and examples

H172 planned **385** learned public fourth-round positions, strictly improving the correct original-deal-weighted conditional expected objective in **376**, and **405** far positions, improving it in **396**. In EVERY planned public position the conditional expected payoff after codebook optimization was at least that of its own original codebook. That is a real mathematical conditional inequality, NOT a guarantee of improvement over H126 or an actual win rate.

Average exact conditional payoff gain over all 1,200 sampled altered-opening physical deals was about +9.98 percentage points for learned and +11.18 for far. This is within-opening mathematical expected improvement relative to each new anonymous starting codebook, not relative to the champion.

Offline omniscient final-two-round opening feasibility: learned **450/1,200**, far **467/1,200**. Public future-rank exhaustion at cutoff: 737 learned cases, 725 far cases. This oracle is never available to the playing agents. H126's opening feasibility on those **same** 1,200 deals was not scored in H172; H173 has been independently registered after these results for a matched original-engine diagnosis. Never compare these counters directly to H171's different earlier seed cohorts and call it a matched effect.

The new SIX predeal rule changed the opening history on 590 learned and 530 far deals. Concrete *actual victory* rescues and regressions, all independently replayed: learned exact rescue 975600017, regression 975600001; second cohort rescue 976600004, regression 976600031. Far exact rescue 975600013, regression 975600001; second cohort rescue 976600004, regression 976600002.

## Unorthodox hypotheses ledger and next handoff

**Supported**: A changed opening must use its own true prior. Restoring consistent public Bayesian inference recovers roughly 9–10 percentage points in observed absolute win rate relative to anonymous terminals. The H171 small physical-ceiling optimism alone is not sufficient to yield a better decentralized complete game.

**Not supported**: This locally trained one-seat first-round scout improves actual SIX wins. Developmental n1,200 actual wins were worse in BOTH independent blocks despite correct replanning, with wide paired uncertainty. No promotion or claims of proof of overall SIX optimality.

**New hypothesis**: learning against after-opening *physical feasibility* is the wrong training reward. The legal decentralized team should jointly train early predeal protocol and the exact correctly conditioned terminal expected payoff, possibly over multiple seats using a public correlated schedule. A far-spare attempt can create theoretical reserve but damage successful coordination in another phase of play. Explore this only with clear independent untouched actual-win holdouts.

H173, preregistered after H172, measures the confirmed champion's and both challengers' physical ceilings on identical H172 physical deals, separating changes in opportunity from changed opportunity-to-win conversion. H173 reuse is an explanatory posthoc audit, NOT independent holdout evidence.

Confirmed champions FOUR H154 / FIVE H156 / SIX H126. Eleven historically independently corroborated improvements, no new promotion in H172.

## Reproduce

Source: [h172_selfconsistent_six.py](h172_selfconsistent_six.py), [correct original-physical Bayesian engine](exact_public_team_six.py), [tests](test_h172_selfconsistent_six.py), [frozen protocol](H172_SELFCONSISTENT_SIX_PROTOCOL.md). [Passing three-job source and developmental action](https://github.com/udeudeude/solving-count-to-10/actions/runs/47661065550).

    python -m unittest -v test_standard_four_five_six test_h171_first_round_scout test_h172_selfconsistent_six test_h122_physical_posterior_six
    python h172_selfconsistent_six.py 975600000 600 --audit 5
    python h172_selfconsistent_six.py 976600000 600 --audit 5
