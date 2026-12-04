# Gate-aware inverse-choice inference in FOUR STANDARD

## Theorem (soundness of the gate-aware ranked absence decoder)

Fix FOUR STANDARD, the reverse moving-owner clock (`step=-1`),
public rerouting (`reroute="all"`), horizon-one private monopoly
certificates, and the established late two-copy-target override.
Agree **before dealing** that a holder lacking current target `t`
may replace its ordinary play with the last remaining `t+1` only
when `shown[t]` lies in an agreed public set `G` and two copies of
`t+1` have already been publicly revealed. An already exhausted
current target `shown[t]==3` is treated alike in all compared gates
so that doomed-game transcripts remain identical to the predecessor.

Let `owner(v,t,r,A)` be the public clock assignment at round `r`,
using the public absence matrix `A` reconstructed from all **earlier**
reveals. From an attributed play `u` by player `p`:

* If `u<t`, then player `p` could not possess any currently assigned
  uncounted card. Such a card would outrank any obsolete card, and any
  private monopoly certificate can only choose an uncounted value.
* If `u>=t+1` and `u` is an ordinary rank action, then:
  - if `owner(u)==p`, player `p` lacked every smaller presently assigned
    uncounted value;
  - if `owner(u)!=p`, player `p` lacked **all** presently assigned
    uncounted values.
* The exception to those rank deductions is precisely when `u==t+1`,
  two copies of `u` were publicly spent **before this round**, and
  `shown[t] in G`. On this branch, the play may be a successor override
  chosen despite holding a lower ranked owned card. Suppress the unsafe
  rank deduction. No inference that the player lacks `t` is made.
* If `u==t`, the horizon-one private monopoly certificate or
  late target-plurality override may be responsible; do not infer any
  rank absence.

**Proof.** All possible non-ordinary overrides select exactly `t`
or (under the public gate) `t+1`. Outside those recognized actions,
the card is the first available card in the published ranked order.
A smaller assigned useful value would have ranked above an owned
useful selected `u`. Any assigned useful value would rank above an
unowned useful selected `u`, as well as an obsolete selected card.
The public owner map in round `r` depends only on deductions from
strictly earlier rounds. Induction on rounds establishes that those
deductions were sound, making the reconstructed public owner
map sound for the present deductions. All statements refer to
lack of cards *at the time of the reveal*, and remain true later
because hands only lose cards. QED.

### Important restrictions

This theorem depends on the **complete actual prearranged policy**, not
merely the idea of a ranked clock. It cannot be pasted into arbitrary
beacon, advanced Bayesian, early-return, or two-card policies.
A changed private override action can falsify earlier rank deductions,
as independently demonstrated for the original naive FOUR decoder in
Session 59. No one observes anyone else's hand during play.

## Reproducible implementation and skeptical checks

* `gate_aware_rank_four.py`: conservative inheritance, exact
  public-count-dependent successor exception, `policy(gate)`.
* `test_gate_aware_rank_four.py`: explicit counterexample history
  with the same revealed card but different **agreed gate**, plus a
  physical-card soundness check on **1,000 dealt games per gate**
  for four different gates. Tests use the canonical engine.
* [Dedicated skeptical and development workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47418833711).
* `frozen_gate_four.py` and its [prospectively frozen independent
  comparisons](https://github.com/udeudeude/solving-count-to-10/actions/runs/47419070735)
  against the already-established PrefetchAwareFour champion.
  The primary candidate, `atleast1`, was fixed before its new
  30,000-deal-per-cohort confirmation results were inspected.

A gain in the soundness/proof of public inference is **not** itself a
gain in terminal win probability. The latter requires separate
whole-game paired tests with complete physical legal one-card play,
unchanged public attribution, independent holdout seeds, and
rescue/regression witnesses. A sound inference that arrives too late
or is applied to a poor coordinated response can be worthless.
