# H98: The first rescuer is not the only rescuer

**Scope:** FOUR, FIVE and SIX STANDARD (one simultaneous public attributable
play from each active seat); 2026-12-05. No three-player optimization.

## Corrective discovery and mathematical fact

The H96 offline last-opening rescue atlas records the first rescuing seat
encountered in ascending seat order. The counts reported as
`rescuing_seat_p` therefore measure the **smallest index among successful
one-seat rescuers**, not the distribution of players who could rescue a deal.
Using that histogram to nominate public rescuers would introduce an
arbitrary, potentially severe index bias. Do not interpret H96 seat-zero
dominance as a player advantage without an unbiased rescuer-set census.

For a physical private-card state `h`, public target `t`, and actual
last-opening action vector `a`, let `W(a)` denote the existence of a
full-information winning continuation after `a`. Define

    S(h,t,a) = { p : exists v in distinct(h[p]) - {a[p]}
                        with W(a[p <- v]) and not W(a) }.

This is an **offline** set-valued oracle. For a deal with `k=|S|>0`,
crediting each eligible seat `1/k` is invariant under relabeling.
By contrast the original first-witness label `min(S)` is not:
a synthetic residual-pair example in the dedicated tests has
`S={0,1}`, assigning all first-witness credit to seat 0 and fair credit
equally to seats 0 and 1. Relabeling seats moves the first witness but
preserves the support-set geometry.

Proof: permutations bijectively map seat alternatives, opening vectors
and all possible physical terminal continuations. Hence the truth value
of each existential rescue predicate is equivariant under the same
permutation. The minimum indexed element is not an equivariant selector.
Fractional credit is equivariant because cardinalities are unchanged.

**Important caveat:** FOUR's real final-turn seats 2 and 3 retire before
the final round. Arbitrary relabeling is a theorem about the abstract
two-round game only where final active-seat status is transported with
the permutation; do not assume seat exchangeability in FOUR's actual
8/8/7/7 deal. FIVE and SIX use symmetric active-seat schedules, though
their *policies* can still treat indices asymmetrically.

## Experimental protocol

`rescuer_set_geometry_standard.py` freezes current champions, replays
actual one-card games, and uses the original H96 full-information oracle
only **outside** the decision-making process. For every failed game,
enumerate all physically legal single-seat alternative card values at
the last opening, retain the complete set of rescue seats, and report
(i) first-index witnesses, (ii) all eligible seats, (iii) exclusively
eligible seats, (iv) exactly fractionally allocated rescue credit,
(v) number of distinct rescuing substitutions, and (vi) overlap counts.
Independent physical-seed cohorts are registered in
`.github/workflows/rescuer-set-geometry-standard.yml`.

The causal statement is limited: these are theoretical rescues with
an omniscient two-round *continuation*, not legal online strategy gains.
No player learns another player's hand, no additional card is played,
and no policy is promoted by the oracle. Public seat nomination policies
are a **hypothesis to test next**, not a result.

## Unorthodox hypotheses ledger

- **H98 (counterintuitive):** A huge apparent advantage for the
  lowest-numbered rescuer may be purely a software search-order artifact.
  Falsification: show that the complete rescuer set is almost always a
  singleton and that unbiased eligible/fractional histograms preserve
  the same seat concentration under genuinely independent cohorts.
- **H99 (prospective):** The best public nominator may deliberately
  exclude early-index seats that frequently have merely redundant
  rescue opportunities, prioritizing rare *exclusive* rescuers.
  Test against public-history-only incumbents; prohibit access to
  physical oracle labels at decision time.

## Audit interpretation guardrails

An unbiased membership count is still not a *causal* ranking of which
player should intervene in live play: the full-information oracle assumes
perfectly coordinated subsequent actions, and there can be several
independently winning alternatives for the same player. A public strategy
must infer both whether a local change is beneficial and whether other
players will follow an opening-conditioned convention. Use these labels
for exploratory training or upper bounds only; all actual decisions must
be reproducible from the actor's hand and public, attributable history.

To avoid postselection contamination, the six new H98 cohorts use distinct
physical seeds from H96 and from each champion's previous confirmation.
They are DEVELOPMENT diagnostics, **not** new independent victory-rate
holdouts. Later playable strategies require separate frozen experiments.
