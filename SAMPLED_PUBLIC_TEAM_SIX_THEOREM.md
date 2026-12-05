# Exact public posterior sampling for SIX STANDARD

**Status:** correct posterior construction and deterministic legal sampling
protocol (subject to skeptical implementation tests); the proposed
sample-optimized *strategy* is an empirical hypothesis, **not** an exact
expected-value improvement theorem.

## The physical posterior

Under SIX STANDARD there are six hands of five cards from the same thirty-card
deck (three physical copies of every integer 1 through 10). After three
simultaneous attributable rounds, each seat has two cards, so exactly twelve
unplayed physical cards remain. Their public multiplicities are

    c_v = 3 - number of public plays of value v.

A hypothetical residual pair H for seat p is compatible if, upon restoring
that seat's three actual public plays in reverse order, the known fixed
protected opening policy would have made precisely those three choices. This
uses **only the public transcript** plus a *hypothetical* own pair. The
compatibility of a complete residual allocation factors across seats because
all earlier choices are deterministic functions of each seat's private hand
and the same observed public prefixes.

There are at most

    binom(12,2) binom(10,2) binom(8,2) binom(6,2) binom(4,2)
    = 7,484,400

labeled allocations before conditioning on attributed early plays. The
probability of a compatible value-pair allocation is proportional to its
physical-copy multiplicity. A pair (a,a) drawn from r copies has binom(r,2)
assignments; a distinct pair (a,b) has r_a r_b.

Define C(p,r) as the total physical multiplicity of compatible allocations
of remaining multiset r to seats p,...,5, with C(6,zero)=1. The recurrence
sums over locally compatible pairs H, multiplying physical ways(H|r) by
C(p+1,r-H). Sampling each successive pair with probability

    ways(H|r) * C(p+1,r-H) / C(p,r)

produces the **exact public conditional distribution of physical residual
worlds** by telescoping all denominators. This step has no Monte Carlo
approximation; the *finite sample drawn from it* is the approximation.

## A shared random model without communication

Every player computes the same deterministic random seed from the attributed
public history and pre-agreed numerical parameters. The seed and posterior
contain **no privately observed residual pair**, so players can independently
construct the identical candidate team action table. Each player subsequently
looks up its own private pair under its own seat. The code never receives any
actual opponent hand.

The objective for an action table assigns one of the two cards for each
possible seat/pair, reveals these six cards simultaneously, and determines
the final forced reveal of each other card. Card-conservation evaluation is
equivalent to the source engine: only values played **exactly once in a
round** count, proceeding consecutively from the current target.

We optimize all six seat tables in sequence on **training samples**, where
each change strictly improves the training-sample wins with the other five
tables frozen. A separate public, independently generated validation sample
is used to accept only plans with at least a predeclared positive margin
over the original protected shield.

**Crucial limitation:** Training-score monotonicity is **not** monotonicity
of true expected victories. Neither independent validation nor a positive
finite-sample margin proves true conditional expected noninferiority.
False acceptances, individual-game regressions, and failure to improve
population success all remain possible. This is a falsifiable
hypothesis rather than a disguised theorem.

## Structural and adversarial checks

1. Each physical conditional total is between 1 and 7,484,400 for a
   compatible nonterminal public prefix. A target with no remaining copy
   is handled as an irreversible zero-winning-mass abstention.
2. Any true residual pair must be present among that seat's possible
   compatible pairs; every selected action must belong to the private pair.
3. Every simulated world must exhaust all twelve remaining physical cards,
   matching the exact count recurrence.
4. Independent source-engine replay must match reported victory, and
   the first three rounds must be identical between shield and challenger.
5. Repeat calculation with the same public history must produce the same
   table. Never seed the planner from the actual private hand, current
   simulation deal seed, or opponents' hidden cards.
6. Sampled-world training and validation must use disjoint draws. Do not
   tune the margin or sample sizes on confirmation seeds.

## Unorthodox hypothesis H89

A **common publicly reproducible random posterior simulation** might
coordinate six independent agents better than assigning one or two
Bayesian specialist seats. The shared simulated worlds function as a
prearranged correlated plan, not as claims about anyone's actual hidden
cards. In information-theoretic terms, the public transcript is a
coordination resource as well as an observation. Positive development
results would still require completely new frozen physical holdouts.

Implementation: [public_team_six.py](public_team_six.py);
skeptical tests: [test_public_team_six.py](test_public_team_six.py);
development: [workflow](.github/workflows/public-team-six.yml).
