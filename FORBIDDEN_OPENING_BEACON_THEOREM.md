# A genuinely forbidden opening action is a public certificate without erasures

## Source rule and exact structural fact

The STANDARD deck contains three labeled copies of each value 1 through 10.
FOUR/FIVE/SIX teams see privately held cards and publicly attributable
simultaneous plays, with no speech or hand reveal after dealing. The claims
here concern **FIVE and SIX**, each with equal initial hands (six/five
cards), and the exact current prearranged advanced shield policies.

At the **opening** with target 1 and empty public history:

* FIVE seat **1** under the advanced shield cannot naturally reveal 10.
  In the inherited `PublicInference(5,"cycle","owner_certificate",3)`
  book, the initial value-1 target owner is seat 0, not seat 1. Seat 1
  prioritizes its owned future 2/7, then other future values in ascending
  order; the only private certificate exception prioritizes values 1..3.
  Because a six-card hand cannot consist solely of the at most three
  available tens, some value below ten exists and outranks 10.
  Neither early shield nor private blocker changes the opening action,
  because both require two already-discarded copies of the intercepted
  value, whereas the opening history has no discards.
* SIX seat **0** under the advanced safe shield also cannot naturally
  reveal 10. The `BookSix` opening gives seat zero ownership only of 1,
  followed by increasingly ranked unowned values. A five-card hand
  cannot consist solely of three 10s, and the first-round private
  certificate exception only prioritizes 1..3. With zero public
  discards, the advanced safe shield cannot intercept an action.

This is a finite **exact statement about those particular source
policies**, not a universal claim about playing Count to 10. Do not
transfer the certificate to another opening table without re-proof.

## Independent exhaustive physical census

A source-code-aware proof is independently cross-checked by
[forbidden_opening_census.py](forbidden_opening_census.py):
enumerate every locally possible ordered-multiset FIVE h=6 / SIX h=5
hand, reject hands with four copies of one number, and weight each by
the number of physically labeled copies represented, namely the
product of C(3, count(v)). These weights sum exactly to C(30,h).

The exhaustive counts:

| STANDARD | Seat | Natural attributed 10 | Weighted signal-eligible physical hands | Total physical hands | Trigger probability |
| --- | ---: | ---: | ---: | ---: | ---: |
| FIVE | 1 | **0** | **35,199** | 593,775 | 5.928% |
| SIX | 0 | **0** | **20,754** | 142,506 | 14.563% |

The trigger is specifically a natural opening action 1, exactly one
physical 1 in own hand, and at least one physical 10 in hand. The
census establishes *counting and zero natural 10 support* for the
frozen source policies, not an independently proven victory-rate gain.
[Exact separate jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47483685084).

The FIVE higher-probability seat **0** has an even larger potential
trigger (114,678/593,775), but it is *not* used here. The FIVE book
would treat the target owner's non-target opening as proof that they
lack 1; our signal deliberately retains 1, making that public negative
inference false. Choosing nonowner seat 1 sacrifices signal capacity
to preserve the original public absence inference. SIX BookSix has no
such target-owner-negative-information decoder at its opening.

## One-sided zero-error beacon theorem

Preannounce the sender seat described above, and signal symbol 10.
On round one the sender plays 10 *only if* its ordinary advanced
reference would play 1, it holds exactly one 1, and it owns a 10.
On all other hands it makes the unchanged ordinary move.

Because the ordinary opening can never choose 10 for that seat, the
publicly attributed 10 can **only** result from the deliberate trigger.
All players can infer the sender retains exactly one 1. No receiver
ever reads an unplayed opponent hand. All other first-round actions
are unchanged; there are **no erasure sentinels or forced counterfeit
suppression actions**.

If after round one the target remains 1, the sender plays its retained
1 and each other player avoids 1. All other seats have respectively
five (FIVE) or four (SIX) cards after the opening. There are at most
two physical 1 cards outside the sender, so no opponent holds only 1.
Each has a legal alternative, and exactly one 1 appears simultaneously.
The target necessarily advances beyond 1. This conditional progress
guarantee is exact, but no whole-game victory guarantee follows.

If target advanced already, everyone simply follows the stipulated
reference, with the one 10 consumed early. The 10 is a future resource
and may be strategically expensive: no overall no-regret theorem applies.

## Posterior compatibility and falsification

The playable [policy](forbidden_opening_beacon.py) makes all opening
choices from **own hand and attributed public actions only**. For
terminal decisions it wraps the **actual** beacon reference in
`ConditionedFifth` or `ConditionedSpareSix(high)`, so the outer
Bayesian posterior tests hypothetical openings under the same changed
protocol. The outside auditor alone checks full physical ground truth,
including EVERY different opening, for posterior support.
[Tests](test_forbidden_opening_beacon.py) and
[development workflow](.github/workflows/forbidden-opening-beacon.yml)
verify source engine legality, the exact natural-action support and
separate FIVE/SIX paired games.

It is crucial not to attach a stale fifth/sixth posterior from the
original opening to the changed opening. Even a plausible numeric
normalization does not imply the true deal is supported. Exact
conditional progress and exact a-priori signal frequencies are
mathematical facts, **not proof that this beacon improves winning
probability**. Full-game development and independent untouched
holdouts must be evaluated separately.

## Wild hypothesis ledger

* **H75 (erasure-free signaling)**: choose a symbol the inherited exact
  opening cannot naturally emit; signal without sacrificing alternate
  ordinary cards merely to suppress false codewords. **Mechanism proved**.
* **H76 (maximal signal rate is not optimal)**: the larger 19.31% FIVE
  seat0 candidate could be less useful than the smaller seat1 candidate
  because it corrupts the inherited sound target-owner absence decoder.
  This risk is a precise logical obstruction, not yet a paired
  victory-rate comparison.
* **H77 (public information can be costly despite zero errors)**: early
  deliberate expenditure of a future 10 might decrease wins even when
  next-round 1 is guaranteed. Requires empirical paired tests.
