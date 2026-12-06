# H170 preregistered retrospective opening-repair radius (2026-12-06)

## Aim and philosophical trap

The FOUR H154 late subgame is almost exactly optimized; FIVE and SIX still lose many games before the terminal cutoff. Rather than invent another arbitrary fanout protocol, **measure how far the existing confirmed openings are from physically recoverable outcomes under *single early actions***. Surgical causal attribution may identify whether future protocol research should target individual forfeits or genuine cross-player coordination. This is a **diagnostic, not a playable strategy**.

We test an unorthodox prediction: *some* physical failures may be rescued by TWO simultaneous, independently destructive-looking first-round plays even though **no single card change in any opening round** rescues them. This would be an earlier counterpart of H166's terminal complementarity, and would explain why single-seat heuristics can stall. The opposite prediction, that most failures are one-action reparable, is equally important.

## Frozen methods before cohort execution

For each original uniformly shuffled physical 30-card deal, use the actual confirmed H154 FOUR, H156 FIVE, H126 SIX opening for their first 6/4/3 rounds. FOUR's hands are 8/8/7/7; FIVE six each; SIX five each. The initial strategy is fixed, with no changes to champions. The offline auditor may see *all* original hands; **the policy never does**.

The benchmark is the H134 exact omniscient remaining-two-round feasibility oracle. If an opening is already feasible, it needs no surgery. If infeasible, exhaustively enumerate every different card available to one seat at each baseline opening round. Inject that ONE card as an exogenous counterfactual, then resume the frozen original policy at every other decision using the altered public attributable history and that actor's own cards only. Re-evaluate exact two-round physical feasibility. Stop at the first feasible repair. This defines **radius-one repair under frozen contingent responses**, not a generally optimal decentralized game or a realistic signaling intervention. It can change downstream plays, so do not interpret it as "just one card differs in the entire resulting transcript."

For games without any single-action repair, test all pairs of changed cards by two distinct seats **in the first round** until success or complete enumeration. To bound computational cost, apply this exhaustive two-action search to at most the first 24 qualifying nonrepairable seeds per cohort. This subset is a deterministic targeted diagnostic, not an unbiased population estimate. If a pair succeeds, replay it through the independent original game engine and confirm both no single repair and positive exact feasibility.

Prespecified DEVELOPMENT cohorts, independently seeded: FOUR 970400000 and 971400000, FIVE 970500000 and 971500000, SIX 970600000 and 971600000, each **350** deals (2,100 original matched-count physical deals in total). Each count has distinct cohorts and counts. Report baseline physical feasibility, public fatal exhaustion, exhaustive radius-one rescue fractions, position of earliest one-action repair, types of changed cards, and any two-action-only opening witness. Source engine and own-hand constraints are verified independently. Do not tune this design based on these results or promote any champion.

## Interpretation and safety

The H134 oracle is omniscient **only after** the opening. It is an infeasibility/feasibility test of actual residual cards, not a legal decentralized planner. An apparent "pair-only" opening witness is a valid causal complementarity demonstration for this narrow counterfactual family, not a recommendation for communication after dealing. Original simultaneous attributable play, no discussion after dealing, unequal hands and no reassignment are preserved.

This experiment allocates all new computation to FOUR/FIVE/SIX. It does not simulate THREE two-distinct-card. Preserve failures, publish exact denominators and source job logs, and retain current confirmed H154/H156/H126 until a genuinely independently held-out victory improvement occurs.
