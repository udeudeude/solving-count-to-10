# H285 frozen trial: more optimization, unchanged legal SIX opening

Registered 2026-12-08 before running any H285 original-deck experiment outcomes.

**Question.** Does richer *counterfactual team planning* improve genuine SIX STANDARD
victories, or does optimizing the posterior objective harder overfit to models
of decentralized final-round responses?

**Legal policy.** First three simultaneous rounds are bit-for-bit the existing
H196 SIX champion's original opening (frozen `pre_h191_standard(6)`).
At the fourth round each seat independently reconstructs the same exact
initial-deal-weighted public Bayesian belief under reference `h116`,
using only its own two surviving cards, PUBLIC attributable past plays and
preagreed deterministic algorithm. The last-two-card public plan is
`exact_public_team_plan_six(history,10000,2,"best_four","h116",
"initial","portfolio_parity")`, compared with H196's
`("best","h116","initial","portfolio")`. The former searches four public
seat-update orders and nine predeclared initial codebooks; the latter
two orders and five initial codebooks. Strict score comparison preserves
the incumbent on exact-score ties. When the original posterior overflows
the same 10,000 rank-world cap, both use the identical pre-H191 fallback.
Each active seat plays exactly ONE held card. No postdeal discussion,
hidden-hand access, or oracle hindsight is permitted.

**Exact algebraic dominance, not an empirical victory guarantee.** The H285
candidate portfolio is a strict superset of H196's (same posterior and
coordinate ascent settings). The maximized **internal conditional score**
is therefore no smaller for every eligible public prefix. This fact is
NOT sufficient to assert improved actual original-game wins.

**Fresh paired development.** Two disjoint frozen original 30-card, six-seat,
five-per-seat sources: start `2026855100` and `2026955100`, 400 games
each; comparator frozen H196. Both strategies receive identical original
hands and pseudorandom seeds. For each individual game preserve physical
engine trace, independent replay, rescue/regression seed examples, total
wins and two-sided exact discordant-pair probability. Independent tests
include FOUR (8/8/7/7) and FIVE (6x5) engine/attribution sanity checks,
changed action correctness, identical SIX public openings and actual-own-pair
support from the ORIGINAL physical 30-card initial likelihood. No three-player
effort.

**Promotion gate.** BOTH independent 400-game blocks strictly positive,
pooled exact paired p < 0.01, and then new, still untouched independently
frozen 3000+3000 SIX holdouts before any promotion. One favorable block,
better internal conditional score or a hindsight calendar is not a win.
FOUR H262, FIVE H216, SIX H196 remain champion until new verified evidence.

**Wild falsifiable hypothesis.** *More exhaustive Bayesian optimization can
harm actual success because near-tied assumed conditional plans encode a
brittle form of public correlation.* Negative evidence would support
retaining computational slack/robustness instead of search maximization.

## Formal expectation result, clarified after the first development block

**Conditional mathematical guarantee (stronger than initially stated).**
Since H285 and H196 use identical first-three-round physical actions and
the H116 original-initial-deal posterior is exact, their public prefixes
have the same probabilities. For each eligible prefix H, score(H,f)/mass(H)
is the exact conditional winning probability of the fourth-round private-hand
response tables f; fifth-round last cards are forced. The nine H285
initialization tables include all five H196 initializations, and four
H285 optimization orders include both H196 orders. Therefore
score(H,H285) >= score(H,H196), with integer original-deal weights,
and the law of total expectation gives
P_original(H285 win) >= P_original(H196 win) in the population
**provided the implementation's likelihood, public-history compatibility
and win_from_fourth are exact**. Capped or irrecoverable public prefixes
use the same fallback. Individual paired regressions and negative finite
samples remain possible.

The original wild hypothesis of intrinsically harmful *correct* exact
optimization is mathematically falsified under the stated assumptions.
Statistically compelling adverse genuine-game results would indicate
a mismatch in weighting, compatibility or physical scoring code, not
an intrinsic optimization paradox. Preserve this stringent audit target.

**First frozen 400-game cohort, independently replayed actual games:**
H196 105 wins, H285 102; six rescues, nine regressions, exact paired
two-sided p=0.60723876953125. First regression seed 2026855138;
first rescue 2026855137. This negative development block is compatible
with sampling variation, not proof of worse population win probability.
The second 400-game block remained in progress at this addendum.
