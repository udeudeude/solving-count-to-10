# H122: Original-deal posterior weighting, a corrected SIX team planner

## Independent mathematical error found

The H117, H118, H120 and initial H121 exact public-team code weighted
hypothetical TWO-CARD residual allocations using the hypergeometric
multiplicity of the **twelve cards remaining**. That is not, in general,
the conditional physical likelihood of a rank allocation after players
have made THREE rank-dependent private-hand selections.

The earlier actions are observed. Even with perfect knowledge of their
deterministic policy, compatible residual worlds need not be equally
likely under a fictitious fresh deal of the remaining cards. The actual
game shuffles **thirty cards once**, initially giving five to each of
six seats; the earlier choices have selection bias. The old planner
correctly filtered *possible* worlds by public policy consistency but
assigned them generally incorrect relative probabilities.

### Exact, independently enumerated counterexample

Consider the smaller game with three seats, initial hands of two
cards each, and a deck containing exactly two copies of each of
ranks 1, 2 and 3. Each seat reveals its smallest card. Condition on
the publicly attributed first-round actions (1, 1, 2).

Enumerating all **720 uniformly likely labeled-card deck
permutations** yields these residual one-card allocations:

| Seat 0 / 1 / 2 | Actual labeled permutations | Legacy residual multiplier |
|---|---:|---:|
| (2, 3, 3) | 64 | 2 |
| (3, 2, 3) | 64 | 2 |
| (3, 3, 2) | 32 | 2 |

The correct conditional odds are **2:2:1**; legacy uses **1:1:1**.
The test exhaustively reproduces the permutation counts and the
initial-allocation factorial calculation. This counterexample is
independent of the six-player strategy implementation.


### Independent replication using exactly three copies per rank

The same bias occurs with triple-copy ranks, so it is not an artifact
of the two-copy miniature. Exhaustively enumerate all 9!=362,880
labeled-card permutations of ranks (1,1,1,2,2,2,3,3,3)
dealt into three seats of three. Each reveals its minimum.
Conditioning on attributable plays (1,1,2), the residual world
((1,2),(2,3),(3,3)) occurs **11,664** times while
((1,2),(3,3),(2,3)) occurs **5,832** times. Legacy residual
weights are **6 and 6**, incorrectly making these worlds equiprobable.
Correct original-multiset factors are **54 and 27**, multiplied by
the constant hand-order factor (3!)^3=216. The corresponding source
test enumerates all 362,880 physical permutations independently.

**Generalization to FOUR and FIVE:** For any fixed initial seat sizes,
including FOUR's unequal 8/8/7/7, the original rank-world likelihood is
proportional to product_rank (rank multiplicity)! divided by the
factorial of each seat's ORIGINAL count of that rank. Hand-order factors
product_seat (initial hand size)! cancel in posterior ratios. Therefore
the same selection-bias audit applies to FIVE as well; this does not
by itself establish that their champion decisions are incorrect.

## Correct physical likelihood

Let \`p[s,v]\` be the number of rank-v cards publicly played by seat s
in the first three rounds, and \`r[s,v]\` the candidate residual
rank-v cards in their two-card hand. The complete *initial* multiset
has \`c[s,v]=p[s,v]+r[s,v]\`. The number of labeled physical deals
yielding that rank distribution is proportional to

\`W(r | public) = product_{v=1}^{10} [3! / product_{s=0}^5 (c[s,v]!)]\`

provided reconstruction of each earlier deterministic private action
agrees with the public transcript. Every initial seat still has five
cards and every rank three total copies. Ordering within each
five-card hand contributes the constant factor \`(5!)^6\`, independent
of the allocation, because the preagreed policies are hand-order
invariant. Therefore the formula is the EXACT conditional physical
posterior under an ordinary uniformly shuffled original deck.

H122 implements this with \`weighting="initial"\` on the existing
world-support enumerator. The frozen H117/H118/H120 comparisons continue
using \`weighting="legacy"\` by default, so their observed wins and
historical controls are NOT rewritten. Their historical claim of
physically exact conditional *probabilities*, however, must be
qualified. Reachability and source-replayed win counts remain valid.

## Corrected coordination theorem

Both new unsignaled \`CorrectedTeamSix\` protocols use H116
for all first three rounds, exactly reconstruct its compatible
initial-deal posterior, and initialize every fourth-round
private-pair prescription from H116. Every positive coordinate
update improves exact public conditional team winning mass.
Cap-exceeded states fall back to H116.

Since the public prefix distribution is identical to H116, total
expectation over all reachable prefixes proves:

**E[win(correct unsignaled cap10000)] >=
E[win(correct unsignaled cap2000)] >= E[win(H116)].**

This is a population-expectation theorem under uniform physical
dealing, deterministic hand-order-invariant H116 and exact
unbounded-integer arithmetic. It does NOT guarantee a non-regressive
outcome for every deal, positive strict population improvement,
or human-computable efficiency. The larger cap is at least as good
in expectation because all choices on smaller eligible prefixes
are identical and the additional prefixes have nonnegative
conditional improvement.

For signaled variants, monotonicity holds only relative to the
SAME signaling opening. No ordering between signaled and unsignaled
strategies is proved. In particular, conveying information via
card expenditure is not a free observation.

## Frozen DEVELOPMENT experiment and provenance

New, untouched six-player one-card STANDARD physical seeds:
cohort A 986600000..986600249 and
cohort B 987600000..987600249 (250 each).
Six arms: H116, H120 signal only, corrected unsignaled cap2000/10000,
corrected signaled cap2000/10000. Both exact plans use two forward
passes with the SAME verified initial-deal likelihood. Original source
replay, attributable public plays, private-hand support and weighted
conditional-mass monotonicity are required.

The experiment additionally reports the **Rao-Blackwellized**
expected population gain of unsignaled exact planning:
for each sampled true H116 public prefix, take the
nonnegative exact conditional difference in winning mass divided
by the total conditional mass; average across random physical
deals. This estimator generally has smaller variance than
paired binary rescue-minus-regression outcomes, and any reachable
prefix with strictly positive exact gain certifies strictly
positive theoretical population improvement.

No confirmation is claimed until prospective independent holdouts
are frozen and completed. H121's 981/982 cohorts were already running
using the old erroneous residual weights; they remain historical
diagnostics only, not unbiased tests of the corrected H122 method.

## Unorthodox hypotheses ledger

- **H122A, selective observation is not random sampling:** A card's
  observed rank is a policy-dependent selection event, not an
  independent removal from a deck. Prediction: corrected posterior
  alters exact team prescriptions on reachable SIX public prefixes.
- **H122B, analytic variance reduction:** Conditional winning-mass
  gains can expose a tiny strictly positive true gain even where
  ordinary paired 500-game win totals are uninformative. Test using
  per-prefix exact gains and standard errors from independent deals.
- **H122C, communication is a costly measurement:** Having corrected
  both posterior and fourth-round reference, compare matched signaled
  and unsignaled exact coordination at each cap. No claim that the
  signal wins merely because it reveals more information.

This error may affect OTHER conditional-posterior routines which
start from a physical residual pool and weight it independently
of rank-dependent past decisions. They require targeted audits.
Pointwise zero-*support* certificates may remain sound because
incorrect positive weights do not alter physical reachability.
Empirical original-engine champion wins remain empirical facts.

Primary effort is SIX among FOUR/FIVE/SIX STANDARD. No THREE
two-card optimization or after-deal communication.
