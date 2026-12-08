# H295 frozen prospective protocol: projected-posterior second-turn repair

**Frozen before inspecting H295 complete-game outcomes, 2026-12-08.**
Priority: original FOUR/FIVE/SIX STANDARD; no THREE research.

## Hypothesis
H292's locally effective private rank1/rank2 codebook often loses before
later ranks because it cannot repair first-round rank1/rank2 stalls while
preserving future resources. After the first simultaneous *attributed* plays,
the public transcript (each action mapped to 1, 2, or other) determines an
**exact original-deck coarsened posterior** over residual rank1/rank2 copies.

At turn TWO only, if the target is still 1 or 2, preappoint a public claimant
subset maximizing conditional probability of a *unique* target claim minus
**twice** the probability of a target collision. Exhaustively test all 2^n
sets. A private holder of **all** still-unplayed copies may override the public
appointment; a nonowner suppresses target claims unless that certificate
applies. Every appointment is identical for every player observing the same
public first-turn record, despite different private hands.

This is a **genuinely decentralized** preagreed two-stage policy. It is not
the omniscient H283/H287 calendar. For higher ranks, or after turn TWO, reuse
the original H292 own-hand H186 continuation unchanged. Therefore compare
**both** H292 and H186 same-tail controls as well as each real champion.

**Important Bayesian limitation:** observing a precise upper-rank action may
change its likelihood depending on the other ranks in the hand, because
H292's 0-symbol physically selects an H186 fallback card. Here the posterior
explicitly conditions only on the *coarsened* first-turn transcript. This is
exact for that restricted observation, NOT a claim that it is the full Bayesian
posterior conditioned on all public card values. The live strategy deliberately
ignores the additional numerical information, so the implementation is legal;
it must not be described as fully conditioned on the public history.

No after-deal talk, opponent hand observation, or arbitrary private seed.
One card per active player; original physical deck and unequal FOUR sizes.
Current target, own remaining hand, public attributable plays only.

## Predeclared original-deck comparisons
Two disjoint 300-deal original matched cohorts per count:

| Count | Start A | Start B | True champion |
|---|---:|---:|---|
| FOUR | 2040950400 | 2040951400 | H262 |
| FIVE | 2040950500 | 2040951500 | H216 |
| SIX | 2040950600 | 2040951600 | H196 |

Each of 600 deals per count is replayed with FOUR policies: true champion,
H186 same-tail reference, H292 original dual opening, H295 public turn-two
repair. Freeze complete traces, second-turn changes, public rank1/both events,
wins, genuine rescues/regressions and exact paired two-sided McNemar binomial
p-values. Independently check every game through original `game.play` and
`independent_replay`.

**Promotion criteria:** both blocks *strictly* improve versus the real champion,
pooled exact paired p < 0.01, and no concerning same-tail evidence. Then
precommit virgin 3000+3000 independent holdouts with multiplicity-aware
judgment. No code or seed changes prompted by outcomes; record all negatives.

## Unorthodox mechanism being tested
*A publicly visible coarsened symbol can coordinate subsequent actions better
than a numerically richer public history consumed inconsistently by a stale
likelihood model.* It sounds paradoxical, but sacrificing information in the
belief computation can yield a correctly specified small posterior and
reproducible roles. **Hypothesis, not a result.** A related exact optimization
is a weighted maximum-cut on posterior rank-copy ownership when two target
copies survive; the full subset scoring also handles one or three survivors and
private monopoly overrides.

No cherry-picked seeds, no silent use of original champion posteriors, no
hindsight opponent-hand oracle. Preserve negative results and examples.
