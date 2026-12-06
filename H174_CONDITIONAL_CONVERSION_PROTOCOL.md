# H174 frozen exploratory protocol: own-hand strata and actual SIX conversions

2026-12-06. H174 is a **diagnostic**, not a promoted strategy or a
new unbiased comparison of the H172 candidates. All interventions target
original one-card STANDARD and all new simulation here is SIX, not THREE.

## Hypothesis

H172's learned and far-duplicate openings lost more actual games than the
H126 champion despite preserving substantial physical opportunities. A
Simpson-style reversal could nonetheless occur in *seat-zero observable*
starting-hand strata: an opening losing overall may outperform H126 on
hands for which the designated first speaker privately knows a rank-1
absence, the base move's rank, and whether future duplicate collateral
exists. This is NOT permission to switch complete H126/H172 protocols
after dealing: that would violate the known opening-policy likelihood and
make the public Bayesian planner incoherent. A successful diagnostic must
be followed by implementation and independent evaluation of a **single**
preagreed conditional protocol, whose original physical posterior is
recomputed for the *conditional* rule.

## Preregistered measurement

Two independent disjoint seed blocks: **977400000..977400499**
and **978400000..978400499**, 500 physically dealt games per cohort.
One card per player each turn; SIX initially has five cards per hand.
Compare champion H126 against *fully playable*, properly conditioned
H172 learned+exact and far+exact complete-game policies on the SAME
original hands and with the SAME random seed convention. Group outcomes
by the existing H171 feature defined solely on seat 0's initial hand
and champion first action. Record per group: number of games, actual
wins, retrospective physically feasible after-round-three opening,
rescues/regressions, action-change frequency and specific replayable
seed witnesses. For controls, run the exhaustive independently coded
STANDARD FOUR/FIVE/SIX one-card invariants and skeptics. THREE is not
a research target in H174.

A nominal approximate paired 95% uncertainty halfwidth is reported
per group and is *descriptive*, not a simultaneous familywise
confidence bound. We will inspect all groups and arms, so no stratum
is a confirmed improvement after this analysis. Small strata are
especially suspect. No change to champion registry from H174.

## Unorthodox hypotheses ledger

- **Tested:** Overall inferior protocols may hide privately observable,
  legally exploitable conditional advantages.
- **Discipline:** Conditioning on seat 0's real own hand is legitimate
  for offline stratification; conditioning a *live player* on unseen
  opponent cards is forbidden.
- **Next experiment if promising:** Freeze a tiny conditional first-seat
  protocol, update the H122 exact physical-deal prior to that ONE
  conditional deterministic opening, and use fresh independent paired
  physical game seeds. Evaluate wins and conversion, not oracle ceiling.
- **Possible negative result:** No stable, sufficiently supported
  favorable stratum. In that case pursue earlier coordinated first-
  round shared-public codebooks instead of overfitting subgroup noise.

Reproduce after registered experimental jobs:
```
python -m unittest -v test_standard_four_five_six test_h174_conditional_conversion_six test_h172_selfconsistent_six
python h174_conditional_conversion_six.py 977400000 500 --audit 5
python h174_conditional_conversion_six.py 978400000 500 --audit 5
```
