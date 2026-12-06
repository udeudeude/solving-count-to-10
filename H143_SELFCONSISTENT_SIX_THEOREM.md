# H143: correct SIX original-deal posterior after a new publicly agreed opening

**Predeclared 2026-12-06 UTC** (before examining H143 development). H138 one-round shadow avoided many immediate public fatalities, and H139 complete original-engine SIX games suggested a modest but inconclusive +15 wins per 800 from last-copy deferral against a similarly weak anonymous terminal, while lagging H126's much better Bayesian team coordination. Can a correct altered-opening likelihood recover that gap?

## Exact conditional mass and legal decentralization

One original physical SIX deck has three distinguishable copies of each rank 1..10, shuffled and divided into six hands of size five. The deterministic public opening is `CoherentCollisionStandard(6, mode)` for `mode=untouched/last`; only the acting player's own hand, seat, target and previously attributed public choices are inputs, and all six current choices remain simultaneous. After three rounds, each seat has two unplayed physical cards.

From the **first three public rounds alone**, reconstruct each seat's hypothetical initial five-card multiset by adding its three already publicly played cards to a hypothesized remaining pair. Keep the hypothetical pair only if replaying the *actual currently agreed opening* reproduces each observed seat choice. Enumerate all complete six-pair allocations consistent with the 12 remaining cards, and give each complete original rank allocation the exact labeled-deal weight

`(3!)**10 / product(factorial(original_count[seat][rank]))`.

This equals `6**10 / ...`, and can be verified to be an integer for every complete possible original rank allocation. Its normalized mass is the exact conditional original physical-deal distribution for the public history. This is **not** the older H126 likelihood, which conditions on an unmodified different opening, and no player's REAL opponent cards enter the live calculation.

Every seat reconstructs the same hypothetical world list from public history and optimizes a shared contingent table mapping private pair types to one card. Start with the lawful H139 anonymous terminal, then accept a pair-table flip for a seat only if its true-original-weighted conditional team winning mass rises. Repeating two deterministic sweeps cannot decrease conditional expected victory mass relative to this starting baseline, but **is not** pointwise no-regret and does not prove superiority to H126.

Above a fixed *publicly precommitted* 10,000-world complexity cap, or after a public rank-depletion impossibility certificate, every seat uses the same anonymous terminal instead. No probability claims are made for excluded public prefixes beyond that legal fallback.

## Reproducible skeptical and paired development

[Code](h143_selfconsistent_six.py) · [source tests](test_h143_selfconsistent_six.py) · [prespecified two-cohort workflow](.github/workflows/h143-selfconsistent-six.yml). Fresh DEVELOPMENT original physical seeds 904600000..904600139 and 905600000..905600139 (n140 each), with FIVE/SIX/FOUR histories kept separated, and no H142 untouched holdout reuse. Compare real H126 champion against both changed-LAST and original-UNTOUCHED early policy, each with anonymous or correct self-consistent endgame, using identical physical deals and independent original-source trace replay. Report public support skip rate, pair-table improvements, rescues/regressions, cohort uncertainty. Champion promotion requires frozen separate untouched holdouts.

**Wild hypothesis:** an individually invisible risk-avoiding opening can emit useful information via *which cards it saves*, allowing correct team inference to compensate for reduced immediate progress. Negative evidence would establish that even consistent late coordination cannot offset the strategic opportunity cost, or that complexity caps remove too many promising states.

Current independent champions: FOUR H129, FIVE H127, SIX H126. H142 is separately testing H141's positive developmental FIVE challenger, not yet a promotion.
