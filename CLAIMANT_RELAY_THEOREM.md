# A publicly rotating target claimant is not the same as information use

## One-step relay vacuity in five-player STANDARD

The prearranged first-priority target owner in the five-seat cyclic opening is
\(\operatorname{owner}(t,r)=(t-1+r)\bmod 5\). In this game each player
starts with six cards. On a publicly stalled target \(t\), the next owner's
identity is already

\[
\operatorname{owner}(t,r+1)=
(\operatorname{owner}(t,r)+1)\bmod 5.
\]

**Theorem (winwise equivalence).** After any publicly confirmed failure of
the current claimant to hold target \(t\), replacing it with the next cyclic
seat, excluding all previously proven absentees, cannot change a win or
loss under this opening and its one-card compulsory rules.

**Proof.** Each consecutive stalled round assigns that same target to the
next seat of the five-seat cycle. In rounds zero through four, each seat
receives the target at most once. Consequently none of those nominated
seats can previously have been established absent for the *same* target,
and a one-step relay or skip policy selects exactly the existing cyclic
owner. The sole possible repeated assignment is round five back to the
round-zero claimant. Since the round-zero target was 1, the target must
still be 1 if that previous absence statement applies. Only five cards
can be revealed in round five, insufficient to complete all ten numbers.
The outcome is therefore a loss regardless of the selected card. QED.

The theorem does **not** establish equivalence for a two-step relay,
for different opening priorities, or for six-player BookSix, whose target
ownership schedule is asymmetric.

## Empirical cross-check and failure

A new public [claimant-relay implementation](claimant_relay_standard.py)
and [skeptical audit](test_claimant_relay_standard.py) preserve each player's
own hand, public attributable plays, and no after-deal communication.

Exploratory 10,000 paired deals per player count, seeds 117500000
(FIVE) and 117600000 (SIX), tested fixed target-first, public skip,
one-step relay and two-step relay.

Prospectively separate tests on **20,000 FIVE and 40,000 SIX** paired
deals, seeds 118500000, 118600000, 119600000, found:

| Count and comparator | Baseline wins | Policy wins | Paired change, approximate 95% interval half-width |
|---|---:|---:|---:|
| FIVE one-step relay | 6,107 | 6,107 | 0, exact winwise equivalence |
| FIVE two-step relay | 6,107 | 5,448 | **-3.295 +/- 0.433 percentage points** |
| SIX target-first, original book | 5,382 | 5,386 | +0.010 +/- 0.077 points |
| SIX one-step relay | 5,382 | 5,378 | **-0.010 +/- 0.110 points** |
| SIX two-step relay | 5,382 | 5,275 | -0.268 +/- 0.144 points |

The positive six-player development one-step result did **not** transfer
to untouched cohorts: the two 20,000-deal cohorts respectively gave 2,720
versus 2,708 and 2,658 versus 2,674. There are real rescues as well as
regressions. This is not evidence of a new champion.

Unorthodox hypothesis ledger H43: *Publicly coordinated replacement, unlike
naive backup, must improve target completion.* **Falsified as a general
claim.** The first-hop scheme is already the five-player cyclic schedule;
jumping over a seat sacrifices useful play, and the six-player asymmetric
replacement's estimated effect is near zero. Future public protocols need
to identify a new claimant using information predictive of **target
possession**, not merely identify the last claimant's absence. Otherwise
coordination is just changing a name on the same appointment book.
