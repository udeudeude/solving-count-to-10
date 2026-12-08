# H268 FROZEN: Least-future-exposed public rank custodian, SIX STANDARD

Date 2026-12-08. Freeze BEFORE new original-deal challenger outcomes. This experiment is distinct from H267's rotation-one-ahead trial and H265's rotation trial. FOUR H262 and FIVE H216 remain their independently confirmed champions. No THREE variant computation.

## Counterintuitive hypothesis and exact condition

A player who has already publicly exposed many cards with ranks ABOVE the needed current target may be a poor claimant of that target and its successors. At SIX's third-last one-card round (index 2), provided precisely one of the current target's three copies has already appeared publicly, elect the seat with **fewest publicly played higher-than-target cards**, tie broken by the original rank-rotation order. This is H266's predeclared `least_future_exposed` rule (91/173 source target owners, versus classic rotation 82/173 and rotation+1 71/173). It was discovered on H266 source games; those are NOT holdouts. Unlike prior failed candidates, the selection may reduce the forced expenditure of future-useful cards (H266 source: 72 vs rotation 86 forced substitutions). These are observational correlations, not win-rate promises.

One unique elected seat, if holding target, plays target; every other seat intending target instead plays its smallest non-target card if possible. The third-last six-player hand contains THREE cards each, with at most TWO surviving target cards, so owner possession guarantees exactly one target play. If owner absent, target does NOT play under this rule. This conditional uniqueness is a theorem; effect on full-game victories is not. Predeal public protocols, no postdeal conversation, one card per active player, no hidden hands, unequal hand size handling where relevant.

The first two original rounds are unchanged H196 opening. The fourth-round Bayesian optimizer MUST reconstruct a fresh exact original-deck weighted posterior under the entire altered H268 opening: `exact_public_team_plan_six(..., "h268_least_exposed", "initial", "portfolio")`. Fall back to the frozen pre-H126 shield when the computationally bounded posterior cannot be optimized; never use H196's incompatible changed-history posterior. Independent replay and true-private-pair support are mandatory.

## Preregistered trial and promotion gate

- TWO independently seeded **400-game** SIX original-deck paired development cohorts: seeds **1881600000** and **1882600000**, challenger H268 versus H196, identical hands and synchronized external random seeds.
- Those seeds, the H266 source seeds, all H267 seeds, and integration-test seeds are **development** or test observations, never untouched holdouts.
- Retain full public-attributed traces for replay and seed-specific rescues/regressions in the live code; parse exact public `H268_COMPLETE` JSON from CI logs and archive both cohorts and negative evidence.
- Only if BOTH development blocks have positive net victories AND pooled two-sided discordant-pair exact p < 0.01, freeze source and preregister two genuinely untouched 3,000-game SIX holdout blocks. Confirm both favorable with p < .01 before any promotion.
- On failure, keep H196 champion. Do not retrofit H268 parameters to salvage observed development results. In particular, owner occupancy without full-game wins is not advancement.

Actions workflow: [.github/workflows/h268-least-exposed-six.yml](.github/workflows/h268-least-exposed-six.yml). Research handoff in RESEARCH_LOG.md. No claim that the general game has been solved.
