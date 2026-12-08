# H285 complete: richer exact Bayesian planning does not earn promotion

**2026-12-08.** [Frozen before outcome](H285_FROZEN_TEMPO_PORTFOLIO.md) ·
[complete reproducible original-game cohorts](H285_RAW_COHORTS.json) ·
[candidate](h285_tempo_portfolio_six.py) ·
[corrected independent skeptics, all 4 tests passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/48117766787/job/147659723418).

## Actual original 30-card six-player matched-game victories

| Independently seeded 400-deal block | H196 champion | H285 challenger | Rescues | Regressions |
|---|---:|---:|---:|---:|
| 2026855100 | 105 | 102 | 6 | 9 |
| 2026955100 | 87 | 86 | 6 | 7 |
| **800 paired deals** | **192** | **188** | **12** | **16** |

Pooled exact two-sided paired discordance p = **0.5715881884098053**.
Both blocks are negative. The predeclared development gate requiring two
strictly positive blocks and pooled p below 0.01 is **not met**.
**No untouched holdouts, no new champion. SIX H196 remains.**

Every paired result has original `game.py` one-card playing,
unchanged initial three public rounds, independent physical replay of
both real games, original dealt hands of five cards each, and public
attributable actions. Source code was frozen before outcomes.
Concrete independent discordant seed witnesses:
block A rescue 2026855137 / regression 2026855138;
block B rescue 2026955133 / regression 2026955110.

The first independent skeptical job failed only because a TEST asserted
source-start separation STRICTLY GREATER than 100,000, while the frozen
start difference was exactly 100,000. Corrected this assertion to require
nonoverlapping 400-deal intervals. All **four** independent tests then
passed, leaving candidate and original experimental seeds unchanged.
In the 60-game skeptical sample, 21 public prefixes were tractable
for exact optimization and 10 of these had a strict increase in its
conditional Bayesian objective.

## Important exact expectation result

The new optimizer uses exactly the H196 first-three-round opening,
original-initial-deal-weighted posterior, identical complexity cap
and identical fallback. Every H196 initial codebook and seat-update
ordering is included in H285's richer portfolio. Thus for **every
eligible public transcript** its exact conditional score is no lower.

**If the programmed posterior and final-two-round win evaluator are
indeed exact**, the law of total expectation therefore implies the
true uniformly shuffled original-deal **population** winning probability
cannot decrease under H285. A finite paired sample can nevertheless
contain more regressions than rescues, as these 800 games did.
The tempting claim that *correctly conditioned* extra optimization
intrinsically harms the true win probability is logically incorrect.
Significant persistent adverse evidence would require auditing a
likelihood, objective, or physical-game mismatch.

The empirical outcome here is a failure to demonstrate a new genuine
win advantage, NOT proof of inferior population strategy and NOT a
contradiction of the exact score theorem.

[Job 1 first matched block](https://github.com/udeudeude/solving-count-to-10/actions/runs/48117360197/job/147658291134) ·
[job 2 second matched block](https://github.com/udeudeude/solving-count-to-10/actions/runs/48117360197/job/147658290977) ·
[raw cohorts](H285_RAW_COHORTS.json).

## Next research

More fourth-round optimization by itself is unlikely to yield a
large easily measurable gain, as it already improves the conditional
objective in only part of the eligible public histories. More important:
investigate *successive-round information transfer* and active temporal
coordination using only private hands and prior public plays. H286
provides a new exact three-holder hypergraph lower bound that tells
us how bad initial decentralized coordination can be. Any proposed
changed opening must reconstruct its OWN original-deal posterior and
be measured on fresh, independent matched complete games.

The mathematical work covers all primary FOUR/FIVE/SIX counts.
No three-player experiments were performed. Verified champions:
FOUR H262, FIVE H216, SIX H196.
