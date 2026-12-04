# Public target exhaustion and the singleton-successor wager (Session 60)

## Rule context and proof, not a statistical claim

FOUR/FIVE/SIX STANDARD uses one card per active seat per simultaneous round.
There are exactly three physical copies of each value, and the attributed
history specifies all previously revealed values. Each policy sees only its
own hand and public history, never the other still-private hands.

Suppose the current target is `t <= 9`, two copies of `t+1` have been
publicly revealed, and player Q has the **only** remaining `t+1` but
does not hold `t`. Q deliberately plays `t+1` rather than the
ordinary card. There are two exact cases:

1. Precisely one `t` is revealed in this round. Because Q's `t+1`
   is the globally unique remaining successor, `t` and `t+1`
   are both unique in the same round. The target advances by at least
   two; later numbers can also advance if they too are uniquely revealed.
2. Zero or at least two `t` are revealed in this round. The target
   does not advance past `t`; the only remaining `t+1` has been spent,
   so no future round can count it, and **full victory is impossible**.

This is a deterministic all-or-nothing theorem; the probabilities of
the two branches are empirical properties of a specific protocol.

### Safe public subclass, also an exact theorem

If *two* copies of `t` were already publicly revealed, the holder of
the remaining `t` cannot be Q (Q lacks `t`). Every currently tested
SIMPLE clock has a horizon-one private monopoly certificate:
`hand.count(t) + shown[t] == 3` forces the remaining holder to play
`t` this round. Thus, on the exact proposed Q-prefetch branch, the
target is necessarily emitted once, and the successor counts too.
There is **zero mechanical miss risk** when `shown[t] == 2`,
as long as the prearranged policy honors that certificate. This is
**not asserted** for separately optimized advanced Bayesian policies.

When `shown[t] == 3`, victory has already become impossible, so
changes to later throws are irrelevant to the win indicator. That
subclass must not be mixed with viable triggering opportunities.

### Why candidate selection cannot be done from a hit rate alone

A prefetch can help by saving a round, but a successful prefetch is
not always equivalent to improving final victory probability: it
changes which card was sacrificed, the public transcript, and future
teammate assignments. Conversely, some misses occur on games already
unwinnable. The decision is about **terminal paired wins**, not
the fraction of unique current targets alone.

## Independent mechanism audit, frozen 12,000 deals per player count

The source engine's original `deal` and `play` were used. The outside-
policy auditor replayed physical hands, reconstructed each first
**forced** prefetch by comparing the original base action to the
successor override, and checked the exact binary theorem against
actual simultaneous reveals. No policy uses the auditor's hands.
[Passing independent mechanism workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47418497890).
Reproduction:
`python prefetch_target_strata.py 4 361400000 12000`,
`python prefetch_target_strata.py 5 361500000 12000`,
`python prefetch_target_strata.py 6 361600000 12000`.

| STANDARD | Copies of current target previously shown | First forced wagers | Immediate successes | Success fraction | Conditional paired wins: wager / base |
|---|---:|---:|---:|---:|---:|
| FOUR | 0 | 533 | 392 | 73.55% | 283 / 305 |
| FOUR | 1 | 1,139 | 956 | 83.93% | 691 / 668 |
| FOUR | 2 | 855 | 855 | 100% | 549 / 409 |
| FIVE simple | 0 | 736 | 448 | 60.87% | 209 / 196 |
| FIVE simple | 1 | 986 | 707 | 71.70% | 318 / 247 |
| FIVE simple | 2 | 954 | 954 | 100% | 276 / 179 |
| SIX simple | 0 | 458 | 237 | 51.75% | 67 / 58 |
| SIX simple | 1 | 596 | 380 | 63.76% | 107 / 62 |
| SIX simple | 2 | 925 | 925 | 100% | 139 / 55 |

There were also 486, 653, and 772 first forced prefetches respectively
after all **three** copies of the current target were publicly gone:
all missed mechanically and neither strategy could win any such deal.
These are correctly excluded from viable-branch hit fractions.
The complete paired cohort gains were FOUR **+1.175 +/-0.430**
percentage points (8,144 versus 8,003 wins), FIVE simple
**+1.508 +/-0.365** (3,542 versus 3,361), SIX simple
**+1.150 +/-0.247** (1,341 versus 1,203). This independent cohort
supports the previously established unconditional prefetch improvements,
but is not a replacement for its original champion holdouts.

Caution: the conditional win differences in this table are **not causal
effects of disabling particular gates**. They classify hands based on the
original policy's first forced prefetch. A counterfactual gate changes
future history; it must be measured as a new policy on paired complete
games. See `selective_prefetch_standard.py` and its separately frozen
development/confirmation runs. The strongest FOUR result here is a
promising indication for a 1-or-2 gate, **not yet a new champion**.

## Epistemic trap found by a skeptical test

An all-gate ablation initially omitted `shown[t] == 3`, incorrectly
changing the transcript on games already doomed by target exhaustion.
The skeptical *complete transcript identity* test detected this at
FOUR seed **360400026**. The gate definitions now preserve all original
actions when the target is exhausted. This matters even though changes
after certain defeat do not alter the final win indicator, because
they contaminate claimed action-change and inference measurements.

## Reusable implications

* The public count of the **current** target stratifies a wager on a
  globally unique **next** target. This is exact information, not a
  hidden-hand estimate, and differs materially by player count.
* Target-exhausted states are a distinct absorbing *strategic* class:
  the original engine continues physical legal play, but winning is
  impossible, and they should not inflate live betting statistics.
* When current target has two public copies, a private monopoly
  certificate and a public singleton-successor signal form an exact
  distributed two-card relay without additional communication.
* Any advanced FIVE/SIX continuation must condition on its actual
  opening and modified teammate actions. A beneficial simple policy
  is not automatically an advanced Bayesian improvement.
