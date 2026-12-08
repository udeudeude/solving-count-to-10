# H272: exact risk-liveness geometry for elected rank claimants

Two copies of the currently required rank survive. Condition only on an unordered uniformly chosen pair of residual physical slots. The publicly eligible seat subset S is selected from *public history*; mathematically S is fixed when conditioning on residual capacities. An elected player holding the target claims once; a non-elected player claims iff privately holding both copies. All other players have legal non-target alternatives.

Let N=sum(c_i), A=sum(c_i : i in S). The exact counts among C(N,2) unordered slot pairs are

- **Exactly one target claim** U=A(N-A)+sum_i C(c_i,2). The second sum includes all seats because an outsider with both copies knows no other holder can claim.
- **At least two simultaneous claims** C=sum_{i<j, i,j in S} c_i c_j. These are necessarily exactly two since only two target copies survive, and they irretrievably consume the missing rank.
- **No target claim** Z=C(N-A,2)-sum_{i not in S} C(c_i,2), corresponding to the target split between distinct unelected seats.

U+C+Z=C(N,2). Enumerating *every* unordered slot pair for every authorized nonempty seat subset independently checks these formulae. This is policy-blind, NOT the conditional posterior of actual game histories and NOT a whole-game winning theorem.

| Capacities; elected pair | Unique | Collision | Silent |
|---|---:|---:|---:|
| FOUR (3,3,2,2); one long and one short | 33/45 | 6/45 | 6/45 |
| FIVE (3,3,3,3,3); any pair | 69/105 | 9/105 | 27/105 |
| SIX (3,3,3,3,3,3); any pair | 90/153 | 9/153 | 54/153 |

Interesting exact contrast: in FIVE, adding the safe double-certificate to TWO claimants gives **more unique counts** than THREE uncertified claimants (69 vs 63 out of 105), while one-third as many target collisions (9 vs 27). In SIX it yields **equal** unique counts (90/153) with one-third the collisions (9 vs 27). A certificate can replace an entire publicly authorized seat without adding collision risk. These are aggregate two-copy placements, not pointwise dominance and not complete-game success claims.

The same model yields a locally Pareto-optimal tradeoff. For FIVE, k=1 owner+double gives U=51/105,C=0; k=2 gives 69/105,9/105; k>=3 is dominated. For SIX, k=1 gives 63/153,0; k=2 gives 90/153,9/153; k=3 gives 99/153,27/153; k>=4 is dominated. In FOUR the two-seat optimum under equal-risk comparisons requires respecting unequal 3/3/2/2 hand lengths, unlike the other counts.

Why the limitation matters: public history may concentrate both target cards very differently from uniform slots, and if both surviving copies are spent together, victory becomes impossible. Only frozen, fully coherent original-deal paired tests can decide whether this mechanism is useful.


## An exact risk penalty threshold, not a victory prediction

Under the same deliberately uniform slot model, assign each unique target claim utility +1, an elected-seat target collision penalty -lambda, and silence utility 0. The expected local score is U - lambda*C, using the fractions above. Exhaustive comparison over **every nonempty publicly authorized seat subset** gives:

- FIVE: one elected seat is optimal for lambda > 2, two for 0 <= lambda < 2; tie at lambda=2. A third seat is weakly dominated by two whenever lambda >= 0.
- SIX: one seat is optimal for lambda > 3; two seats for 1/2 < lambda < 3; three seats for 0 <= lambda < 1/2. At boundaries the neighboring schemes tie.
- FOUR (unequal capacity, private doubles): single LONG owner is optimal for lambda > 3/4; a pair of SHORT owners for 1/2 < lambda < 3/4; a LONG+SHORT pair for 0 <= lambda < 1/2, with ties at both boundaries. These calculations describe arbitrary owner sets under policy-blind residual slots, not H262's historically advantageous public short-owner selection.

These exact phase transitions reveal a limitation of comparing only how frequently a target is uniquely counted. A collision of the last two copies is fatal, whereas uniquely counting a target is merely *necessary*, not sufficient, for victory. The implied effective penalty in whole-game success may be much larger than the local +1 convention, and can vary sharply with the public transcript. Therefore the most plausible outcome of H272 may be an empirical loss even though its immediate uniqueness rate increases. This is an explicit **skeptical prior to outcomes**, not a retrofitted explanation.
