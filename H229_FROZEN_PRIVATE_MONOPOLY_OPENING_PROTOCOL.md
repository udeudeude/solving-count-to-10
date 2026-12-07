# H229 prospective study: private numerical monopoly versus public scarcity and scheduling horizon

**Registered on 2026-12-07 BEFORE H229 outcome retrieval.** This is a *physical opening-ceiling SCREEN*, not an actual-win championship test. Original one-card STANDARD 4/5/6 are all included; THREE two-distinct-card mode is excluded. H228 SIX asymmetric portfolio is separately concluded as a negative developmental result, and H229 does not inspect or reuse H228 seeds.

## Hypotheses from the physical-resource bottleneck

**H229-A (private monopoly):** If an individual holds *every physically remaining copy* of a FUTURE rank `v`, it alone controls access to that rank. Even if a public observer cannot establish that monopoly, a deterministic private-hand-only actor can certify it from `own_hand.count(v) == 3 - public_spent(v)`. Preventing a premature discard when an obsolete substitute exists may preserve paths that simple public-last-copy guards miss. It is a scheduling/resource-conservation conjecture, NOT a proof of no-regression across the whole game.

**H229-B (counterintuitive):** A number `v >= target + active_seats` cannot contribute to the *current* contiguous counting advance, even when played uniquely. Replacing such a card with an obsolete one may be beneficial despite discarding a lower rank rather than the higher rank favored in many count-to-ten heuristics. Its immediate inability to advance is mathematically proven, but longer-term policy benefits are only hypotheses.

**H229-C:** Protecting any remaining future rank once one copy is publicly spent, not just its last copy, might outperform the narrower monopoly rule; or it may be overly cautious and impair coordination. Both outcomes are informative.

## Frozen arms and primary metric

Baseline uses **CURRENT** `champion_standard(4)=H220`, `champion_standard(5)=H216`, `champion_standard(6)=H196` for only the original `CUT={4:6, 5:4, 6:3}` opening. Never reuse its old terminal posterior after any changed opening. The four opt-in wrappers each call that same baseline for the intended one-card action, then either retain it or replace it with a legal action calculated ONLY from own hand, current target, public attributable plays, player seat, and fixed public rule:

1. `monopoly_obsolete`: protect all privately held remaining copies of an intended FUTURE rank when at least one obsolete alternate exists.
2. `monopoly_surplus`: same, but when no obsolete rank exists consider a non-monopolized future alternate with at least two physical copies still unspent; prefer an own duplicate as substitute.
3. `two_copy_obsolete`: conserve intended future rank if at least one copy is spent publicly OR privately monopolized, and an obsolete alternate exists.
4. `far_future_obsolete`: conserve a future card which cannot contribute to the current maximum simultaneous chain, provided an obsolete alternate exists.

For **every arm and actual shuffled original 30-card physical deal**, independently enumerate whether ANY perfectly coordinated legal final-two-round play could count beyond 10 given the policy-produced public opening and actual residual hands. This is an *offline omniscient upper bound*, NEVER input into live decisions. Record separately premature wins, public extinct needed ranks, other physically impossible endings, paired rescued/regressed feasible deals, change counts, and concrete example seeds. Assert no public-extinct rank is marked physically possible. Baseline's frozen opening is verified against its source `play` for test seeds.

## Independent held-out seed blocks and skeptical gate

Two disjoint **1,500-deal** cohorts per original one-card count:
- FOUR: `1601400000` and `1602400000`.
- FIVE: `1601500000` and `1602500000`.
- SIX: `1601600000` and `1602600000`.

**Total: 9,000 actual physical shuffled deals and 45,000 paired opening-only trajectory evaluations** over baseline plus four candidate arms, independently audited with the exact terminal possibility enumerator.

Dedicate one job to sceptical source tests across FOUR/FIVE/SIX and six independent game jobs. Retain negative comparisons and regressions. Across 4 arms x 3 player counts = 12 prospective contrasts, require two positive block signs and pooled exact matched p **<0.00416** (slightly stricter than Bonferroni 0.05/12) to label an opening-ceiling improvement noteworthy. Even a strong positive is NOT champion promotion: first rebuild original-30-card Bayesian terminal likelihood under the *changed* opening, then test actual victories on separately preregistered new physical seeds, then independently confirm on untouched large holdouts. No post-hoc variant selection based on hidden hands.

## Safety and falsifiers

1. Opening has no access to actual other hands; only retrospective evaluator receives them.
2. All hands are original-deck partitions, with 8/8/7/7 for FOUR, 6 each for FIVE, and 5 each for SIX. One attributed, simultaneous card per active seat, no talk or reveal after deal, shorter FOUR hands inactive after exhaustion.
3. Entire terminal calculation uses exact physical residual hands ONLY as an upper bound, not a real game-playing policy.
4. Public scarcity `3 - spent[v]` must include every attributable spent card, and private monopoly must be literal equality, not merely probability.
5. The hypotheses fail if additional conservation causes equal/lower feasible ceilings or lacks a decisive independently paired signal. No H229 new champion solely from physical-ceiling evidence.
