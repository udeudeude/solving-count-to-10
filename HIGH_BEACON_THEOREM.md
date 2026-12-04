# Economical public beacons: four first-round codewords (2026-12-04)

## Exact construction (SIX STANDARD, first round only)

Under the *fixed* RebalancedSix opening, seat 0 owns **1** and no
other number. Its first-round certificate window contains only 1, 2
and 3. For any integer `s` in **7, 8, 9, 10**, an ordinary first-round
seat-0 action of `s` is possible ONLY when the hand's minimum is `s`.
There is no 1 in that hand and every card is at least `s`.

Before dealing, all six players agree on exactly one value `s`.
Modify seat 0's first-round decision in two ways:

1. If its ordinary selection is **1**, it holds **exactly one 1**, and
   it holds `s`, play `s` instead.
2. Otherwise, if the ordinary selection is `s`, play the *smallest
   available value greater than `s`* instead. This is always possible:
   the initial hand has five cards, and only three copies of `s` exist.

Thus an attributable opening `(seat 0, s)` can come **only** from rule 1,
and proves that player 0 retains exactly one 1. If the round stalls
at target 1, seat 0 plays that 1 in round two and the other five
players avoid 1. This provably advances to at least target 2 on that
branch. No discussion or hand exposure occurs after dealing.
All policy inputs are own cards, public target/history, seat and the
prearranged convention. The four values `s` are alternative protocols,
**not four simultaneous signals**.

## Exact opportunity and fallback counts (proof)

Physical five-card initial hands number C(30,5) = 142,506. For
each `s`, the set of potential signal hands is symmetric under
permutation of the ten values while maintaining the fixed target owner
and certificate rule: a sole 1 (3 choices), at least one `s`,
four other cards from 27 non-1 cards, excluding the hands where a
three-of-a-kind 2 or 3 preempts 1:

`3 * (C(27,4) - C(24,4)) - 18 = 20,754`.

The **same 20,754 opportunities** arise for every `s` in {7,8,9,10}.
This is a property of private hands and the codebook, not a statement
of realized win rates.

The number of potential naturally ambiguous fallback hands for `s`
is exactly

`C(3*(11-s),5) - C(3*(10-s),5)`,

treating combinations with fewer than five cards as zero. These
numbers are respectively **666, 120, 6 and 0** for s = 7, 8, 9, 10.
The fallback suppression removes **every** ambiguity, including the
rare natural nines. All are verifiable by exhaustively inspecting
the C(30,5) physical seat-0 hands.

**No first-round scoring cost from silencing the fallback alone:** A
six-player round can advance through at most six distinct numbers.
Swapping a first-round 7/8/9/10 for a different number at least 7
cannot change that round's count. However it changes the stock
available in later rounds, so it is not equivalent *over the game*.

## Unorthodox experiment: waste 7 instead of 10

The previously proven and confirmed BeaconYieldSix deliberately wastes
10 to certify the retained 1. But a 7, 8 or 9 can instead serve as a
zero-error public codeword with exactly as many eligible private hands.
This tests whether codeword **cost should be measured against future
matching possibilities**, not just nominal value.

[Implementation](high_beacon_six.py) and independent
[skeptical tests](test_high_beacon_six.py) compare all four alternatives
on paired physical six-player STANDARD deals. The s=10 variant must
reproduce the earlier BeaconYieldSix action for action. The
[predeclared workflow](.github/workflows/high-beacon-six.yml) has
development seed 206600000 (4,000 deals) and independent holdouts
211600000 and 212600000 (40,000 paired deals each). All four
predeclared arms are compared on the same seeds, no winner selected
by peeking at holdouts. Report rescues, regressions, paired 95%
uncertainty and failure examples. These are *simple* protocols, not
Bayesian advanced champions; any modified opening requires a
correspondingly modified posterior likelihood.

## Unorthodox hypotheses ledger

- **Waste an earlier still-useful number to transmit a private certainty:**
  proved signal validity and equal eligibility; terminal advantage or
  disadvantage **to be tested**, not assumed.
- **Removing a rare, otherwise harmless fallback creates a perfect
  communication channel:** proved for 7,8,9,10 in the frozen six-player
  first-round book. The fallback change is immediately score-neutral,
  but need not be whole-game neutral.
- **Simultaneous count and information costs differ:** the codeword
  itself cannot count in round one, yet using it rather than 1
  fundamentally changes collision odds; future-match damage varies
  by codeword value. Empirical question.

A positive finding in this experiment cannot be imported to FOUR or
FIVE without separate complete variant-specific evaluation.

## Information-theoretic obstruction: not two reserved symbols at one seat

Suppose a single five-card seat attempts to reserve **two distinct**
opening card values `a` and `b`, neither equal to 1, so that playing
*either* value would publicly certify retaining a 1. There are three
physical copies of each value. It is possible for that seat to receive
five cards chosen entirely from the six cards bearing `a` and `b`.
The seat then has **no 1** and MUST play either `a` or `b`. Therefore
at least one of these two codewords produces a false certificate on
that hand, regardless of what deterministic or randomized strategy is
used. This is an exact impossibility theorem for two universally
zero-error card-value signals at the *same seat* (if both mean
"I retain a 1" without side conditions). It is not a bound on
time-sequenced or context-dependent codebooks.

The previously proved five independent **seat-specific** 10 channels
also have a shared physical resource bound: only three tens exist.
Across the five eligible seats, at most three can emit a 10 in the
same round. Their joint simultaneous signaling pattern therefore
has at most `sum(C(5,k), k=0..3) = 26` distinct subsets, rather than
all 32 subsets of five bits. The nominal simultaneous subset-code
capacity is bounded above by `log2(26) = 4.70044` bits, and actual
private gates reduce the attainable information further. This
does not invalidate zero-error decoding of any transmitted codeword.
