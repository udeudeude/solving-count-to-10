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

## Independent results: all four codewords tested (completed)

[GitHub Actions 47353955335](https://github.com/udeudeude/solving-count-to-10/actions/runs/47353955335)
passed exhaustive skeptical checks and both previously untouched 40,000-deal
canonical one-card paired holdouts. No modified Bayesian continuation was
used. The new s=10 code **exactly reproduces** the independently confirmed
BeaconYieldSix on fresh full-game traces.

| Beacon value | Holdout A wins | Holdout B wins | Total / 80,000 | Paired difference vs 10 (95% half-width) |
| --- | ---: | ---: | ---: | ---: |
| 7 | 5,347 | 5,446 | **10,793 (13.4913%)** | **-0.5775 +/-0.1547 pp** |
| 8 | 5,461 | 5,621 | **11,082 (13.8525%)** | **-0.2163 +/-0.1514 pp** |
| 9 | 5,496 | 5,690 | **11,186 (13.9825%)** | **-0.0863 +/-0.1536 pp** |
| 10 (unchanged BeaconYieldSix) | 5,566 | 5,689 | **11,255 (14.0688%)** | reference |

Paired rescues/regressions relative to 10:
s=7 **1,764/2,226**; s=8 **1,822/1,995**;
s=9 **1,930/1,999**. For s=7 and 8, both cohorts independently
favored 10; the pooled losses remain significant even under a
simple three-comparison Bonferroni correction. For s=9, the confidence
interval includes zero. These results establish **that choosing a
numerically earlier but still immediately useless signal imposes a
measurable future-resource cost**. The four signal opportunities are
identical by the exact theorem, but the success probabilities are not.

This does **not** establish a universal ordering of all codewords or a
best possible signal protocol. Nor should the 14.0688% from these
particular 80,000 new deals replace the original separately frozen
BeaconYieldSix historical benchmark of 14.1825%. The original
advanced six-player champion is unaffected.

The 4,000-deal development screen already leaned similarly but was
insufficient: 7/8/9/10 won 512/545/538/552, respectively.
Fresh rescue/regression seeds include s=7 211600040/211600005,
s=8 211600040/211600005, s=9 211600040/211600002.
In holdout B s=7 had 212600020/212600095 and s=9
212600018/212600095. These are useful future failure replays.

**Hypothesis ledger outcome:** "Earlier high-card codewords might be cheaper
because they preserve 10": **rejected for 7 and 8 in this exact
opening**; unresolved for 9. A more promising direction is conditional
signaling only when the reserved card's marginal future matching
value is low. But any such changed book must be conditioned correctly
when deriving a Bayesian posterior. All four-, five-, six-player
STANDARD rules remain unchanged, including one card per active seat.

## Important causal limitation and frozen matched-hand study

**Correction to the preliminary resource-cost interpretation:** Equal
*probability* of activating a signal is NOT the same as activation on
the same *hands*. A seat that has a 7 but no 10 may signal 7 and not
10, while the reverse may hold on another physical deal. Therefore the
80,000-game headline differences, by themselves, show a **difference
between the complete protocols**, not a causal estimate of the cost of
discarding a particular number while holding all else fixed.

A new [diagnostic](high_beacon_mechanism.py) separately compares four
private hand strata for each s=7,8,9, defined by whether s and/or 10
would both activate on the actual seat-0 hand. These labels are used
**only in offline research**, never in decisions by other players.
There are exactly **6,849/142,506** possible five-card physical hands
where BOTH signal variants activate, for each s, since the sole 1
can be selected in three ways and the other four cards include at
least one of each signal value:

`3 * (C(27,4) - 2*C(24,4) + C(21,4)) = 6,849`.

On this matched stratum both variants necessarily produce **exactly
the same first-round target advancement and the same other-seat
first-round moves**; their subsequent histories and remaining high
cards differ. That isolates *downstream strategic consequences*
from differences in signaling opportunity, though it still does not
separate future resource scarcity from the public-history effects
of which number was revealed.

The separately frozen, previously unused [paired-strata workflow]
(.github/workflows/high-beacon-mechanism.yml) tests two 40,000-deal
cohorts, seeds 214600000 and 215600000, against a 4,000-deal
development at 213600000. It is **not yet a completed confirmation**.

## Matched-hand causal audit: completed, with two independent confirmations

[Mechanism workflow 47354547490](https://github.com/udeudeude/solving-count-to-10/actions/runs/47354547490)
**passed every job**, including exhaustive physical common-gate counting,
paired replay and two untouched 40,000-deal cohorts. The 10 reference
wins 11,411/80,000 in this *new* dataset, not the earlier 11,255.

The most informative stratum consists of the **3,862 or 3,843**
(depending on signal and sampled hands) deals where **both s and 10
are present** and seat 0 would ordinarily reveal its sole 1. Both
alternatives then signal with identical first-round target progress,
against identical other-seat first-round choices. Differing outcomes
can only arise downstream, from the spent card, remaining hand and
the publicly attributable record (including future certificate
decisions). Results:

| Signal s vs 10 | Common-gate deals | s wins | 10 wins | Paired effect (95% half-width) |
| --- | ---: | ---: | ---: | ---: |
| 7 | 3,862 | 525 | 703 | **-4.609 +/-1.444 percentage points** |
| 8 | 3,843 | 487 | 575 | **-2.290 +/-1.228 points** |
| 9 | 3,860 | 542 | 537 | +0.130 +/-1.177 points |

Both held-out cohorts independently favored 10 over 7 and 8 in
the matched group. In this controlled stratum **changing the signaling
high card (7 or 8 instead of 10) harms eventual victory**, despite
identical immediate advancement, strongly supporting a downstream
cost mechanism. For 9, no established difference.

The complete 80,000-deal stratification separates this common-gate
effect from differences in who qualifies:

| s | s-only gate: effect and n | 10-only gate: effect and n | both: effect and n | neither: effect and n |
| --- | --- | --- | --- | --- |
| 7 | -0.687 pp / 7,866 | -4.270 pp / 7,752 | -4.609 pp / 3,862 | +0.0116 pp / 60,520 |
| 8 | +3.100 pp / 7,709 | -4.594 pp / 7,771 | -2.290 pp / 3,843 | +0.0016 pp / 60,677 |
| 9 | +3.791 pp / 7,728 | -5.030 pp / 7,754 | +0.130 pp / 3,860 | 0 pp / 60,658 |

The four strata partition all 80,000 deals for each comparison.
Unconditional paired results in this independently repeated sample:
7 **-0.695 +/-0.154 pp**, 8 **-0.256 +/-0.151 pp**,
9 **-0.115 +/-0.153 pp**. Importantly, 8 and 9 help in
**s-only** hands but lose substantially in **10-only** hands;
7's downsides are already evident even when only 7 qualifies.

**Interpretation:** Equal marginal trigger frequency does not imply
equivalent signal opportunity on particular hands. The matched
substudy removes that confound and shows a real later-game harm
from using 7 or 8 instead of 10, but cannot isolate inventory cost
from differences in future public histories. The 9 codeword remains
unresolved at both levels. No promotion or blanket numerical
monotonicity theorem.
