# H213 preregistered: deliberately lossy, resource-protected one-bit signaling

**Registered before any H213 experiment outcomes (7 December 2026).** Motivation: H209 broadcasts possession of rank one with 99% accuracy, but often destroys future ranks; H210 shows a correct Bayesian ending alone cannot make H209 beat H196 SIX. This tests a provocative opposing premise: **a knowingly unreliable information channel may win more games by refusing to spend valuable cards on communication**.

## Frozen original-game protocols

All three primary STANDARD player counts (FOUR hands 8/8/7/7, FIVE 6 each, SIX 5 each) play one own card simultaneously, no speech after dealing, and record public attributable plays. At first round H186/H202 rank-one claimant charter remains EXACTLY unchanged. Noncharter seats with fewer than two ones compare their H202 ordinary collateral with a preferred parity: odd means holder, even means nonholder. If H202 already sends the desired parity, **do not change anything**.

Two intervention budgets:

1. **soft_duplicate**: replace baseline collateral only if a card of the desired parity exists in at least two copies in that seat's **own** hand; choose the largest such rank. Otherwise keep the ordinary collateral, deliberately allowing a misleading parity bit.
2. **soft_duplicate_high**: same but require candidate rank >= original collateral (avoid swapping to a lower rank). Otherwise keep original.

Both reuse the original public odd-parity first-positive decoder and third-round rank-one recovery from H209, with NO privileged erasure indicator; their effective channel can therefore mislead. Compare against **H202 fixed** and **H209 active odd-holder**; the latter has a stronger bit but can waste resources. Every policy is known before dealing. No opponent's private hand enters an action. Omniscient last-two-round feasibility is computed **offline** only. The naive full-game outcome uses the opening's own non-Bayesian continuation; it is not equivalent to champion-quality play.

## Frozen seed-separated research

- FOUR: n=1000 seeds starting 1301400000, independently 1302400000.
- FIVE: n=1000 starting 1301500000 and 1302500000.
- SIX: n=1000 starting 1301600000 and 1302600000.

For each cohort, evaluate all four arms on precisely the same original 30-card deals, record first-claimants, zero-claim rank-one second-round accuracy, complete-game naive actual victories, **physically feasible endings** with an independent centralized exact two-round offline oracle, public future-rank depletion, paired rescues/regressions and exact two-sided paired tests. Record first rescued and regressed seed for reproducibility. Strictly verify original source rules, both 4-seat unequal hands and 5/6 equal hands, no hidden-hand access, independent history replay and the duplicated-rank override invariant.

**Interpretation gate:** Physical-feasibility improvement is an *upper bound*, never automatic promotion; naive actual victories cannot challenge H189/H188/H196 without their own original-physical-opening-conditioned posterior and new independent holdout. Use both cohort signs and exact paired uncertainty, adjusting if multiple candidates are explored. Do not select a budget after looking at these results and then call the same seeds confirmation.

## Hypotheses, genuinely falsifiable

- H213-A: an intentionally wrong private signal sometimes preserves more future ranks and lifts feasible complete games.
- H213-B: withholding low-risk parity broadcasts need not sacrifice much zero-claim success when H202 naturally chooses the right parity.
- H213-C: a strict high-rank budget may preserve more important low ranks but lose too much communication to help real wins.
- H213-D: FOUR/FIVE may benefit materially from resource conservation while SIX may prefer information: **player-count interaction must be tested**, not presumed.

[Implementation](h213_resource_limited_signal_standard.py) · [independent skepticism](test_h213_resource_limited_signal_standard.py). No three-player work. Current actual-champion registry FOUR H189, FIVE H188, SIX H196; fourteen confirmed historical improvements.
