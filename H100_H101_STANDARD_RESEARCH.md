# H100/H101: contention mathematics versus playable interventions (4/5/6 STANDARD)

Recorded 2026-12-05. PRIMARY variants only; THREE two-card variant excluded.
**Status:** independent exact arithmetic and exhaustive Bernoulli-mask checks
performed locally on 2026-12-05; source-engine skeptical and physical-cohort
GitHub Actions must PASS before claiming programmatic integration or new game
results. No current champion changes.

## H100: the information paradox in contention resolution

H98 found multiple possible *oracle* one-seat rescuers for most salvageable
last openings. Suppose, **contrary to the game's information constraints**,
that a seat knows whether it belongs to the actual physical rescuer set,
and only such seats independently try to intervene with probability q.
For k oracle rescuers, the probability that exactly one attempts is
**k q (1-q)^(k-1)**. This is not the probability of game victory, nor even
that the substituted value will be selected or future rounds coordinated.
The other compulsory one-card plays also affect the result.

From the frozen H98 DEVELOPMENT empirical rescuer-size histograms:

| STANDARD | k-size distribution | maximizing q | idealized exactly-one probability | at q=1/2 | at q=1/players | public one-seat nomination oracle-hit |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| FOUR | 9,32,6,0 | 0.531182 | 0.485529 | 0.484043 | 0.357048 | 0.484043 |
| FIVE | 44,71,26,1 | 0.568050 | 0.480893 | 0.475352 | 0.295166 | 0.377465 |
| SIX | 39,117,17,1 | 0.549424 | 0.489918 | 0.486351 | 0.260279 | 0.314176 |

These probabilities are **conditioned on an oracle-rescuable defeat**
and empirically fitted from H98. They must never be reported as percentages
of *all* games or as attainable improvements.

Exact optimality proof for these three frozen mixtures:
Let frequencies a1..a4 count deals with exactly k rescuers. The derivative
of the unnormalized objective is
a1 + 2a2(1-2q) + 3a3(1-q)(1-3q) + 4a4(1-q)^2(1-4q).
With t=q/(1-q), multiply by positive (1+t)^3. The coefficient vectors,
constant through cubic, are
FOUR [91,73,-73,-55], FIVE [268,184,-166,-98],
SIX [328,288,-219,-195].
Each polynomial has exactly one positive real root by Descartes' rule:
one sign change and opposite signs at t=0 and t→infinity. Thus the
interior stationary point is the unique global maximum on [0,1].
An independent enumerator checks all 2^k Boolean contention patterns
using exact rational arithmetic for k=1..4, and derivative root signs.

**Crucial epistemic limitation:** Real seats know only own cards and public
attributable history. They cannot identify membership in this counterfactual
rescuer set. An actual public-hash permission scheme is a very different
mechanism, and may fail spectacularly if everyone tries the wrong card.

## Playable falsification

[PublicContention](contention_protocol_standard.py) implements frozen
predeal hash permissions in the real original game. Tests vary permit
probabilities 1/2 and 1/n independently across assist, defer, and combined
interventions, all at the last opening, versus the CURRENT per-variant
champion on paired physical deals. Every nonpermitted player still plays
one card. If altered opening makes the old conditioned Bayesian posterior
reject the now-possible true transcript, the policy explicitly falls back
to a legal public/own-hand heuristic, counts those fallback calls, and does
NOT pretend the incumbent's Bayesian inferences remain sound. This is a
limitation to quantify rather than an invisible fix. Any promising arm
needs separately frozen untouched large holdouts, not these development seeds.

## H101: how much H98 rescue geometry requires another omniscient round?

H98 counted an intervention as a possible rescue if its changed last opening
**either already wins or makes the subsequent two-round state physically
winnable with full knowledge of all hands**. H101's independent audit
separates these cases and exhaustively verifies each witness with the source
game's physical residual hands. It counts any immediate-win alternative
and delayed-only rescues separately; multiple witnesses for the same deal
may belong to different classes. An immediate victory requires
11-target <= number of active players at the last opening. Consequently,
for FOUR immediate wins require target>=7; FIVE target>=6; SIX target>=5.
This bound is necessary, NOT sufficient. Even an immediately winning
oracle witness is not a playable decision if it relies on contemporaneous
unknown actions. These two layers of inaccessible information are to be
quantified before building further protocols.

## Research ledger, falsifiable hypotheses

* **H100:** A one-half public hash succeeds more often than a 1/n hash at
  producing net victories when modified by an actual, legal private-hand
  heuristic. The oracle formula alone does not imply this; source-engine
  physical paired games can refute it.
* **H101:** Many "one-seat rescue" certificates are delayed-only and require
  information-intensive terminal collaboration. If so, selecting a nominal
  rescuer is not enough, even with perfect opening decisions.
* **H102, deliberately counterintuitive:** Public *suppression* of an
  incumbent target play on nonpermission seats might help more than adding
  extra target plays, because it reduces accidental collisions. It can also
  destroy a certified singleton. Audit both rescues and regressions.

All scripts preserve 4/5/6 one-card rounds, unequal FOUR 8/8/7/7 hands,
attributable simultaneous choices, no conversation or revelation after deal,
and distinguish omniscient **auditors** from legal own-hand **policies**.


## Final empirical results, 2026-12-05

**ALL SEVEN research verification and cohort jobs PASS:** [H100/H101 workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47536207152). Each count has two independent DEVELOPMENT seed cohorts, one card per active seat, physically replayed source deals. The champion and six public-hash action variants on the *same* paired deals yielded:

| STANDARD | Deals | Champion | Assist half | Assist 1/n | Defer half | Defer 1/n | Both half | Both 1/n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FOUR | 560 | **418** | 382 | 398 | 387 | 372 | 379 | 383 |
| FIVE | 360 | **135** | 109 | 130 | 107 | 88 | 104 | 91 |
| SIX | 560 | **115** | 100 | 110 | 94 | 77 | 94 | 79 |

No alternative beat the incumbent. More aggressive q=1/2 assist had net pooled paired deltas FOUR -36/560 (-6.43 percentage points, 7 rescues and 43 regressions), FIVE -26/360 (-7.22 points, 11/37), SIX -15/560 (-2.68 points, 12/27). These are exploratory development samples, not confirmation holdouts. FIVE altered public histories often made old posterior models incompatible; fallbacks explicitly counted, so never imply correct Bayesian conditioning for H100 continuations.

**H101 independent offline exact physical witness atlas:**

| STANDARD | Deals | Defeats with 1-seat repair under omniscient continuation | Some immediate-win repair | Delayed-only |
|---|---:|---:|---:|---:|
| FOUR | 440 | 30 | **18 (60.0%)** | 12 |
| FIVE | 360 | 57 | **8 (14.0%)** | 49 |
| SIX | 360 | 68 | **1 (1.5%)** | 67 |

The H98 rescuer set is generally **NOT** an already-winning unilateral action. Most FIVE and virtually all SIX repairs require later omniscient teamwork. This is not a legal game policy and does not reveal hidden hands during actual play.

**Conclusion:** q≈0.55 was the mathematical optimum ONLY under counterfactual full-information identification of true rescuers. The real public-hash policy usually harmed victories and cannot use oracle membership. H103's separate physically legal audit quantifies how rarely the own-target proxy identifies the actual required alternate rank. See [H103 theorem and empirical results](FALSE_POSITIVE_CONTENTION_STANDARD_THEOREM.md) and [full Session80 log](RESEARCH_LOG.md). Hypotheses H104/H105 should select non-target replacement ranks with **policy-conditioned full-game continuation** optimization, not more one-round target-only contention. No champion promotion.
