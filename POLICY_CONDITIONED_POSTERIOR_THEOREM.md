# Correct Bayesian conditioning after a mathematically safe change of protocol

Session 64, 2026-12-04. Main target: FIVE and SIX STANDARD, one card per active player. Independent FOUR source-engine tests remain in the full suite. Code: [policy_conditioned_posterior.py](policy_conditioned_posterior.py), [skeptical tests](test_policy_conditioned_posterior.py), [frozen source-engine trials](.github/workflows/policy-conditioned-posterior.yml).

## The exact likelihood-factorization theorem

Fix the complete public transcript H preceding a simultaneous round with two cards per seat, and a player's own current pair h. For any hypothetical allocation q of the other players' current two-card hands, reconstruct each candidate *prior* hand by restoring that seat's publicly attributed past plays to its candidate current pair.

Let P be the **actual entire deterministic prearranged policy** (possibly a shielded or privately certified modification of a formerly Bayesian team), with input consisting only of that seat's hand, public target, public prefix, seat index and predetermined tie-breaking randomness. The candidate world is compatible with H **if and only if** for every seat and every previous round, P applied to the reconstructed candidate hand and the then-public prefix returns exactly the action attributed to that seat in H.

*Necessity* is immediate: an actual deterministic policy must have taken the public action. *Sufficiency* follows by induction on rounds: replaying the specified simultaneous choices leaves the reconstructed private hands and public prefixes exactly as hypothesized. No hidden opponent actions enter a player's counterfactual decision; the posterior calculation merely considers hypothetical deals compatible with the actual public rules.

Because the initial 30 physical cards are shuffled uniformly and each numerical value has three individually distinguishable copies, assign an unnormalized prior weight to each candidate set of private two-card pairs by choosing physical cards from a residual multiset. A pair (a,b) contributes C(n_a,2) if a=b or n_a*n_b if a!=b, with residual counts decremented before assigning the next seat. This yields the **exact** conditional posterior, and all candidate allocations inconsistent with any reconstructed earlier action have zero likelihood.

For FIVE, after four complete rounds the focal player's own pair leaves eight cards to allocate to four other seats. The unconditional physical allocation mass is C(8,2)C(6,2)C(4,2)C(2,2) = **2,520**. For SIX, after three rounds the focal pair leaves ten cards over five seats; mass is **113,400**. These are denominators *before conditioning on public actions*, not counts of equally likely numerical worlds.

## Exact two-round terminal choice

For each posterior-compatible world, hold the **other seats' actual modified policy** fixed. Each peer's penultimate selection is computable from its hypothetical pair and the real shared public history; the focal seat evaluates its two possible cards. Counting proceeds through uniquely represented consecutive targets. If play ends short of ten, the final cards are compulsory. Therefore exact expected team-victory numerators can be accumulated over the weighted worlds without Monte Carlo sampling.

A single publicly designated FIVE specialist, `fifth_seat(target)`, may replace its existing choice *only when its own corrected expected victory numerator is strictly larger*. This proves **conditional-expectation noninferiority** to keeping the existing specialist action under the specified fixed peer continuation. It is **not** a pointwise victory dominance theorem. It does not assert global team optimality or permit retrospective optimization of the already dealt hands.

## Why the correction matters

The existing FIVE and SIX best responses were conditioned on an earlier, unshielded opening. A no-regret early protector can alter public actions. The prior-support checker for the old opening may then (a) reject every candidate world, or (b) assign positive probability to some hypothetical worlds while incorrectly giving the real physical world probability zero. Both invalidate an 'exact posterior' claim. An exception handler handles (a) but does not catch (b).

Here the likelihood test replays **the exact shield and fallback protocol**, including its formerly Bayesian parts as executed with hypothetical local hands. No policy call receives actual other players' cards. Actual physical hands are inspected exclusively in the independent skeptical auditor, which verifies that the real world belongs to the corrected posterior support.

## Limitations and falsifiable predictions

1. The original opening model should sometimes exclude the actual physical world after a shield changes early actions. If the stale model nevertheless has positive support, that is **silent model drift**, not successful conditioning.
2. Under the corrected model, **no physically valid observed shielded history** may exclude its actual residual world. A single reproducible counterexample invalidates the implementation or one of the assumptions.
3. The corrected specialist can win some deals that the shielded incumbent loses, but can also lose individual deals that the incumbent wins. Expected-value improvement is a theorem only conditional on the model's exactness and fixed teammate continuation. Independent paired holdouts are required for a population-strength claim.
4. The full SIX posterior may be expensive, despite its mathematical simplicity; SIX currently receives an explicit support audit, not a new computational champion.
5. FOUR's independent, soundly decoded NeutralCutFour remains outside this posterior experiment, not replaced by an unverified extrapolation.

## Unorthodox hypotheses ledger

- **A mathematically guaranteed non-regressive strategy can make an inherited Bayesian posterior scientifically invalid.** Proven in principle by changed action likelihood; incidence requires physical audits.
- **A posterior can accept a complete public transcript and still exclude the actual deal that generated it.** Mathematically possible; frozen experiment measures its actual frequency.
- **Replaying each hypothetical player's deterministic policy can replace explicit modeling of all joint strategic conversations.** Proven for this no-communication game because public history is fixed and local policies factorize.
- **The final optimized specialist may trade a few certain wins for more expected wins, despite the outer shield being no-regret.** Hypothesis; use *paired* rescue/regression counts to test.
- **A very large six-player posterior is necessary merely to verify that the real world is supported.** False: local compatibility alone provides a necessary direct check; the full calculation is useful to quantify support and for future optimization.

The implementation and seeds were committed before inspecting any new cohort outcomes. Verification workflow runs source-engine replay, independent labeled-copy enumeration, actual-world support checks, count-specific development and independent holdouts. Do not promote a new FIVE champion until the skeptical tests and prospective comparisons pass.
