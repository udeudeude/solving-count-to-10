# H165 constructive SIX STANDARD physical two-seat synergy witness

**Exact game theorem, not a champion claim.** There is a physically legal SIX STANDARD complete deal with a public three-round prefix, such that switching neither of two players' fourth-round cards individually can win, but switching both cards together wins. This proves the game payoff can exhibit strict two-person strategic complementarity, not just a toy payoff table. It does NOT establish that H126's particular opening can reach this prefix under its deterministic policy, nor that the H165 conditional posterior will find a profitable pairwise change.

## Full 30-card witness

Each of six players initially holds five cards. The first three publicly attributable simultaneous rounds consist of these cards in seat order 0..5:

| Round | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 4 | Seat 5 | Target after round |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 5 | 2 | 3 | 1 | 8 | 6 |
| 2 | 1 | 8 | 10 | 3 | 10 | 6 | 7 |
| 3 | 7 | 1 | 9 | 7 | 5 | 5 | 7 |

Remaining private pairs, in seat order, are **(9,9), (4,10), (3,6), (6,7), (2,8), (2,4)**. These 18 public plus 12 residual cards contain exactly **three copies of each rank 1..10**, and each seat previously played three of its original five cards. Thus there is no postdeal talk, illegal action, invented card or privately revealed opponent pair in this actual-game existence proof. A public predeal convention can prescribe each seat's first three actions; the explicit residual pairs are disclosed only here as proof material, not to a live policy.

At the fourth round, target **7**, suppose all seats' action is initially (9,10,6,6,8,2). Seat 1 can switch 10 to 4; seat 4 can switch 8 to 2.

| Fourth-round choice | Round-five terminal target | Victory? |
|---|---:|---|
| Neither switches | 8 | No |
| Only seat 1 switches | 8 | No |
| Only seat 4 switches | 10 | No |
| **Both switch** | **11** | **Yes** |

In the double-switch case the forced final cards are (9,10,3,7,8,4): ranks 7,8,9,10 each appear **exactly once** in the fifth round, so the target advances from 7 through 10. In either unilateral-switch case it cannot. The game engine and an independent trace-replay auditor mechanically verify all four counterfactual outcomes.

**Decision-theoretic identity.** For a fixed, publicly agreed contingent team codebook C and conditional physical worlds of nonnegative integer multiplicity, write G_i for the change in conditional winning mass from switching one seat/private-pair table entry i, and I_ij for the nonadditive interaction of switching entries i and j in *different* seats. Then switching both changes winning mass by exactly G_i + G_j + I_ij. Consequently each G_i may be nonpositive even though the joint change is positive. This is an algebraic identity, independent of sampling, and is exhaustively tested on all binary payoff maps for two and three seats. The H165 live challenger selects a positive pairwise change using only public-history-compatible hypothetical deals. Its mathematical conditional improvement does not guarantee higher victory frequency in any finite cohort.

[Reproducible original-game witness test](test_h165_physical_witness.py) · [Prospective conditional-posterior experiment](H165_JOINT_CODEBOOK_PROTOCOL.md).
