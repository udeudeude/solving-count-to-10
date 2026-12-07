# H243 FROZEN protocol: natural obsolete-channel opportunity census

Frozen **before seeing new H243 cohort results**, 2026-12-07. The objective is to test whether H242's zero-sacrifice signal *mechanism* is frequent in the natural H220/H216/H196 STANDARD game trajectories. This is an **observational census, not a policy win-rate trial**.

## Original-game model and sample

Run original `game.deal` (uniform shuffled 30 physical cards, 3 of ranks 1..10), `game.play(..., cards_per_turn=1, trace=True)`, with fixed `champion_standard(n)` on FOUR (8,8,7,7), FIVE (6,6,6,6,6), SIX (5,5,5,5,5,5). No acting player sees any other hand. The postgame auditor reconstructs own-seat residuals from the original physical deal and attributable public trace. Independent replay and physical-conservation checks are required.

Two completely independent, precommitted 400-game seed cohorts for FOUR and FIVE, and two independent 300-game cohorts for SIX: starts `1741400000,1742400000`; `1741500000,1742500000`; `1741600000,1742600000`. Total **2,200 original champion games**. Count specific sample sizes and denominators must remain separate; no selective seed changes. Key rounds are ZERO INDEXED: FOUR 4,5 (fifth and sixth rounds); FIVE 2,3 (third/fourth); SIX 1,2,3 (second/third/fourth). Examine EVERY active seat, not merely an engineered sender.

## Strict observations and meaning

1. **Candidate**: at least two distinct owned cards numerically less than the current public target, while at least two personal turns remain. There is a possible one-round obsolete-action distinction, not automatically a publicly decodable bit or strategic gain.
2. **Champion-compatible one-round alternative**: candidate, and the actual champion-chosen card is obsolete. Replacing it with another obsolete card cannot alter *that one round's* count for fixed other-seat actions. It may alter subsequent play and its posterior; NEVER call this cost-free end-to-end.
3. **Reversible two-round swap**: actor naturally played two DIFFERENT obsolete cards on rounds r and r+1. Counterfactually swapping just that actor's two publicly attributed choices leaves BOTH public counting targets identical under otherwise frozen other-seat actions, and the actor's remaining physical multiset identical after the two rounds. Assert the equality independently in source code. This is a local *physical resource-neutrality certificate*, NOT a generally safe independent signaling intervention, because other seats may respond to the first public bit.
4. **Numerical monopoly + channel**: the actor has a privately verifiable last-copy certificate for a needed future rank v>=target, namely public-previous-copies(v)+own-residual-copies(v)=3. Count such certificates co-occurring with candidate and reversible channels. A certificate is not a publicly understood encoded message.
5. **Rotating ownership**: diagnostic public owner for rank v at r is `(v-1+r)%players`; count certified channels where the actor is the public owner of at least one privately monopolized future rank. This is a new test of the conjunction, not an assumed optimal strategy.
6. **Failure samples**: first public-seed examples where channel exists, where only one-round alternative exists, where it does not, and where last-copy certificate exists but no reversible channel.

Report per-count and cohort game-level and opportunity-level denominators, any-win association, exact paired or independent checks as appropriate, and Wilson intervals for prevalence. In particular, DO NOT turn observational opportunity counts into achievable win rates. No champion change is allowed on this evidence alone.

## Falsifiable interpretations and next task

If certified reversible channels are rare in natural *losing* trajectories, H242's mechanism probably has low impact without more deliberate early resource scheduling. If frequent, map which recipient decision can exploit them; assess the *policy-conditioned original-deal posterior*, then preregister a proper per-count paired complete-game trial with untouched holdouts. Avoid optimizing merely for signal entropy: information must have positive **decision value net of resource cost**. THREE receives zero new computation in H243.
