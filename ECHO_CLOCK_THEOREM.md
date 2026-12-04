# Early-recurrence clocks and the hazard of synchronized scarcity responses

## Scope and rules

These are **FOUR, FIVE and SIX STANDARD** games, with three physical
copies of each number 1 through 10, one simultaneous obligatory card
per active seat, publicly attributable past plays, and no speech or
hand revelation after the deal. Unequal FOUR hands (8/8/7/7) are
respected. `short_return_standard.py` uses the original `game.play`
engine and `RankedAbsenceClock` as its source of action-ranked evidence.

The current established computational strategies are
RankedPluralityRescue (FOUR), FifthFive (FIVE), and BestValueFourthSix
(SIX). This study tests a **simpler ownership-clock family** and
does not propose replacing the latter two advanced Bayesian champions.

## A general soundness theorem for nonlinear ownership

Let `O_r(v)` be *any* ownership schedule reconstructible from the
public transcript and agreed pregame conventions. A player prioritizes
its owned nonobsolete values in increasing order, except for a
private monopoly-certified number in `[target, target + horizon)`.
If it reveals a value `x >= target + horizon`, then:

- When `O_r(x)=p`, every smaller, nonobsolete number assigned to `p`
  at round `r` was absent from `p`'s hand at that moment.
- When `O_r(x) != p`, every nonobsolete number assigned to `p`
  was absent from `p`'s hand at that moment.

The proof is by action-ranking contradiction. Such a card, if held,
would outrank the observed reveal, and `x` cannot have been selected
through the certificate override. Because hands only shrink, the
absence remains true in later rounds. Unlike the prior cyclic
recurrence theorem, the proof **does not require a linear clock**.
The skeptical source-engine audit checks every reported absence
against private hands, *outside* the policies, on completed physical
games. The early-return changes only the publicly fixed schedule,
not the privacy model.

## Constructive early return

For a nonlinear **echo02** schedule the successive ownership offsets
are `(0,-1,0,-2,-1,-3,-2,-4)`. For any value governed by the
echo schedule, the original owner at round 0 returns at round 2,
rather than at round `n` for a linear reverse clock. Therefore
the previous no-effect-before-`n` obstruction no longer applies.

The `window=0` experiment changes only the **current target** owner;
all other future-number owners continue rotating normally.
The `window=-1` experiment echoes **all** uncounted values.
This isolates the value of rapid information reuse from the cost
of disturbing established collision-avoidance assignments.

A second experimental schedule, `echo03`, uses offsets
`(0,-1,-2,0,-3,-1,-4,-2)`. The obsolete-only inference is
the explicit control, with the same ownership offsets but without
the newer ranked-action absence inference.

## Counterintuitive competing hypothesis: a scarcity stampede

A natural-sounding strategy is: when publicly known missing-target
certificates identify one or two other seats lacking the current
target, any player holding that target should play it even if not
its appointed owner. `ScarcityClaimClock` models this **locally legal**
behavior. It does not read other hands.

**Proof that the certificate is insufficient.** With three physical
copies, knowing that seat A lacks number `v` does not imply any
particular other seat is the unique holder. Two other seats may each
hold `v`. If both independently invoke the same override, `v`
collides and does not count. Even when two seats have been ruled out,
several remain eligible in five- or six-player play. Thus the rule is
not a monopoly certificate and cannot guarantee a safe action.

This is a distributed coordination pathology: equally legitimate
private inferences can trigger simultaneous, destructive moves.
The numerical effect on terminal victory is an **empirical question**.

## Exploratory findings and validation discipline

A separate small local Python shadow implementation screened these
conventions before the repository-source test was frozen:

| STANDARD variant | Deals | Reverse owner baseline | Example echoed rank-based result | Scarcity threshold-one result |
|---|---:|---:|---:|---:|
| FOUR | 1,200 | 801 | 718 (echo02 target only) | not screened |
| FIVE | 1,500 | 418 | 361 (echo03 target only) | separate 1,100 deals: 100 vs 328 baseline |
| SIX | 1,200 | 116 | 106 (echo02 target only) | separate 1,100 deals: 35 vs 96 baseline |

These are **exploration only**, not independent confirmation, because
the local implementation was transcribed from the engine and is not
the archived canonical source. The scarcity example requires
`earliest_round=2`. They suggest that rapid reuse of inferred
information can cost more than it gains, while indiscriminate
scarcity claims can be catastrophic.

The independently frozen canonical experiment is in
[short-return-standard.yml](.github/workflows/short-return-standard.yml).
It compares original controls, two echo schedules with and without
ranked inference, all-values echo, and two scarcity thresholds on
new, separately allocated 12,000-deal FOUR, FIVE and SIX cohorts
(seeds 349400000, 349500000 and 349600000). It reports paired
rescues/regressions, confidence intervals, and individual failure
witness seeds. All policies are checked with the physical-card
source engine and independent public-score replay.

**Precommitted judgment rule:** Do not promote an echo strategy solely
because it generates more true missing-card deductions. Require
positive terminal paired win advantage on independent source-engine
holdouts, with uncertainty assessed, against the correct variant
champion. For FIVE/SIX these simple-clock experiments are *not* yet
comparisons to FifthFive or BestValueFourthSix. No optimization
may use the frozen holdout ranges.


