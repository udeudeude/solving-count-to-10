# Exact first-round target-reservation theorem

## Why one privileged claimant cannot monopolize the target

Consider FIVE or SIX STANDARD with three physical copies of each
number 1 through 10, dealt in equal-size hands: six cards per player
in FIVE, five per player in SIX. All players must reveal exactly one card
in every round in which they have cards. The first public target is 1.

Under [ClaimantRelay with nonowner_target_last=True]
(claimant_relay_standard.py), the nominated target owner gives 1
unconditional priority when held, *except* a different player may
privately certify that all three physical 1s are in their own hand.
Every nonowner ranks 1 after any other held unowned future card.
There are no obsolete cards in round zero, and each player holds at
least five cards.

**Lemma.** A nonnominated player plays 1 in round zero if and only if
they have all three copies of 1.

**Proof.** If a nonowner holds all three copies, 1 is privately certified,
so their certificate-first rule selects 1. Otherwise, a nonowner
holding a 1 also holds at least four cards of other values. Any owned
future card or a certified other number preempts 1. If neither exists,
the fallback puts every other future card before the nonowned target 1.
A nonowner lacking 1 obviously cannot play it. QED.

**Theorem.** Under this strict first-round policy, number 1 is revealed
exactly once if and only if either the nominated owner initially
holds at least one 1, or all three 1s start in a single nonowner's hand.
These events are mutually exclusive.

Let \(n\) be the number of players, \(s=30/n\), and
\(\binom ab\) the binomial coefficient. The exact probability
that the first target can advance is

\[
P_{\rm strict}(n) =
1-\frac{\binom{30-s}{3}}{\binom{30}{3}}
+(n-1)\frac{\binom{s}{3}}{\binom{30}{3}}.
\]

The first term after 1 subtracts all physical deals in which the
designated owner has no 1. The last term restores those where a
nonowner has a genuine triple-copy certificate. All positions of
the three identical-value cards among 30 dealt slots are equally
likely, so the formula is exact, not simulation.

| Players | Designated owner has no 1 | Strict policy reveals exactly one 1 |
|---|---:|---:|
| FIVE (six cards per seat) | 2024/4060 = **49.8522%** | 2116/4060 = **52.1182%** |
| SIX (five cards per seat) | 2300/4060 = **56.6502%** | 1810/4060 = **44.5813%** |

A fully independent [exhaustive test]
(test_first_round_target_theorem.py) checks the equivalent condition
over **all 4,060 physical placements of the three 1s** in 30 shuffled
deck positions, for each player count; other cards are filled in
deterministic legal order. It is not a replacement for the proof.

## The surprising comparison

An additional separate 50,000-deal paired first-round diagnostic
using the established simpler policies, seeds 123500000 (FIVE) and
123600000 (SIX), found:

| Count | Baseline reveals one 1 | Target-last reveals one 1 | Paired difference |
|---|---:|---:|---:|
| FIVE | 26,039 | 26,034 | -0.010 +/-0.541 percentage points |
| SIX | 22,334 | 22,124 | -0.420 +/-0.628 percentage points |

These differences are **inconclusive**. Yet independent 20,000-deal
whole-game comparisons show the strict policy loses **2.190 +/-0.664**
and **2.000 +/-0.562 percentage points**, respectively. It would be
incorrect to attribute that larger loss solely to failure to progress
the first target. The policy also changes the surrounding numbers
revealed, which changes immediate consecutive runs and remaining
cards in later rounds. **First-target progress is not a sufficient
statistic for the probability of eventual victory.**

An explicit six-player regression witness is seed 121600004:
BookSix's first six plays are [3,2,1,10,5,4], progressing immediately
from target 1 to target 6. Strict target-last changes the third seat's
1 into 2, giving [3,2,2,10,5,4] and leaving target 1 stalled.
An explicit strict rescue (seed 121600009) reverses this: suppressing
an accidental duplicate 1 allows immediate progress to 7.

## Limitations

The exact probability theorem is only about the **first** target in
the explicitly defined strict policy. The empirical differences
are comparisons with the unmodified simple FIVE cyclic and SIX BookSix
openings, not direct attacks on the established Bayesian computational
champions. No opposing hidden hands are consulted during policy play.
