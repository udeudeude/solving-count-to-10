# H93: A certified fatal move creates a legal counterfactual laboratory

**Primary target:** FOUR/FIVE/SIX STANDARD, one simultaneous attributable card per active player. This is an extension of the previously established H92 private-monopoly certificate, not a new impossibility proof. See [PRIVATE_MONOPOLY_STANDARD_THEOREM.md](PRIVATE_MONOPOLY_STANDARD_THEOREM.md) and prior [private_blocker_shield_standard.py](private_blocker_shield_standard.py).

## Pointwise baseline guarantee

Let `B` be a fixed, deterministic, legal reference policy, and `G_i` be any policy which agrees with `B` until a player can certify from only their current private hand and attributable public history that `B` intends to discard the last physical copy of a number which **cannot be counted in that simultaneous round**. The certificate is H92's public distance obstruction or private temporal monopoly obstruction. At that first divergence, `G_i` may play **any other legal card** and follow **any legal continuation** thereafter.

If `B` wins a given physical deal, no first divergence is possible: otherwise the certified choice would irremediably expend a value that could never be counted, contradicting `B` winning. Hence for every physical deal `w`,

    win(B, w) <= win(G_i, w).

This bound is pointwise, independent of posterior accuracy. It permits exploring counterintuitive rescue choices in *baseline failures* without risking any reference successes. It makes no claim of improvement in the frequency of rescue.

**Important nontransitivity of the experimental comparison:** Two different recovery rules `G_i` and `G_j` need not dominate each other. Both are protected against `B`, but a rule which saves a baseline-doomed number may still interfere with a victory another recovery rule would have produced. In particular the independently confirmed FOUR H92 strategy is `G_h92`; all other H93 fallbacks **can regress relative to this new champion**. Do not transfer baseline nonregression to champion nonregression.

## Contesting hypotheses

H93a (future conservation): In certified-doom states, spending obsolete or abundant cards rather than trying to advance immediately will save more future essential values, improving eventual victories.

H93b (scarce singleton exploitation): In the same states, preferring a publicly known sole remaining target is more valuable than conservation.

H93c (rotating ownership): Reusing ownership rotation only as a recovery fallback might improve four/five/six variants even though rotating ownership alone has not established an advanced champion.

H93d (unorthodox high-card sacrifice): Once the original move is doomed, throwing a different high card may reduce conflict with teammates more effectively than intuitive lower-card choices. The logic is not guaranteed to work; it is specifically included to challenge proximity heuristics.

H93e (monopoly rescue): Returning the known private prerequisite `u` is locally collision-free but may be worse for the global game than another legal fallback; the empirical study compares such choices.

The [implementation](certified_fallback_search_standard.py) fixes identical physical seeds and reference policies for all candidate arms, records rescue/regression relative to H92, and asserts no regression against the **unprotected** reference on every deal. It independently replays the original game, audits one-card attributable plays, and includes a duplicate H92 implementation that must reproduce H92 exact transcripts. [Skeptical tests](test_certified_fallback_search_standard.py).

## Interpretation

No untested H93 fallback is a promoted champion. Any positive exploratory comparison is subject to comparison multiplicity; choose one candidate, freeze it, then use distinct untouched physical seeds before promotion. A poor recovery choice is a valid falsification of the hypothesis, not a contradiction of H92's theorem.

All computational policies still need predeal conventions; none may exchange intentions, private cards or post-deal messages. The three-player two-distinct mode is not an objective here.
