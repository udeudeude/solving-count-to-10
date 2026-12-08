# H257: two remaining tens need exactly one penultimate claimant

8 December 2026. [Source](h257_terminal_two_tens.py), [independent original-engine skeptic tests](test_h257_terminal_two_tens.py), [prospective full-game protocol](H257_FROZEN_TWO_TENS_PROTOCOL.md).

**Hypotheses:** At penultimate simultaneous STANDARD round, public target is 10 and exactly one of the original three physical tens appeared earlier. Two remain in private hands. Every active seat plays one card; after the following compulsory final turn, counting succeeds **if and only if exactly one of the two remaining tens is played now**.

**Proof:** If one ten appears now, its unique rank counts target 10. If zero appear, both tens remain and are simultaneously forced in the final turn, so neither is unique. If both appear now, neither is unique and no ten survives. The result uses the original public unique-rank counting rule; it does not assume knowledge of opponents' hands.

**Uniform fixed-size PUBLIC lottery, sampled independently before dealing:**

- FOUR residual capacities are (2,2,1,1). Publicly elect exactly one of long seats 0 and 1. Short seats play compulsorily; a long seat holding two tens plays one; a long singleton-ten holder plays 10 only if elected. Exhaustive allocation census has eight physically possible rank-ten allocations: probability **1** for three allocation types, **1/2** for four, **0** for the allocation with the two tens compulsorily held by short seats 2 and 3. In particular two long singletons succeed with probability 1, while short+long succeeds with 1/2. No protocol can rescue two compulsory short ten plays. Thus FOUR does **not** have H256's pointwise win theorem at two remaining copies.
- FIVE, six possible cards per player and five two-card residual hands: elect 2 of 5. For two singleton-ten holders, exactly one elected has probability `2*2*3/(5*4) = 3/5`; for both tens in one hand, play one now and the other compulsory last, success 1.
- SIX, five initial cards per seat and six two-card residual hands: elect 3 of 6. Two singleton holders split exactly when one is selected, probability `2*3*3/(6*5) = 3/5`; two tens in one hand always succeed.

**Optimality is restricted to this predeal fixed-size public-subset election family.** For n equal-length seats and k elected, chance of separating two singleton holders equals `2*k*(n-k)/(n*(n-1))`, maximized by k nearest n/2. SIX/FIVE 60% beats the 50% from two independent private fair coins on those same hidden configurations. This is not an optimum over arbitrary private-information policies, and not a whole-game victory rate.

The independent skeptical enumerator replays an actual penultimate round AND compulsory final round for all 8+15+21 physical allocations and every public subset. Complete original 30-card FOUR/FIVE/SIX scripted worlds reaching this trigger have been constructed: an early rank10 publicly discarded harmlessly at target1; two other tens survive with separate long/two-card holders. Naively playing both now loses, while the PUBLIC lottery wins all 2/2 FOUR choices, 6/10 FIVE and 12/20 SIX. **These constructed worlds do not imply a rescue against H220/H216/H196.**

The real test is prospective, matched, independently seeded ORIGINAL standard games [H257 protocol](H257_FROZEN_TWO_TENS_PROTOCOL.md). On any nontrigger all policies are identical; the champion's posterior before the penultimate intervention is unchanged, and final actions are compulsory. No changed-history Bayesian posterior can leak another player's hand. Do not promote an empirical champion without passing the specified independent and untouched gates.
