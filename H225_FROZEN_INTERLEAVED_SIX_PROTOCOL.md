# H225: frozen SIX interleaved-seat Bayesian team search

7 December 2026, written **before** H225 development outcomes. SIX STANDARD is a primary research target; zero THREE simulation.

## Hypothesis

The H224 exact endgame repair atlas identified that many theoretically winning outcomes require multiple players' penultimate actions to change simultaneously. In SIX, H196 optimizes a *team-wide contingent codebook* with five public starts and two sequential update orders, forward and reverse. These are local maxima of a nonconvex cooperative game. **Counterintuitive conjecture:** optimizing the same exact objective in interleaved seat orders (0,2,4,1,3,5) and outside-in (0,5,1,4,2,3) may discover better mutually supporting decisions without increasing information available to any player.

The engine already contains those two extra certified deterministic orders, but H196 does not use them. H225 is a separately frozen live protocol using `exact_public_team_plan_six(history,10000,2,"best_four","h116","initial","portfolio")`. The opening, cap, original-physical posterior, public decisions and fallback are unchanged relative to H196; only the search over public team codebooks expands.

**Mathematical expectation certificate:** each eligible original-physical public prefix has the original H196 forward/reverse best plan included among H225's four candidates. Therefore H225's exact conditional *expected team score* cannot be lower for that public prefix. This is NOT pointwise weak dominance: some individual deals may regress, and a true-win improvement must be measured. Check table support, exact initial-deal weight, and new score ≥ old for every eligible deal.

## Development paired original games

Two **new disjoint 400-original-deal** SIX full-game blocks, paired H196/H225 on the same uniformly shuffled physical 30-card hands: start **1561600000** and **1562600000**. Exactly one own-hand card per active seat per simultaneous round, attributable public plays, independent replay of every trace. Report real victories, paired rescues/regressions, exact matched p, changed endings, conditional exact objective gains, example rescue and regression physical seeds. Source skepticism verifies FOUR unequal and FIVE equal source engine independently of SIX.

This is development, not a champion trial. Only if the two signs are positive with exploratory p<0.01 should a **separate** independently frozen 2x3,000 untouched SIX original-game holdout be designed, with two positive blocks and prospective p<0.005 for promotion; no reusing these data in confirmation.

## Unorthodox hypotheses

- H225-A: interleaved group response orders escape local optima under decentralized private information.
- H225-B: exact expected-value improvement translates to *no measurable win improvement* in modest finite samples despite mathematical expected nonregression.
- H225-C: changing the *public planning algorithm*, without transmitting additional bits, is a higher-value coordination intervention than H209's destructive explicit signaling.
- H225-D: added search has rapidly diminishing returns because H196's forward/reverse solutions already share the best joint codebook in most eligible public positions.

The H224 SIX diagnostics and original H222 failures are independent context, not sample data for selecting H225. No earlier control is refit.
