# When a truthful vacancy signal arrives too late

## Five-player cyclic claimant: an exact zero-value theorem

Consider five-player STANDARD, six cards per seat, six compulsory one-card
rounds, and the first four (indeed all six) choices of
`PublicInference(5, "cycle", "owner_certificate", 3)` unless an optional
rescue changes a play. A target number `t` has one publicly designated
claimant in round `r` (zero-based):
`owner(t,r)=(t-1+r) mod 5`. All five players remain active through round
five.

**Signal:** If the designated owner plays a number other than `t` in a
round with current target `t`, the deterministic policy guarantees that
the owner did not hold `t` at that time. (Its target-owner-first clause
preempts any private certificate.) This absence remains true, because
players only discard cards.

**Theorem.** On every physically legal deal, a policy change made *only*
when the **current** target owner had been previously proven target-absent
cannot convert a loss to victory or a victory to loss, provided all prior
rounds use the fixed cyclic base.

**Proof.** The current and an earlier claimant for the same target can
have the same seat only if their round indices differ by a multiple of
five. Since six is the maximum number of rounds, this requires the earlier
round to be 0 and the present round to be 5. The target in round 0 is
necessarily 1. For its earlier absence statement to apply now, target 1
must have persisted through five previous rounds: otherwise the public
count, which never decreases, would now exceed 1. At the beginning of the
last round the count is therefore still 1. Five players can reveal only
five numbers in their last round, so even with five distinct relevant
numbers they cannot supply all ten needed numbers 1,...,10.
Victory is impossible regardless of the last-round action. QED.

This theorem applies to a gate depending strictly on an absence of the
*currently designated* owner, not to shifting ownership proactively
after a different player's earlier miss or to arbitrary opening designs.
It also does **not** apply unchanged to the six-player asymmetric
`BookSix`, whose owners are not the simple five-seat cycle.

**Design consequence:** Perfectly truthful public signals can be
strategically worthless if the coordination protocol does not exploit
them quickly. The natural response is to redesign the public role
assignment *immediately on a missed target*, rather than authorize a
second claimant alongside the original owner.

## Independent exploratory falsification of naive authorization

[Study](authorized_rescue_standard.py) and
[independent physical-hand auditor](test_authorized_rescue_standard.py):
six backup rules tested against the fixed five-player and six-player
simple openings on 2,400 paired deals per count.
[Both verification and development completed successfully](https://github.com/udeudeude/solving-count-to-10/actions/runs/47281674586).

| Rule | FIVE wins (base 733) | SIX wins (base 322) |
|---|---:|---:|
| Current owner previously certified absent, backup needs one | 733 (no changed outcomes) | 322 (no changed outcomes) |
| Current owner previously certified absent, backup needs two | 733 | 322 |
| Any previous target owner certified absent, backup needs one | **648**, -85 wins | **312**, -10 wins |
| Any previous target owner certified absent, backup needs two | 721, -12 wins | 323, +1 win |
| Public stall alone, backup needs one | 648, -85 wins | 314, -8 wins |
| Public stall alone, backup needs two | 721, -12 wins | 324, +2 wins |

Unadjusted paired differences for FIVE's any-absent single-card backup
were -3.5417 +/-1.0712 percentage points; SIX's any-absent single-card
backup -0.4167 +/-0.3462. SIX's best +2/2400 result is not meaningful
as evidence of improvement, and cannot support promoting a candidate.
The design purpose was to test a genuinely different public permission
concept, not to claim numerical optimization from a six-rule screen.

The simple *backup overlay* can cause competing claims: it does NOT
silence the original codebook owner, who may still hold and play target.
This is an important limitation of the attempted coordination protocol.
The negative results reject the tested overlays, not all possible uses of
publicly certified target absence.

FIVE any-absent single-card backup rescue seed 116500003 and regression
116500001; SIX same policy rescue 116600087 and regression 116600111.
No hidden hands entered any player policy. Real hands were inspected only
by the independent test auditor, confirming all purported public absence
statements were sound.

## Unorthodox hypotheses ledger H42b

The surprising hypothesis was that *truthful public permission* would
allow safer rescues than unsolicited private plurality. The tests show
the naive dual-owner implementation fails. The theorem explains why the
more conservative 'current owner must be known absent' variant is
impotent under five-player cyclic ownership. **Next experiment:** replace,
rather than supplement, the designated target owner after a certified
miss; compare `PublicInference(..., "skip", ...)` and a unified
asymmetric-codebook rerouting convention against their own simple
references. If pairing with Bayesian specialists later, condition on the
actual new opening.
