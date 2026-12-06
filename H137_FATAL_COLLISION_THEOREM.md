# H137: How many players must change their cards to avert a PUBLIC fatal rank?

## Prospective experimental question (exploratory, not championship holdout)

Given a legal, publicly attributable opening under the already-confirmed
4-, 5-, or 6-player STANDARD champion, find the FIRST round at which all
three physical copies of an as-yet-unpassed number have become public.
That is an irreversible proof of failure, regardless of the remaining hands.

At the beginning of that same simultaneous round, retain **all but one**
player's actual choice; allow that one player to choose any other distinct
rank physically present in their own hand at that instant. Compute the
target's true simultaneous unique-rank advance and then check the complete
post-round public depletion certificate. If a suitable action exists, label
the event degree one. If not, exhaustively allow **two** seats to change.
If none, label it degree three-or-more or physically unavertable; we make
no claim whether three would suffice. Record both the number of newly
publicly played cards responsible for each first-death rank (one/two/three)
and the first death round.

This **uses the actual hidden hands as a research-only counterfactual**.
It is not a legal action-recommendation algorithm, a training label that
may be passed to a player, or a full-game rescue oracle. Any new live
protocol inspired by these results must be tested separately with only
public history plus the acting player's own hand, no after-deal messages.

## Finite proof of the exact local bound

1. At a fixed round, the original simultaneous moves and all earlier
   public moves are known to the offline auditor. They determine the
   starting target and public rank multiplicities.
2. Any altered seat must choose exactly one distinct rank from its own
   residual physical hand. Enumeration of all such alternatives for
   each individual seat exhausts every one-seat legal intervention.
3. If none succeeds, enumeration of each unordered seat pair and
   Cartesian product of their alternative ranks exhausts every legal
   exactly-two-seat intervention.
4. Success is defined only as absence of a public missing-future-rank
   certificate after recalculating the simultaneous target update.
   Hence a returned degree of one or two is exact *for this defined
   limited intervention*, and a returned three-plus excludes all one-
   or two-seat repairs under fixed earlier and other-current plays.

This **does not prove a repaired play could eventually win**; it also
does not prove the present policy's earlier moves were unavoidable.
If the first death is a result of one recently played card, a unilateral
repair is plausible but not automatic, because alternate cards could
destroy another necessary rank. If three cards collide on one number,
one changed card might prevent exhaustion despite three contributors.

## Frozen reproducibility and skeptical checks

Implementation: [h137_fatal_collision_standard.py](h137_fatal_collision_standard.py).
Independent brute enumerator and source tests:
[test_h137_fatal_collision_standard.py](test_h137_fatal_collision_standard.py).
[GitHub Actions workflow](.github/workflows/h137-fatal-collision-standard.yml)
has all original physical and source-validation prerequisites.

Two independent, disjoint n2,000 seeds per variant (12,000 physical deals total):
FOUR 871400000/872400000, FIVE 871500000/872500000,
SIX 871600000/872600000. Every source engine trace prefix is independently
audited for the first 30 physical deals of each cohort. The skeptical
suite independently enumerates every legal one/two-seat adjustment on
originally dealt small sampled cases. A new champion cannot be promoted
from H137: it is a physical diagnostic, not a playable contender.

## Unorthodox hypotheses, recorded before examining cohorts

- **H137a (collision concentration):** simultaneous exhaustion of
  multiple remaining copies, rather than one last-copy expenditure,
  dominates some larger-group fatal events. Falsifiable from contributors
  histogram by count and round.
- **H137b (low repair degree):** counterintuitively, even a fatal
  three-copy collision can often be fixed by just ONE changed card.
  Exact offline measurement can support or refute, but a legal
  decentralized signaling or veto convention remains to be invented.
- **H137c (causal bottleneck):** the public round of first doom may be
  late for FOUR yet early for SIX, with different policy interventions
  needed rather than transferring one four-player rule to all groups.

Each is a hypothesis, not a result at the time of freezing. Mathematical
proof covers only the finite enumerator's local result, not any expected
win-rate improvement. Official champions H129/H127/H126 remain unchanged.
