# H309: Common-information prescriptions as the exact no-talk coordination problem

**Research note, 2026-12-08.** Motivated by H308's distinct opening-feasibility basins for FOUR/FIVE/SIX and the common-information approach of Nayyar, Mahajan and Teneketzis (2013), [Decentralized Stochastic Control with Partial History Sharing](https://arxiv.org/abs/1209.1695). This is a mathematical model and a constrained computational research agenda, not a new game-winning protocol or champion claim.

## The crucial change of variable

H308 computes a powerful **forbidden** selector: after seeing complete hidden hands, choose the alternative pre-suffix history which wins. The selector is not executable, even when it produces 90% wins in the offline comparison. A public predeal coin selecting a complete policy cannot outperform the stronger fixed policy in expectation: its win probability is a convex combination of the two underlying probabilities. To improve, the players must agree in advance on a plan that responds to **publicly observed plays** and on local private choices without needing to know each other's hands.

The correct decision is a *public prescription*, **not** an omniscient joint play. Fix a public history h (all previous targets and attributable simultaneous card choices) and current publicly reconstructible probability distribution μ over original thirty-card deals compatible with that full preagreed policy. For each active seat s, define a deterministic map

  γ_s : {private remaining hands t_s compatible with h} → {a card actually in t_s}.

A *public coordinator* that sees only h and μ chooses γ=(γ_0,...,γ_{n-1}) before the next simultaneous reveal. This coordinator is **a mathematical fiction**: in actual play all players evaluate the same preagreed public selection rule, know their own remaining cards, and execute only their γ_s(t_s). There is no after-deal discussion, shared private data, postdeal random role selection requiring talking, or hidden-hand leak. For FOUR it always tracks 8/8/7/7 initial hands and short-seat deactivation; FIVE 6 each; SIX 5 each. Under original no-talk rules, every card action is legal and attributable.

For each hypothetical original deal W in the publicly compatible belief, applying the prescriptions to its private remaining hands determines a public simultaneous vector y(W,γ), which deterministically updates the target by the actual unique-count rule. After public y is revealed, the updated posterior is

  μ'(W) ∝ μ(W) × 1{y(W,γ) = observed y}.

Crucially the likelihood includes **γ**, all earlier public decisions and full original physical card weights. Reusing H196/H216/H262 posterior after a changed prescription is mathematically invalid. If all original hands are rank multisets, their physical deal multiplicities must still be honored.

## Exact finite dynamic program (a structural reduction)

Let V(h,μ) be the greatest complete-game victory probability achievable from shared information (h,μ) by further legal preagreed prescriptions. Winning states have value 1, exhausted/terminal losing states 0; otherwise

  V(h,μ) = max_γ Σ_y Pr(y | h,μ,γ) V(h · y, μ_{h·y}).

This is finite because every active player spends exactly one card per round. It is an exact **common-information team** formulation in the sense of Nayyar–Mahajan–Teneketzis; the maximization is over private-hand-to-card **maps**, not over actual hidden hands. It separates the full-information hindsight oracle (invalid strategy) from a theoretically optimal executable distributed rule (valid but computationally enormous). Deterministic maximization suffices for **average original-deal Bayesian victory probability**; a separate worst-case/minimax objective could legitimately need public randomization, as H300 showed. The implementation is not assumed tractable: the space of type-contingent maps is astronomical.

The previously successful H216/H196 original-deck public terminal solvers are *restricted terminal approximations* to this construction. H308 shows why remaining at the terminal stage misses large complementary opening opportunities.

## Preregistered *next* computational falsifier, not yet launched

1. Restrict candidate γ to a deliberately **small** public library containing incumbent actions, rotating ownership, single/double-copy private numerical monopoly certificates, and a few anti-collision cooperative alternatives. Each candidate is specified for ALL hypothetical compatible private hand types, not only the observed actor's real hand.
2. Extend one stage earlier than existing terminal solvers: optimize a two-stage public decision tree, with posterior conditioning separately for each possible attributable public reveal, and exact current H262/H216/H196-grade continuation at the leaves. Score complete-game wins on weighted original-deal worlds, **not** first-round counts, entropy, or physical hindsight. Beam search, sampled rollouts or alternating optimization may approximate the exact recursion, but must never use actual opposing hands.
3. Keep each player count its own optimized objective. FOUR needs early prefix alternative; FIVE and SIX both show substantial oracle complementarity. Full-deck exact belief support and the unequal FOUR 8/8/7/7 transition must pass skeptical independent tests.
4. Only after a new policy exists and passes full likelihood/one-card audits, freeze two NEW independently drawn 300+300 original standard deal blocks for each count against H262/H216/H196 and an identical-opening continuation control, with exact paired rescue/regression, failure seeds and physical replay. Require two positive blocks and exact p<.01 before any untouched independent championship holdout. Avoid training/test crossover on H308's previously consumed diagnostic deals.

**Counterintuitive thesis:** What looks like a strategy-selection problem is actually a **prescription-design problem**. The public signal is not merely a message; it is the irreversible vector of cards consumed while the state and private beliefs are evolving. Successful communication may require choosing actions that are *worse in the immediate round* but better when evaluated through their influence on the next public posterior and future survival. This is a testable conjecture, not a victory proof.
