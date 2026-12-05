# An impossible opening 9, and the hidden cost of public absence deductions

## Scope and frozen policies

Hunter's Count to 10 STANDARD uses thirty physical cards, three of each
integer 1..10; in FIVE and SIX exactly one card per active player is
revealed simultaneously. The preannounced advanced reference is
`actual_shield(n)` in `policy_conditioned_posterior.py`.
All playable choices below use only the chooser's own hand,
the public attributable transcript, their seat, and the agreed policy.
No player gets any other private hand, no table talk after dealing.

## Theorem 1: forbidden opening action

Under the current FIVE advanced reference, seat **4** cannot naturally
open with 9. Under the current SIX advanced reference, seat **3** cannot
naturally open with 9.

**Proof.** In FIVE the initial public target is 1 and the fixed rotating
rank grants seat 4 ownership of numbers 5 and 10. Its fallback ordering
places every other available number below 9 ahead of 9; selecting 9
would require a six-card hand consisting entirely of 9, impossible when
only three copies exist. The private certificate extension only advances
values 1..3 at this stage. The shield has no first-round intervention
because no cards have previously been discarded.

In SIX the frozen `BookSix` row-zero table grants seat 3 ownership of
10, and all available numbers below 9 outrank an unowned 9.
A five-card hand cannot consist exclusively of 9, either. Its
certificate extension similarly covers only 1..3, and the early
shield cannot act with zero public discards. The code's exhaustive
independently weighted enumeration tests every legal local multiset.

The physical number of triggering own-hand outcomes (the original
reference plays 1; exactly one 1 and at least one 9 are present) is:

| Variant | Sender | Triggering physical hands | All own-hand subsets | Trigger probability |
| --- | ---: | ---: | ---: | ---: |
| FIVE | 4 | 35,055 | 593,775 | 5.9038% |
| SIX | 3 | 13,905 | 142,506 | 9.7575% |

The counting formula for a local multiset with multiplicities `m_v`
is the product of `C(3,m_v)`, and the sum of all legal local weights
equals `C(30,30/n)`. The previous TEN codewords and their exact
counts are in `FORBIDDEN_OPENING_BEACON_THEOREM.md`.

A publicly attributed 9 from the frozen sender is thus an
**unambiguous certificate** of deliberate signaling and private
retention of exactly one 1, with no erasure token.

## Theorem 2: an opening 9 or 10 is necessarily wasted

The opening target is 1. For 9 to count, 1 through 9 must each
be revealed exactly once in that round; for 10, 1 through 10.
Only five or six cards are revealed in the corresponding STANDARD
variants. Therefore neither 9 nor 10 can score in the opening, even
if it does not collide. The deliberately signaled card is an
irreversible expenditure of a future high card. This is proof of
an immediate cost, **not** a proof of reduced full-game success.

## Theorem 3: the five-player round-two absence trap

If the target remains 1 after round one, the reference FIVE
`PublicInference(5, "cycle", "owner_certificate", 3)` chooses
seat `(1-1+1)%5 = 1` as public round-two target owner.
Under its original rule, that owner must play 1 whenever it
holds 1; a non-1 play is consequently interpreted as a
certificate that this owner lacks 1.

The *nine* beacon sender is seat 4, not seat 1. Forcing all peers
to avoid 1 in round two can make seat 1 reveal a non-1 while
retaining 1, falsifying that inference. The new protocol instead
**exempts seat 1** and lets it make the exact original policy choice.
Consequently a signaled second-round 1 can collide with seat 1's
own 1. Unlike the prior FIVE TEN signal from seat 1,
the nine scheme has **no guaranteed next-round advance**.
The loss of a guarantee is the cost of preserving the old public
inference. The protocol never pretends a collision-free relay.

SIX has no corresponding `PublicInference` owner-absence
decoder in its frozen `BookSix` reference. On a genuine SIX
nine beacon and a stalled target 1, every other player can avoid 1
legally in round two: each retains four cards, but at most two
copies of 1 exist outside the sender. The sender retains and
reveals its unique 1. Exactly one 1 appears and the target advances
beyond 1. This theorem does **not** imply a victory-rate gain.

## Important inherited limitation and skeptical policy checks

The FIVE `FifthFive` round-five Bayesian best response can
deliberately depart from the underlying target-owner convention.
Therefore the simple `PublicInference` owner's absence
certificate need not be true **after the late specialist's
round-five intervention**. This may occur even without a
nine beacon. Tests restrict the *opening-policy invariant* to
the four-round prefix in which it is relied on; the late
posterior is checked separately against the actual full
altered reference policy and the physically true deal.
Any stronger claim of all-round absence soundness would be wrong.

Experiments: `nine_forbidden_beacon.py` compares an incumbent,
the existing TEN relay, a NINE codeword without relay, and
the NINE relay against identical physical seeds separately for
FIVE and SIX. Each model rebuilds the correct-policy posterior;
the outside auditor separately verifies original-engine counting,
public-action legality, and actual-world support.
Development outcomes are exploratory; any promotion requires
preregistered untouched independent holdouts.

## Unorthodox hypothesis ledger

* **H78: a cheaper high-number beacon.** Opening 9 instead of 10
  saves a 10 but spends a 9. Could improve complete games, or
  simply exchange one irreplaceable resource for another.
  Empirical status: [three independent workflow jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47488572496). On DEVELOPMENT pairs, FIVE n750 incumbent 275 versus NINE raw 266 and owner-safe NINE relay 263; SIX n500 incumbent 94 versus NINE raw 90 and NINE relay 93. FIVE had 50 genuine beacon openings and 8 owner-exempt 1 collisions; SIX had 53 beacons and 24 guaranteed target advances, without increased wins. No larger holdout is warranted on these observations. The independent [400-deal late-absence skeptic](https://github.com/udeudeude/solving-count-to-10/actions/runs/47488676635) showed 3 false late owner-absence assertions in baseline and 7 under NINE, all first after the fourth-round prefix. The old cycle-owner rule does not use these false sets to choose an owner, but future policies must not treat them as sound.
* **H79: channel reliability is insufficient.** An impossibly
  coded signal may be certain, while an action-based
  *negative inference* makes coordinating the response
  incompatible with the incumbent decoder. The FIVE
  owner trap is a theorem, not a simulation speculation.
* **H80: progress is not monotone in victory.** A signal that
  guarantees target 1 next round still spends a high card
  and may delay useful first-round counting. Independently
  observed TEN FIVE holdouts show 283 guaranteed relays,
  110 rescued games, 128 regressed games across 10,000 deals.
  The -0.180 +/-0.302 percentage-point difference is
  statistically inconclusive, but rejects declaring the
  method improved merely because it guarantees local progress.
