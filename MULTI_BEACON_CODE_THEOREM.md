# Five error-free first-round 10 channels in six-player STANDARD

## New theorem (not a simulation)

Under the **fixed** RebalancedSix first-round ownership codebook

```
value:   1  2  3  4  5  6  7  8  9  10
owner:   0  4  2  5  1  5  5  5  2   3
```

**Theorem.** An unmodified first-round RebalancedSix player **p != 3**
can never reveal a 10, regardless of which legal five-card hand that
player holds. Therefore a preagreed, exceptional first-round 10 by
*any* of those five seats can act as a perfectly distinguishable public
codeword. Seat 3 is excluded because its ordinary owner-assigned play
can be 10.

**Proof.** The first-round certificate rule can select only values
1, 2, or 3, not 10. Otherwise the RebalancedSix rule selects a
currently useful *owned* number if one exists. For p != 3, 10 is not
owned, so this choice is never 10. If no owned number is held, all
five initial cards are useful (target=1) and the fallback is the
minimum card value in the five-card hand. For that minimum to be 10,
all five cards would have to be 10s, impossible because the deck has
only three 10s. These exhaust the decision rule. QED.

**Collision-tolerant information.** A 10 shown by seats 0 and 4 in the
same simultaneous round might collide as an attempted counting number,
but each revealed (seat, 10) remains publicly attributable. Thus the
two codewords are independently distinguishable. This is an
information-theoretic consequence of the user-specified attribution
rule, *not* a permission to communicate verbally or disclose hands.

## New legal two-codeword experiment

The original [BeaconYieldSix](beacon_yield_six.py) lets seat 0 encode
the precise assertion, 'I retained exactly one 1', by substituting 10
for its otherwise selected 1 under the frozen gate. Its second-round
relay, when the public target is still 1, guarantees that exactly
one 1 is played then.

The new [DualBeaconSix](dual_beacon_six.py) adds a **separate gate
for seat 4**: if in round 1 its ordinary choice is 2, it holds
exactly one 2, and it holds a 10, it chooses 10. The opening (4,10)
therefore proves that seat 4 retained exactly one 2. In round 2,
*only when the target is 2*, seat 4 plays the certified retained 2,
while the other five seats choose non-2 cards if their previous
selection was 2. Every other seat has four cards, and at most three
copies of 2 exist in the whole deck, so all have legal alternatives.
Exactly one 2 is revealed: target 2 advances to at least 3.

If the target is 1 in round 2, the first beacon, if activated, retains
priority. A seat-4 codeword in a stalled target-1 game is NOT claimed
to guarantee progression through 2: it merely remains a public signal.
All later rounds revert to the original simple BeaconYieldSix policy.
This creates no hidden-hand leak; each player uses only its own cards
and prior publicly attributed actions.

**A guaranteed local advancement is not an improved whole-game win
rate.** Sacrificing 10 instead of revealing 2 in the opening can
destroy simultaneous progress, and a second beacon may crowd out a
valuable opening action. The effect must be measured against the
already independently confirmed BeaconYieldSix baseline.

## Exact codeword opportunity count

**A second exact result:** the seat-4 private gate is eligible in exactly
**20,754 of the 142,506** possible physical five-card initial hands,
the same count as the original seat-0/1 beacon gate, by symmetry of their
single owned low-number values and certificate exclusions.

Choose the sole copy of 2 in 3 ways, then the remaining four cards
from the 27 non-2 cards, requiring at least one 10. There are
`3 * (C(27,4) - C(24,4)) = 20,772` combinations. Exclude the
9 cases with all three 1s and one 10, and the 9 cases with all three
3s and one 10: a certificate for 1 or 3 takes precedence over 2.
Thus the exact count is `20,772 - 9 - 9 = 20,754`, or
**14.5636%** of physical seat-4 hands. This is a *private trigger rate*,
not a probability of second-round target-2 rescue or a winning rate.

## Predeclared and independent comparison

Tests in [test_dual_beacon_six.py](test_dual_beacon_six.py) exhaustively
inspect the C(30,5)=142,506 physical hands for seat 4's impossible
ordinary 10. They also verify the conditional target-2 lock and
independent public one-card replay for four, five and six players.

Frozen experiment: [dual-beacon-six.yml](.github/workflows/dual-beacon-six.yml).
Development seed 197600000 (4,000 paired deals).
Independent, previously unused whole-game confirmation seeds
200600000 and 201600000, each 40,000 paired deals. All compare the
unchanged single-beacon policy against DualBeaconSix on identical
deals. Report wins, rescues, regressions, paired uncertainty,
representative defeats and successes. Do not interpret an empirical
gain until the jobs have passed.

## Independent outcome: no confirmed improvement

Both previously frozen 40,000-deal whole-game GitHub cohorts **passed**
their skeptical gate and canonical repository-engine comparisons:

| Seed start | BeaconYieldSix wins | DualBeaconSix wins | Rescues | Regressions | Paired difference |
| --- | ---: | ---: | ---: | ---: | ---: |
| 200600000 | 5,840 | 5,832 | 392 | 400 | -0.0200 +/-0.1379 pp |
| 201600000 | 5,673 | 5,695 | 417 | 395 | +0.0550 +/-0.1396 pp |
| **Combined 80,000** | **11,513** | **11,527** | **809** | **795** | **+0.0175 +/-0.0981 pp** |

The half-widths are approximate paired 95% normal intervals. The
separate cohorts disagree in direction, and the pooled interval
includes zero. Thus the **second perfect codeword is real, but its
whole-game advantage is not established**. Development's +0.300
points on 4,000 games was selection noise or at least not reproduced
at a useful magnitude; no champion changes. Note that rescues and
regressions greatly outnumber their net difference, so the two
strategies behave materially differently despite similar aggregate
success rates. First independent rescue/regression seeds are
200600015/200600023 and 201600272/201600106, respectively.

[Passing two-cohort confirmation](https://github.com/udeudeude/solving-count-to-10/actions/runs/47343130420).
The stronger next hypothesis is not merely to **add** codewords, but
to optimize jointly who is allowed to transmit and what other seats
will do in response, under an exact posterior and the actual cost of
lost first-round progress.

## Unorthodox ledger

**Codewords that collide without corrupting their message.** Unlike
radio transmissions, card-play collisions eliminate scoring *but not
the public attribution of who transmitted what*. A possible future
strategy can encode multiple private certificates in simultaneous
high-card sacrifices, then assign one known owner per number in
subsequent rounds. Multiple codewords still consume scarce cards,
and their simultaneous opportunity cost may swamp the benefits.
DualBeaconSix is a first falsifiable test, not an established champion.
