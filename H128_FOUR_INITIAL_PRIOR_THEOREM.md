# H128: Exact original-deal posterior for FOUR STANDARD

## The neglected unequal-hand variant

FOUR deals the same three copies of each rank as FIVE and SIX, but
initially allocates **8,8,7,7** cards, not equal hands. After six
simultaneous attributable one-card rounds the remaining hands are
**2,2,1,1**. The seventh round contains four active seats; the eighth
contains only seats 0 and 1. The latter are the only seats with a
terminal decision to make.

The public six-round history and each seat's own current cards are the
complete legal inputs. No teammate's unrevealed hand, identity-based
private messaging, or post-deal discussion enters a live policy.

## Original-deal likelihood theorem

For candidate remaining hand multisets `R_s`, append all six publicly
played cards `P_s` belonging to seat `s`. Set
`c[s,v] = count_v(P_s) + count_v(R_s)`.

A uniformly shuffled 30-card deck produces each compatible original
rank-allocation world in proportion to

`W_initial = product_{v=1}^{10} 3! / product_{s=0}^{3} c[s,v]!`.

The hand-order factor `8! 8! 7! 7!` and the common total number of
ordered deals cancel between worlds. The constraints
`sum_v c[s,v]=(8,8,7,7)[s]` and
`sum_s c[s,v]=3` hold by reconstruction.

A tempting but **generally incorrect** posterior instead uses only the
six leftover cards:

`W_residual = product_v r[v]! / product_{s,v} count_v(R_s)!`.

Its support can be correct while its relative weights are distorted by
rank-dependent choices in the earlier six rounds. The experiment
computes both as a causal ablation on identical physical deals.

## Decentralized common-information optimization

For every public prefix under frozen H110:
1. Enumerate each candidate rank allocation of residual sizes 2,2,1,1
   respecting physical rank copy limits. Reconstruct the full original
   private multiset and replay that seat's six **deterministic** H110
   opening choices. Reject incompatible candidate worlds.
2. For every surviving world, enumerate the two remaining private
   actions of each long-handed seat. Evaluate the seventh simultaneous
   round and compulsory eighth round exactly. Give worlds the original
   30-card deal weight above.
3. Initialize each long-handed seat's hand-conditioned prescription
   with the established H110 champion. Alternate coordinatewise best
   responses on the **same public table**, retaining old actions on
   ties. A real seat consults only its own pair in this prearranged table.

Each coordinate update weakly increases weighted conditional team
victories. Both late prescriptions are selected simultaneously from a
publicly reproducible calculation, not by taking turns discussing
cards. Therefore for the true original-deal weighting:

`E[FOUR H128 | each reachable H110 public prefix] >= E[H110 | prefix]`.

Averaging prefixes proves population-expectation noninferiority.
Any reachable prefix with a strictly positive weighted difference
proves a strictly positive population expected improvement. This
**does not** prove pointwise nonregression: a different physical deal
may win under H110 and lose under H128. It also does not prove that
two coordinate passes find the global maximum.

The theorem assumes rank-order-invariant deterministic earlier H110
actions, the source physical 8/8/7/7 deal, and correct public
attribution. The independent source-engine tests explicitly audit
those premises for sampled physical deals.

## Falsifiable experiment and controls

New exploratory seed blocks FOUR 829500000..829500499 and
829600000..829600499. Paired original physical deals compare:
- unchanged H110;
- original-deal H128 one pass;
- original-deal H128 two passes;
- misspecified residual-deal two passes.

The fourth arm is intentionally incorrect: *if it seems better on a
small sample, that does not refute the weighting theorem*. Source
replay, both players' private lookup, unchanged opening, rescue and
regression witnesses, and an independently computed expected-gain
estimate are required. No promotion from developmental results.
A prospective untouched holdout is reserved for any contender
showing a meaningful improvement.

## Unorthodox hypotheses

- **H128A:** Deliberately correcting an invisible probability measure
  can produce wins without adding new public information, even for
  the unequal 8/8/7/7 variant. Test by paired rescue/regression.
- **H128B:** The simpler wrong residual measure may sometimes *win
  more games in a short sample* than the exact expected-value planner;
  distinguish sample noise from true population optimality.
- **H128C:** Because only two long-handed seats choose in the
  penultimate round, FOUR may admit far more effective exact common
  planning than SIX, despite its distinct final-round geometry.
- **H128D:** A frozen counterexample should remain reproducible even
  after a registry promotion. An H112 witness test accidentally
  referenced a moving champion; fix by explicitly using historical
  H75 and pre-H116 policy objects, rather than altering the original
  seed or treating the failure as disproving the past experiment.