## Canonical source-engine holdout results (completed)

All four jobs in [the frozen study](https://github.com/udeudeude/solving-count-to-10/actions/runs/47397426625)
**passed**. The skeptical job completed 25 tests; each independent
12,000-deal count-specific job verified original engine legality,
attributed play and physical replay on sampled games. The best echoed
arms in the predeclared family were:

| Players | Unmodified reference | Best echoed candidate | Paired gain in percentage points, 95% half-width |
|---|---:|---:|---:|
| 4 | 8046 / 12000 | 7258 / 12000, echo03 all-values ranked | -6.567 +/-0.869 |
| 5 | 3447 / 12000 | 2986 / 12000, echo03 target-only ranked | -3.842 +/-0.647 |
| 6 | 1150 / 12000 | 1116 / 12000, echo03 target-only obsolete-only | -0.283 +/-0.289 |

The six-player narrow negative is **inconclusive**, and selecting the
least unsuccessful candidate after observing these outcomes introduces
selection bias. The results therefore neither establish optimality
of the incumbent nor license cherry-picking an echo arm.

The public-scarcity stampede is substantially more destructive:
threshold-one overrides at or after round 2 yield **2455, 1081 and
449 wins** for FOUR, FIVE and SIX respectively, versus the unmodified
controls above. Paired changes: **-46.592 +/-0.925,
-19.717 +/-0.746 and -5.842 +/-0.434 percentage points**.
This replicates the anticipated coordination failure on independent
physical deals, rather than merely illustrating a theoretical risk.

Within the echoed family, ranked negative certificates actually
improve some flawed schedules: for target-only echo02, FOUR wins
increase from **5144** to **5901**, FIVE from **2594** to
**2676**, but SIX decreases from **1065** to **1062**.
This is the key distinction between **information value conditional
on an ownership convention** and **whole-game success relative to a
good existing convention**. Direct paired ablation confidence
intervals are added in
[commit d06ac817](https://github.com/udeudeude/solving-count-to-10/commit/d06ac817d878f4e53b9dd7e28536b0b27d739a29).

The promising follow-up is not a faster repeating clock or
unilateral target election. It is a uniquely assigned, publicly
decodable claimant, perhaps chosen from physical-copy-weighted
posterior probabilities conditional on the actual observed opening.


## Stronger exact collision theorem for a symmetric target claim

Let `m` be the number of unplayed copies of the target at the
beginning of a round (`1 <= m <= 3`). Suppose every active player
holding at least one such copy reveals that target, regardless of
nominal ownership. Then **the target advances in that round if
and only if all `m` copies are held by ONE player**.

Proof: Each target-holding player emits exactly one target. Counting
advances only on a value revealed exactly once. Therefore precisely
one holder must exist, equivalent to all remaining copies being in
that holder's hand. No assumption about hidden information is used.

Public absences prove only that some players are NOT holders. Unless
they imply one unique possible holder, they do not establish the
theorem's necessary and sufficient condition. A symmetric
`ScarcityClaimClock` can therefore turn individually sensible
risk estimates into simultaneous target collisions.

As an **illustrative exchangeable-slot model, not the exact
posterior of our public strategy transcript**, suppose there are
`m` target copies uniformly distributed among `S` remaining
slots on eligible players, with player `i` holding `s_i` slots.
The exact probability that the universal-claim mechanism advances is

`sum_i C(s_i, m) / C(S, m)`,

because success requires every target copy in one player's slots.
For five eligible seats with four cards each and three remaining
target copies, this is `5*C(4,3)/C(20,3) = 20/1140 = 1.754386%`.
It clarifies why knowing one seat lacks a target is radically weaker
than certifying one seat has a monopoly. It must NOT be substituted
for probabilities conditioned on the actual observed card-choice
protocol.


## Direct ranked-action information ablations: source-engine confirmed

A follow-up [independent passing four-job workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47397862546)
replayed the already frozen cohorts under the same code and recorded
the pre-specified direct paired differences between identical echo
schedules with versus without ranked absence inference.

| Count | Echo schedule | Rank gain in percentage points | 95% paired half-width | Rescues / regressions |
|---|---|---:|---:|---:|
| FOUR | echo02 target-only | +6.308 | 0.594 | 1064 / 307 |
| FOUR | echo03 target-only | +2.300 | 0.369 | 397 / 121 |
| FIVE | echo02 target-only | +0.683 | 0.377 | 307 / 225 |
| FIVE | echo03 target-only | +0.592 | 0.240 | 144 / 73 |
| SIX | echo02 target-only | -0.025 | 0.229 | 97 / 100 |
| SIX | echo03 target-only | -0.042 | 0.125 | 27 / 32 |

This sharpens the scientific conclusion: **action-rank information can
produce terminal victories when a chosen clock makes it actionable**,
and does so for FOUR and FIVE. But the clock change itself causes
larger losses than the gained information recovers. SIX has no
demonstrated benefit in these variants. Repeating a deterministic
holdout to derive paired intervals is not an additional independent
deal cohort.
