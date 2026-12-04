# Exact posterior after the six-player public beacon

## Model and legality

The deck contains three distinguishable copies of each value 1..10. Six
players receive five cards each. Exactly one card is played per active player
simultaneously each round. Every revealed (player, value) pair is public.
There is no communication or disclosure of unplayed cards after dealing.

Freeze **BeaconYieldSix** as the common deterministic policy for rounds 1, 2,
and 3. It includes RebalancedSix's public ownership table, the conditional
first-round (seat 0, 10) sacrifice, and the *conditional second-round* public
beacon branch that forces seat 0's sole retained 1 while all others avoid 1.
The exact fourth-round Bayesian response must condition on **all three** parts
of the opening, not only on RebalancedSix+yield.

## Theorem 1: an exact physical posterior is constructible from public history

For each seat p, suppose the public three-round transcript is H and the
seat's own remaining unordered pair is h_p. Reconstruct each hypothetical
original 5-card hand by adjoining its *attributed* public earlier plays,
in reverse time, to its hypothetical final pair. A candidate pair for seat j
is compatible precisely when replaying the frozen BeaconYieldSix decision
function on all three reconstructed earlier hands gives the three actions
publicly attributed to j. A full allocation is possible precisely when all
six compatible pairs together partition the twelve physical remaining cards.

The physical posterior weights each allocation by the multiplicity of its
distinct physical-card assignments, i.e. combinations C(m,2) for a pair of
equal values and m*n for two unequal values drawn from a remaining pool.
Conditioning on the known public actions rejects incompatible allocations.
Every actually dealt physical allocation that produced H remains supported:
the actual dealt cards satisfy the same deterministic rules by construction.

This theorem follows directly from Bayes' rule under a uniform initial
physical-card shuffle. No private hand of another player is observed.
All hypothetical hands are calculated from H, the player's own pair, and
the known deck composition.

## Theorem 2: coordinatewise expected noninferiority within this opening

Fix any feasible public H. Two nominated responders use joint contingent
action maps, built from their *hypothetical private pairs*, using exact
physical-posterior weighted terminal game wins. Their first step is the
original BeaconYieldSix rule. Exact coordinate best responses cannot reduce
the conditional expected number of victories; each responder may always
retain its previous action.

A publicly chosen three-responder team is selected by maximizing a fixed
finite set of alternatives that includes the two-person reference. A fourth
responder is then chosen by maximizing its conditional expected marginal
benefit over the remaining seats, including the originally nominated fourth
seat. Each of those exact maximizations is conditionally noninferior to
retaining the previous mapped actions.

Thus each additional responder is noninferior *in conditional expectation*
under the exact frozen-beacon posterior. None of these propositions implies
dealwise dominance, a positive improvement on a finite sample, superiority
to a DIFFERENT opening, or global optimality. On individual deals, rescuing
some losses and regressing some previous wins are both possible.

## Why an old-opening posterior is invalid

A beaconed first round is publicly attributable as (seat 0,10), and if
counting stalls at 1 the beacon policy forces exactly one 1 in round two.
Under the unmodified RebalancedSix+yield policy, many of those altered
round-two player actions are impossible for their reconstructed private
pairs. Replaying the unmodified policy as though it generated the observed
history therefore assigns the wrong likelihood, and sometimes zero
likelihood, to a genuinely possible state. It is not a harmless
approximation. The new tests search for actual histories with this property.

## Limits and discriminating predictions

1. The opening is identical under simple BeaconYieldSix and all
   BeaconAwareSix responder counts for their first three rounds.
2. The posterior uses all physically compatible card allocations, not an
   independently assigned pair for each seat.
3. The first two, three and four responders may substantially improve over
   simple BeaconYieldSix, but any cross-opening improvement over
   BookSix-based BestValueFourthSix requires independent paired games.
4. Because the beacon branch activates on only a fraction of deals, direct
   improvement over YieldOpeningAwareSix can be small despite mathematical
   conditioning being essential.
5. Be especially skeptical of a high development win rate that fails on
   untouched seeds or changes the opening inadvertently.

## Falsifiable study (frozen before any result)

Source: [beacon_aware_six.py](beacon_aware_six.py), skeptical tests:
[test_beacon_aware_six.py](test_beacon_aware_six.py), independent workflow:
[beacon-aware-six.yml](.github/workflows/beacon-aware-six.yml).

Development cohorts: 190600000 and 190700000, 70 deals each, comparing
the original advanced BookSix champion, nonyield RebalancedFour,
YieldOpeningAwareSix(4), simple BeaconYieldSix, and two/three/four
beacon-aware responders. Independent previously untouched *whole-game*
holdouts are 195600000 and 196600000, 2,000 deals each. The three
primary candidates in holdout are BeaconAwareSix(4), simple BeaconYieldSix,
YieldOpeningAwareSix(4), with the BookSix computational champion as control.

Do not promote a champion from development results. Preserve paired rescues,
regressions and exact target-specific witnesses. The previously established
four- and five-player STANDARD champions are unchanged; this experiment is
only a SIX-player advance, not a transfer from three-player rules.

## Unorthodox hypotheses ledger addition

**Publicly impossible action as a reliable codeword.** A prearranged action
that the ordinary opening could *never* produce transmits a certainty about
a private card. This suggests an error-free constrained communication
code, in which sacrifices must be evaluated for information value net of
their lost immediate and future scoring opportunity. The current beacon is
one codeword and one particular response, not a general coding solution.
The next step is to optimize the information-bearing action jointly with
the posterior continuation, rather than optimizing the opening in
isolation.
