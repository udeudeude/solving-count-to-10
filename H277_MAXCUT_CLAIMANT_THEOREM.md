# H277 exact theorem: public target allocation is weighted MAX-CUT

**Mathematical result, 8 December 2026. This is NOT a complete-game strategy, a conditioned empirical ownership estimate, or additional victories.** [Executable theorem](h277_public_claim_maxcut.py) · [independent physical and algebraic checks](test_h277_public_claim_maxcut.py).

## Statement

When precisely two copies of the current target rank remain, each seat either holds zero, one, or both. A publicly appointed set S claims the target whenever possessing it. Any outsider privately possessing **both** outstanding copies also claims (sound numerical monopoly certificate). Other outsiders must refrain from claiming the target if a physical alternative exists. This is legal at the third-last one-card rounds for FOUR/FIVE/SIX, where each hand has at least two cards, including FOUR's 3/3/2/2 residual sizes.

For any nonnegative **joint posterior weight** `w_ij` for the two surviving target copies to belong to seats i,j (unordered, allowing i=j) and any collision penalty lambda >=0, the unnormalized local score, unique successful target counts minus lambda times fatal simultaneous double claims, is:

`F(S) = M + sum_{i<j} w_ij * [1(i in S) XOR 1(j in S) - lambda*1(i in S AND j in S)]`,

where `M=sum_i w_ii` is independent of the appointed seats. An exact graph interpretation: split-holder pairs are weighted edges, publicly appointed seats form one shore of a cut, each crossing edge provides one unique target play, and each edge within the appointed shore imposes a collision penalty.

**At lambda=0, choosing the locally optimal claimant set is exactly a weighted MAX-CUT problem.** At lambda>0, it is a nonmonotone submodular quadratic optimization problem. In particular for any claimant set S excluding a,b, the discrete cross difference of adding a,b is **-(2+lambda) w_ab**, never positive. This is a rigorous negative-correlation structure for *arbitrary history-conditioned posteriors*, not just independent uniform slot assumptions. For 4/5/6 players only 16, 32, or 64 subsets are required for exact exhaustive optimization. This never uses a live opponent's hand: the weights would have to be computed from public history and a preagreed likelihood.

## Exact policy-blind physical-slot illustrations

For illustrative *uniform two-target placements*, after the first five FOUR rounds capacities are (3,3,2,2), after first three FIVE rounds (3,3,3,3,3), and after first two SIX rounds (3,3,3,3,3,3). Complete physical-pair sample spaces have 45, 105, 153 possibilities.

| Players | Optimal claimant count at lambda=0 | Local optimum at lambda=1 | Critical penalty transitions |
|---|---|---|---|
| FOUR | Two, one long and one short; 33/45 unique, 6/45 collisions | ONE long owner, 29/45 unique, zero collisions | 2/3 (long+short -> two shorts), 3/4 (two shorts -> one long) |
| FIVE | Two, 69/105 unique, 9/105 collisions | TWO, local reward 60/105 | lambda=2 (two -> one) |
| SIX | Three, 99/153 unique, 27/153 collisions | TWO, local reward 81/153 | lambda=1/2 (three -> two), lambda=3 (two -> one) |

These phase transitions are exact from exhaustive enumeration of all 16+32+64 public subsets. At ties, either number of claimants can optimize. **The uniformly optimal local claimant count differs by player count and collision price.** It cannot be inferred by automatically copying FOUR's anti-collision rule to SIX, nor does this score include the downstream scarcity of target cards.

## Proof and limitations

For a monopoly world i=i, the holder proves no competitor can possess target and necessarily makes exactly one claim, regardless of public appointment: fixed contribution M. For split worlds i<j: if exactly one of {i,j} is authorized, exactly one claim occurs; if both authorized, exactly two occur; if neither, none. Sum each weighted world's payoff. Expressing the crossing indicator as x_i+x_j-2x_i*x_j gives F(S)=M+sum w_ij(x_i+x_j-(2+lambda)x_i*x_j). The only second difference for distinct a,b is -(2+lambda)w_ab. Independently exhaustively verify for all public subsets across all count-specific capacities, and verify separate physical simulator and algebraic expressions on random correlated joint posteriors.

**Caution:** This is a local counting objective with an *externally chosen* collision penalty. Neither lambda nor the true public-history joint posterior is established by the theorem. The non-greedy, perhaps intentionally silent team behavior it recommends must be judged against actual full-game H196/H216/H262 victories. That is a falsifiable research program, not a champion upgrade.
