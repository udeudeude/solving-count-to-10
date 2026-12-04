# Ranked-action inference theorem and FOUR STANDARD improvement

## Rules, provenance, and distinction between proof and observation

The physical deck has 30 cards, three copies each of 1 through 10.
In STANDARD FOUR, FIVE, and SIX, each active player must reveal exactly
one card simultaneously. Opponent hands are private. Reveals retain their
seat attribution, and the public transcript is available between rounds.
A deterministic pre-game clock designates number owners each round,
with private numerical monopoly certificates overriding the clock only
inside a specified `horizon`. No new communication takes place after
dealing.

The prior `MovingClock.public_absences` inferred missing assigned
future numbers only when a player revealed an *obsolete* card.
The new `RankedAbsenceClock` additionally decodes *nonobsolete* plays.
The inference is about cards already absent from the player **at the
moment of the reveal**, and remains true thereafter.

## Exact theorem: rational action order is a public negative certificate

At round `r` with target `t`, let `O_r(v)` be the publicly reconstructible
assigned owner of number `v` at that moment. The agreed moving-clock
decision rule has the following action preference:

1. An available private monopoly-certified number `v` in the interval
   `[t, t+horizon)`, lowest first.
2. Owned numbers `v >= t`, lowest first.
3. Owned obsolete numbers, lowest first.
4. Unowned obsolete numbers, lowest first.
5. Unowned numbers `v >= t`, lowest first.

**Theorem.** If player `p` reveals `x >= t+horizon`, then:

* If `O_r(x)=p`, that player lacks every value `v` with
  `t <= v < x` and `O_r(v)=p`.
* If `O_r(x)!=p`, that player lacks **every** `v >= t` assigned
  to `p` in this round.

The pre-existing inference from obsolete actions still applies:
revealing `x<t` proves the player lacks every owned future value.

**Proof.** A card at least `horizon` beyond the target cannot be
selected by the certificate override, regardless of private holdings
or public depletion. Hence an eligible owned future card ranks
ahead of the announced card if `x` is unowned; if `x` is owned,
every *smaller* eligible owned future card ranks ahead of it.
Such cards therefore cannot be in the player's hand.
Obsolete cards likewise rank below every owned future card.
This uses only the announced card, current target, clock rules,
player identity, and prior public history. Card absence is monotone:
discarded cards are never reacquired. QED.

**Crucial exception.** Do not infer anything on a future reveal inside
`[t, t+horizon)`, because a private monopoly-certified high card
can legitimately outrank a lower owned number. The skeptical test
constructs precisely that adversarial case.

The proof applies to FOUR/FIVE/SIX independently of equal hand size.
The FOUR `RankedPluralityRescue` retains the previous champion's
late override (when holding at least two current-target copies);
this override only selects the *target*, which is within the protected
certificate interval at horizon 1 and therefore cannot invalidate
the new high-reveal deduction.

## Exhaustive physical opening audit

`rank_absence_exact.py` enumerates every legal count-vector opening
hand and weights each by the number of physical card subsets
`product_v C(3, count_v)`, totaling `C(30, hand_size)`.
It independently verifies that each newly inferred absence
really is absent from the hand after the public reveal.

| Variant, seat | Initial cards | Physical hand subsets | Hands with additional certified absence |
|---|---:|---:|---:|
| FOUR, seat 0 | 8 | 5,852,925 | 2,220,075 (37.9310%) |
| FOUR, seat 1 | 8 | 5,852,925 | 2,026,407 (34.6221%) |
| FOUR, seat 2 | 7 | 2,035,800 | 653,565 (32.1036%) |
| FOUR, seat 3 | 7 | 2,035,800 | 653,565 (32.1036%) |
| FIVE, seat 0 | 6 | 593,775 | 296,010 (49.8522%) |
| SIX, seat 0 | 5 | 142,506 | 80,730 (56.6502%) |

The seat-0 numbers are also equal to `C(27,h)`, because the
first-seat owner always plays an available 1 initially under this
horizon-1 clock; revealing anything else proves it has none.
These are exact **information-availability** frequencies, not
probabilities that the team wins or that information will be useful.

## Independent actual-game results

An independent Python reimplementation reproduced two local
FOUR development cohorts exactly with the repository source engine:
`307400000..307403999`, old 2,664 vs new 2,692
(+0.700 +/-0.379 percentage points), and
`308400000..308411999`, old 8,071 vs new 8,135
(+0.533 +/-0.219 points). Development results are not holdouts.

Then the code, mathematical proof and two *previously unused* 20,000-deal
FOUR validation cohorts were frozen. Original engine `game.play`
with `cards_per_turn=1` produced:

