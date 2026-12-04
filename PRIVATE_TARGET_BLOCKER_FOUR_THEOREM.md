# FOUR private target-monopoly blocker: a sound, pointwise safe correction

2026-12-04. ONE simultaneous card per active player. Physical deck:
three copies each of the values 1 through 10.

## Exact fatal-discard proposition

Let the current target be t, and let a player have *every* still-hidden
copy of t in their own hand. This is decidable from that hand and the
public transcript: hand.count(t) = 3 - publicly_shown[t] > 0.

Suppose the policy instead proposes to play the last physical copy
of a higher number v > t (exactly two v already publicly spent).

If the player reveals v, no other player can reveal t. The counting
frontier cannot leave t in this simultaneous round. Hence v cannot count
now. No later round can count v, because it has no copies left.

**Therefore the original action makes eventual victory impossible.**
Replacing it by t is pointwise non-regressive, no matter what the
subsequent choices or other simultaneous plays would be.

Furthermore, the replacement t is guaranteed to appear exactly once:
the actor has every surviving t, and nobody else possesses any. It
therefore guarantees advancing at least through t this round.

This is a private numerical-monopoly *blocker* certificate, stronger
than simply knowing an assigned player should play t. It identifies
a provably losing action that can be corrected without calculating
a Bayesian posterior.

## The notable FOUR decoder exception

The earlier sound FOUR early shield uses a ranked inverse-choice
decoder: when a player reveals some high future card, observers may
infer that the player lacked more preferred assigned cards. In general,
adding an override makes such deductions unsound, as previous physical
audits demonstrated.

The new [PrivateTargetBlockerFour](private_target_blocker_four.py)
is designed to avoid this hazard: **its only newly emitted symbol is
exactly the current target**. The existing
[PrefetchAwareRankedClock](prefetch_aware_standard.py) already makes
*no* rank inference from a current-target reveal: its inverse-rank
branch requires the revealed card to be at least target + horizon,
with horizon = 1. Consequently:

1. When the new override fires, its target reveal generates no
   incorrect ranked absence claim.
2. When it does not fire, the action is exactly that of the previously
   verified sound early-shield policy, including its own conservative
   ambiguity guard.
3. Induction over attributed public rounds preserves all ranked
   absence facts even after the new override changes histories.

The guarantee is scoped to the fixed preagreed FOUR policy and its
current target/horizon. This is **not** a general license to graft
arbitrary information signals onto the ranked decoder.

## Empirical protocol

[Reproducible workflow](.github/workflows/private-target-blocker-four.yml)
predeclares a 10,000-deal development cohort (415400000) and two
independent frozen 25,000-deal confirmation cohorts (416400000,
417400000). Every deal is paired against the sound early shield and
both the prior WitnessedPrefetchFour and the higher-scoring but
potentially unsound raw shield. Source-engine physical replay and
sampled exhaustive per-round checks of all public absence claims
provide implementation skepticism.

Do not infer positive terminal impact from the theorem. Paired
rescues/regressions and actual holdout outcomes determine promotion.

## Wild ideas ledger

- **An alternate move can be guaranteed to advance a needed target,
  despite containing no knowledge of teammates' hands.** Proved when
  the actor owns all remaining target copies.
- **A new private override necessarily destroys truthful public
  inverse-choice deductions.** False if every *new* signal uses a
  previously inference-neutral symbol.
- **A mathematically safe correction necessarily improves observed
  terminal win rate.** Hypothesis: the safeguard may be so rarely
  triggered that all large holdouts remain unchanged.
