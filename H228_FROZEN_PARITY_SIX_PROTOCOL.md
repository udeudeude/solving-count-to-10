# H228 frozen BEFORE results: alternating-seat posterior initialization for SIX

Registered 2026-12-07 after H227's paired null result, **before seeing any H228 actual deal outcomes**. Target is SIX STANDARD (one card per seat, five cards each) and its physically recoverable, *exact-eligible* endings. FOUR H220/FIVE H216 are stable controls for source rule checks; no THREE simulation. Current champion remains H196.

## Wild, falsifiable hypothesis

Six-player simultaneous optimization has a coordination problem: all-low, all-high, inverted and cyclic starting codebooks (H196/H225) impose correlated actions. In contrast, **alternating initial seat polarities** (even seats prefer high, odd seats prefer low, or vice versa) can seed fundamentally different joint responses. This is not communication after the deal: all agents deterministically generate the same hypothetical public codebook and then index their own private pair. The public prior retains **all original 30 cards**, including attributable past moves. Adding more coordinate-ascent sweeps may resolve sticky local optima.

## Frozen candidate versus frozen H196

Implement *a new public optimizer mode*, `portfolio_parity`, whose seeds are the old FIVE H196 options (baseline/min/max/complement/cyclic) plus `even_high` and `odd_high`, and `near_target` and `far_target` (choose whichever of a pair is closer to the current target, reverse for far). Preserve exactly the old H196 and H225 result paths; expanded mode is opt-in only. Each candidate optimizes original-deal exact posterior weighted scores by **three** seat-wise sweeps; search four registered update orders (forward, reverse, even-odd, outside-in) with strict tie preference for incumbent-first candidates. Include H196's original two-sweep forward/reverse champion among the choice set if necessary, and assert exact conditional posterior score never decreases against H196. If the exact 10,000 rank-world cap is exceeded, or future rank extinct, fall back identically to H196. Keep ALL first three H196 rounds unchanged; all subsequent actions use only the player's OWN two cards + publicly attributable history.

## Locked original-game exploratory experiment

Two separately seeded SIX complete-game paired cohorts, starts **1591600000** and **1592600000**, **400 original physical deals each** (new seed families, not H227/H225/H226). Use independent physical-deal replay on every game, assert every play is one card per active seat, original 5/5/5/5/5/5 hands, deterministic public policy, identical H196 first three rounds, identical terminal fallback on capped/extinct states, never pass actual opponents' hidden hands to any live policy. Report exact paired rescues/regressions, full-game wins, separate cohort signs, exact two-sided paired binomial p, changed eligible histories, conditional exact expected improvements and concrete rescue/regression seeds.

A developmental signal requires **both cohorts strictly favorable AND pooled p<0.01**. Only then preregister *fresh independent* 2x3000 confirmation with unchanged candidate and both-positive plus p<0.01. Otherwise record a negative and retain H196. The true-game significance gate, not an optimizer's exact expectation (which can be optimized against the wrong likelihood), determines promotion. Baseline and current champion freeze; no retroactive threshold adjustment. A full repo suite and skeptical original-game tests must pass separately.

## Explicit potential falsifiers

1. A large increase in exact conditional objective but no increase in physical win rate, repeating H225, refutes useful transferable advantage.
2. Different terminal outcomes but a same or worse paired score refute new championship.
3. A changed opening, invalid hidden-hand reference, or broken physical-deal likelihood invalidates the experiment regardless of results.
4. No strict exact-score differences indicates the added portfolio is redundant for the encountered public states.

For future exploration: SIX opening extinction (296/500 in H226) is a larger ceiling than many late optimizers; a more radical change may require a **joint opening-and-posterior** design rather than H228's deliberately fixed opening.
