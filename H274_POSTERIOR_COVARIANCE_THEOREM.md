# H274: Exact posterior covariance identity for rank-claimant backups

**Status:** Mathematical theorem, independently executable tests, **not** a whole-game success theorem. Derived 8 December 2026 after H272's negative FIVE result, before reading the H273 FIVE/SIX source-census outcomes.

Assume a third-last simultaneous one-card turn where exactly **two copies of the required rank remain**. Their holders define a random unordered pair of seat identities (repetition allowed when both copies are in the same hand). The distribution may be **any** legally supported, public-history-conditioned distribution, including strongly correlated seats; uniformity, independence, and equal hand sizes are NOT assumed.

For a designated first claimant i, consider appointing a second public claimant j. A nominated claimant plays the target if holding it; an outsider with **both** copies invokes the safe private numerical monopoly certificate; all others avoid target. Let:

- M = probability the surviving pair lies together in **one** hand, anywhere.
- p_i = probability seat i holds **exactly one** copy.
- p_j = probability seat j holds **exactly one** copy.
- c_ij = probability seats i and j **each hold exactly one** copy (one copy at each).

**Exact local outcomes:**

- With only claimant i: P(unique target)=M+p_i; P(collision)=0.
- With claimants i and j: P(unique target)=M+p_i+p_j-2c_ij; P(collision)=c_ij.
- Therefore the increase in unique claims from appointing j is exactly **p_j-2c_ij**.
- If a fatal double claim has local cost λ ≥ 0 relative to a unique claim's value +1, the change in expected utility is **Δ(j|i)=p_j-(2+λ)c_ij**. A backup is locally beneficial exactly when **p_j>(2+λ)c_ij**. At equality the schemes tie.

**Proof:** If the copies share a hand, exactly one player claims under either policy, appointed or not, due to the private double-copy certificate. Otherwise copies occupy two distinct hands. The singleton i or j wins uniquely when exactly one of them is nominated and holds a copy, the pair collides precisely when both nominated distinct seats hold a copy, and no nominated holder stays silent. The mutually exclusive occupancy partition produces the identities by indicator counting, pointwise per hidden world. Linearity makes the equations valid for *any* posterior mixture.

## A counterintuitive concrete distribution

Consider an incumbent nominee seat 0 and two possible backup seats 1 or 2. Conditioned on some public state, posit this hypothetical distribution over legal two-copy placements (other seats may have zero probability):

| Surviving target holders | Probability |
|---|---:|
| 0 and 1 | 0.4 |
| 1 and 2 | 0.3 |
| 0 and 2 | 0.1 |
| 1 and 1 | 0.2 |

Seat **1** holds at least one copy in **90%** of worlds, but as backup it has p_1=0.7 and c_01=0.4, so **Δ(1|0)=-0.1** even with zero collision penalty. Seat **2** holds the target in only **40%** of worlds, yet p_2=0.4, c_02=0.1, so **Δ(2|0)=+0.2**. A backup who is *less likely to own the required card* can deliver more reliable counting, purely because their ownership is less correlated with the first claimant's.

For fatal-collision cost λ=3, the changes become -1.3 and -0.1, respectively, making **no backup** optimal against either. The distributions illustrate a possible mathematical reversal, not a claim that actual game histories have these precise frequencies.

## Implications and limitations

1. Public target-owner *marginals alone cannot rank backups*. The JOINT, history-conditioned event c_ij is essential. This explains why H266 choosing individually promising seats and H272 adding a second nominee did not reliably convert to whole-game victories.
2. The theorem is *local*. A unique claim can expend a target needed later, or trigger an incompatible subsequent response. One rank successfully counted is a necessary step, not sufficient for winning.
3. The correct probabilities require **original thirty-card, policy-conditioned** belief reconstruction using attributed plays, not a uniform slot approximation or opponent-hand inspection. The physical H273 source-only census may estimate useful patterns but cannot by itself authorize a live oracle.
4. FOUR's unequal remaining capacities (3/3/2/2 at this cut) pose no problem because the theorem is pointwise, not symmetry-dependent.

**Independent verification:** [standalone algebra and exhaustive enumerator](h274_posterior_pair_identity.py), [random-weight adversarial tests](test_h274_posterior_pair_identity.py). Separate exact slot combinatorics in [H272](H272_RISK_LIVENESS_THEOREM.md).

**Research recommendation:** Test jointly calibrated *pair risk* rather than just who most likely holds target. Demand repeatability and whole-game wins on new frozen original-deck seeds; high collision penalties may imply never using a backup at all.