| FOUR STANDARD, paired cohort | PluralityRescue | RankedPluralityRescue | Rescues | Regressions | Gain, 95% half-width (percentage points) |
|---|---:|---:|---:|---:|---:|
| 309400000, 20,000 | 13,364 | 13,481 | 215 | 98 | +0.585 +/-0.173 |
| 310400000, 20,000 | 13,486 | 13,579 | 198 | 105 | +0.465 +/-0.170 |
| **Pooled, 40,000** | **26,850 (67.125%)** | **27,060 (67.650%)** | **413** | **203** | **+0.525 +/-0.1215** |

Confidence half-widths use the sample variance of paired differences:
`d=(rescues-regressions)/n`,
`s^2=((rescues+regressions)/n - d^2)*n/(n-1)`,
`half-width=100*1.96*sqrt(s^2/n)`. They measure deal-sampling
uncertainty, not global optimality. Both untouched cohorts agree in
direction. One rescued failure: seed `309400065`; a regression:
`309400070`. The champion is **not** pointwise better.

Under separate FIVE and SIX reverse-clock controls, the exact same
additional inference changed **zero wins and zero plays** on 5,000
previously untouched deals per count: 1,491/5,000 in FIVE and
476/5,000 in SIX, both unchanged. This is not a test against their
advanced computational champions. The probable structural explanation
is the **clock recurrence horizon**: a number's owner revisits the
same seat only after `players` rounds, whereas SIX has only five
rounds and FIVE's sixth is forced. In FOUR, the later owner revisit
can exploit earlier newly proved absences.

All four source-engine research jobs and skeptical checks passed
at [GitHub Actions run 47386498227](https://github.com/udeudeude/solving-count-to-10/actions/runs/47386498227),
including exact public-reveal physical-card audits during complete
games and independent count progression replay. This licenses
promotion of **RankedPluralityRescue** over the prior FOUR champion
within the tested protocol class. FIVE FifthFive (37.533%) and SIX
BestValueFourthSix (20.783% advanced) remain untouched.

## Exact cyclic-recurrence obstruction for FIVE and SIX

**Theorem.** For an `n`-seat clock whose round-`r` unrerouted owner
of value `v` is `(v-1-r) mod n`, whose absence deductions refer
only to numbers assigned to the revealing seat in that round,
and whose rerouting skips publicly absent seats, supplementing
obsolete-card deductions with the ranked-action deductions above
**cannot change any decision before round `n`** (zero-indexed).
Consequently, with 30 cards and one obligatory card per active seat,
it cannot change a FIVE- or SIX-player game's outcome at all,
assuming the same choice rule and no other new overrides.

**Proof by earliest divergence.** Consider any additional absence
`(seat p, value v)` established at round `k`. Its pre-reroute owner
in that round is `p=(v-1-k) mod n`, provided the two clock variants
have agreed up to that round. For this new absence to alter any
future owner assignment, the same seat `p` must be encountered
again as the unrerouted owner of `v` in some round `r>k`.
The congruence `(v-1-r) mod n = p` requires `r-k` to be a positive
multiple of `n`, so the earliest opportunity is `r=k+n`.
Until that point the new deduction cannot cause any reroute,
and all original inferences and all moves match by induction.
Therefore no first divergence occurs before `n`.

For SIX, hands have five cards and there are at most five rounds
`r=0..4`, all less than `n=6`. For FIVE, all hands have six cards:
the only possible owner-map difference starts at `r=5`, when each
active player has **exactly one card** and therefore no choice.
No differing action or win/loss is possible. For FOUR, initial
7/8-card hands leave discretionary moves after the first owner
recurrence `r=4`. QED.

The theorem is restricted to this cyclic owner schedule,
number-specific public absence inferences, the specified policy
priority, and obligatory one-card play. It does not rule out
a bespoke FIVE/SIX protocol that redesigns the ownership
schedule, changes what is inferred, or exploits the information
through a non-clock Bayesian endgame. It also does not say that
the absent-card information itself is uninformative.

## Limits and next hypothesis

The gain is modest in absolute terms, around half a percentage point.
Ranking-based negative certificates may be **very common** without
being immediately actionable. Do not mistake the number of valid
inferences for how much the team benefits from using them.

The next high-value experiment is a FIVE/SIX-specific ownership
schedule that lets proven absences influence decisions sooner
*without* destroying the anti-collision benefits of genuine rotation.
The wild hypothesis is an **echo clock**: selectively revisit some
numbers' designated owners after two rounds to make information useful.
A very small exploratory screen with many deliberately repeated
assignments suffered severe losses; hence selective rather than
universal recurrence must be tested against frozen variant champions.

This is a theorem about a *specified deterministic choice order*;
it is not valid for arbitrary teammates, for different certificate
priority rules, or for the three-player two-card variant without
a new proof. Recompute all negative-information likelihoods if the
prearranged opening changes.
