# H124: Corrected ORIGINAL-deal posterior for FIVE STANDARD

## Why the established FIVE champion needs an audit

FIVE's independently confirmed H75 champion
\`PublicTeamFive("best",3,"shield")\` achieved **3,173/8,000
(39.66%)** on its frozen paired source-engine confirmation,
versus its preceding strategy's 3,055/8,000. Its actual results
are valid, but the internal "exact physical" posterior was the
incorrect residual-card distribution identified by H122.
It reconstructs hypothetical hands compatible with public choices
correctly but gives them wrong probabilities.

Instead of discarding the empirically strong champion, H124 treats
the WHOLE H75 five-seat fourth-public-cut contingent plan as an
initial prescription. It reconstructs true initial-deal
multinomial likelihood weights over all five hypothetical two-card
hands, then applies one or two strictly positive-gain serial
coordinate-ascent passes. Preexisting champion code is left
untouched, with legacy frozen results fully reproducible.

## Exact theorem and limits

With public attributable four-round history \`h\`, let
\`p[s,v]\` be publicly played rank-v counts from seat s and
\`r[s,v]\` the hypothetical terminal private pair. There
are three copies of each value. The exact conditional initial
deal weight, given the deterministic known opening, is

\`W(r|h)=product_v 3! / product_s(p[s,v]+r[s,v])!\`

for physical assignments whose reconstructed earlier choices
equal the attributable public history. The constant (6!)^5
initial hand-order multiplicity cancels. No after-deal
communication or private opponent hands are needed.

The H75 champion only differs from \`actual_shield(5)\`
during its fifth-round move (after four complete public rounds).
Thus it has the same distribution of public prefixes as H124.
At each reachable prefix H124 starts from the *entire*
H75 contingent seat-table, not merely the older shield.
Each coordinate flip has nonnegative exact joint expectation
and is only accepted if strictly positive in original-labeled
physical mass. An unordered local private pair is exclusive
within each seat, allowing multiple pair flips for the same
seat in one pass without interactions. As a result

**E[win(H124)] >= E[win(H75)]** on uniformly shuffled original
30-card FIVE STANDARD physical deals.

This is true population expected noninferiority (not a theorem
about particular physical deals); strict improvement may be
rare or zero. It does not follow that ONE or TWO passes are
globally optimal, or that a wrong posterior has no empirical
value. Every changed physical game is independently replayed.

## Preregistered development and unorthodox hypotheses

Two untouched DEVELOPMENT cohorts of 250 physical FIVE deals
each: seeds 993500000..993500249 and 994500000..994500249.
Three arms: unchanged H75; corrected one forward pass; corrected
two forward passes. Paired rescue/regression, exact original
physical support, true conditional mass improvement, frozen
public earlier transcript and independent replay. The runner
also reports a Rao-Blackwellized exact conditional winning-
probability difference, useful for rare gains.

**H124A:** an empirically strong strategy with an erroneous
posterior can be *mathematically upgraded* by repairing only
the probability weights, preserving all old contingent
actions as the starting point. **H124B:** zero observed extra
victories in small development samples may coexist with
strict positive true expected win-rate gain, detectable via
conditional exact mass (variance reduction). **H124C:**
private numerical monopolies and rotating ownership, although
sound strategic ideas, do not by themselves eliminate
selection bias in post-history likelihood inference.

Avoid champion promotion until independent prospective
validation confirms a meaningful change. Existing H75
confirmation is not being rerun or retroactively modified.
FOUR/FIVE/SIX one-card STANDARD remain the sole optimization
scope; THREE two-card is only a secondary reference.
