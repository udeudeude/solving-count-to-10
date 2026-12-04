# Opening-aware Bayesian coordination in six-player STANDARD Count to 10

## Statement

The prior in the fourth-round exact Bayesian planner is a property of the **entire prescribed opening policy**, not just of the current count or the residual 12-card multiset. Changing even a single ownership row changes the likelihood of publicly attributable earlier actions. Using a BookSix posterior after a RebalancedSix opening is not an approximation with known accuracy; it is, generally, conditioning on the wrong generative model.

The implementation in `opening_aware_joint_six.py` combines a fixed deterministic opening with `joint_six.public_team_plan(history, "fixed", base)`. The base is `RebalancedSix()`, not `BookSix()`. The original two-seat BookSix strategy remains a control and the optional `base=None` retains its former behavior.

## Physically correct posterior

At the beginning of round four, six players each hold two cards, and the public record `H` consists of three rounds with separately attributable card reveals. The residual public multiplicities are `m_v = 3 - plays_H(v)` for values `v=1..10`, totaling 12.

For every candidate two-card pair `h_p` privately held by seat `p`, reconstruct its possible initial hand by adding its own three publicly revealed earlier cards. Re-run **the actual designated opening policy** on each earlier public prefix, retaining the pair only when all three reported selections match. The full feasible allocations are those assignments of pairs to all six seats that also use exactly the residual multiset.

The total weight of a feasible ordered allocation is the number of distinct physical-copy allocations yielding its pairs. Equivalently, sequentially assigning a pair `(a,b)` from counts `m` multiplies weight by `C(m_a,2)` when `a=b`, and by `m_a*m_b` otherwise, before removing its two copies. All 30 physical cards are exchangeable under the shuffled cyclic deal, so this counting gives the exact conditional probability after normalizing by total feasible weight.

No actual opponent hand is an argument to the public planner. The only input is `H` and the frozen deterministic opening code. Each real seat then looks up only its own remaining two-card pair in the common table.

## Conditional dominance theorem

Let `U_B(H,A)` be the physically weighted expected winning payoff of a public-contingent two-seat map `A` after opening policy `B` produced public history `H`. All four other players continue the agreed `B` fourth-round rule, and every seat plays its sole remaining card in round five. A winning outcome is evaluated from the fourth-round simultaneous reveals and the conservation-determined final reveals. All possible physical worlds have a nonnegative weight.

The team solver begins with the base fourth-round prescribed action for both nominated seats. Its first full coordinate pass optimizes every possible private pair decision for the first nominated seat while holding the second at base, giving precisely the single target-nominated exact Bayesian specialist's weighted payoff `S_B(H)`. Subsequent coordinate updates change a pair decision only if the exact weighted payoff strictly increases. Therefore the final two-seat public plan `J_B(H)` satisfies:

```
J_B(H) >= S_B(H) >= BASE_B(H)
```

for each physically reachable live public history `H`. Ties preserve the existing instruction. This is a deterministic mathematical statement for the exact model, **not** pointwise domination on physical deals and **not** global optimality: coordinate ascent can stop at a locally optimal team protocol. The statement does not compare different openings, because `H` itself has a different distribution when `B` changes.

## Comparing different openings without misconditioning

Let `R` be a random full physical deal and `H_B(R)` the attributable public history generated under opening `B`. If `Q_B(H)` is the exact conditional victory probability of the complete legal team policy from that history, then the law of total expectation gives

```
E_R[Q_B(H_B(R))] = P_R(policy B wins).
```

This identity is true separately for BookSix and RebalancedSix. On identically seeded full deals, averaging `Q_Rebalanced(H_Rebalanced(R)) - Q_Book(H_Book(R))` estimates their expected difference without sampling the remaining fourth- and fifth-round win indicator. It can substantially reduce variance but does not guarantee it always does. The two histories need not be identical; their **policy-conditioned** posteriors must be correct.

The optional information diagnostic `log2(7,484,400 / M_B(H))` uses the public feasible-allocation mass `M_B(H)`. Because its baseline conditions on a post-three-round residual multiset and any comparison may further restrict to histories live under both openings, call it a *conditional support-reduction statistic*, not unqualified Shannon mutual information and not a causal measure of win probability.

## Scope and falsification

1. Six-player STANDARD only: one legal card per active player per round; three indistinguishable-value copies in the 30-card deck; the last round is forced.
2. No after-deal discussion, hand reveal, or hidden-opponent-hand access. Simulated hands in exact expectation are hypothetical and constrained by public attributable choices.
3. Earlier rounds are **identical** between each opening and its own Bayesian continuation. The changed opening may alter public histories; this is allowed.
4. Four-player and five-player variants require separately conditioned posterior models and cannot silently inherit the six-player theorem.
5. Test independent physical-mass normalization, single-seat marginal parity (including duplicate-only forced pairs), canonical replay, and BookSix backward compatibility. A development-cohort advantage is a hypothesis until independent paired holdouts confirm it. The reigning four-seat BestValueFourthSix must be compared separately before a six-player champion changes.

See `RESEARCH_LOG.md` Session 37, `test_opening_aware_joint_six.py`, `test_opening_aware_independent.py`, `confirm_opening_aware_six.py` and `opening_cross_expected.py` for frozen seeds, regression examples and empirical limitations.
