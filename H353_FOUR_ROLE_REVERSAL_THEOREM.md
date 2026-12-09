# H353 exact FOUR seven-round-original seat-role reversal: less immediate progress, more progress through rank three

**9 December 2026 mathematical theorem, narrow scope.** [Executable global exhaustive search](h353_four_role_reversal.py) · [original 24,036,012,000-slot weighted model](h352_three_rank_exact.py) · [independent skeptical unit tests](test_h353_four_role_reversal.py). This concerns the first simultaneous FOUR round only, with genuine physical original unequal **8/8/7/7** hands and one card per seat. The real game still has **seven full rounds**, and the two eighth cards are never played. No entire-game victories are asserted.

The rank-one, rank-two, rank-three priority and private >=2-copy certificates are exactly [H352](H352_FIRST_THREE_RANK_THEOREM.md). H352 held rank-one singleton nominee at seat0 and rank-two at seat1, and exhaustively optimized a one- or two-seat rank-three nominee list. H353 **removes that constraint** by testing every one of the four rank-one nominees, every one of the four rank-two nominees (including possible collocation), and every one- or two-seat rank-three list: **4×4×(4+6) = 160 complete distinct playable predeal rank1..3 nomination charts**, each evaluated against every original physical rank1..3 allocation.

**Exact unexpected reversal:** The globally best **two-rank-three-nominee** arrangement is rank1 **seat2** (a *smaller seven-card hand*), rank2 **seat0** (an eight-card hand), rank3 **seats1 and2**. Symmetric renamings tie. Compare H352's original best rank1 seat0, rank2 seat1, rank3 seats0 and2:

| First-round event | H352 fixed seat0/1 optimum | H353 global 160-chart optimum | H353 change |
| --- | ---: | ---: | ---: |
| Count rank 1 uniquely | 18,399,981,600 /24,036,012,000 = **76.552%** | 18,192,774,600 = **75.690%** | **−0.862 percentage points** |
| Count through ranks 1 and 2 | 12,721,447,200 = **52.927%** | 12,617,694,936 = **52.495%** | **−0.432 points** |
| Count through ranks 1, 2 and 3 | 7,939,460,816 = **33.032%** | 8,075,654,944 = **33.598%** | **+0.567 points** |

So even for nested progress events, the **best** chance to reach rank3 can require knowingly sacrificing the chances to reach rank1 and rank2. The larger-hand nominee which is locally better at rank1 is NOT necessarily best when seat-specific simultaneous card consumption and later-rank claims matter. This is a full exact-population reversal within a restricted legal first-row strategy family, not a Monte Carlo curiosity.

The exact best *single* rank-three nominee over all role assignments counts through three on **7,485,543,408/24,036,012,000 = 31.143%**, using rank1 a long seat, rank2 a distinct short seat, and rank3 the OTHER short seat. By contrast the best two-rank-three chart reaches **33.598%**, but its collateral rank-three double spending is greater. These optima are not claims about ranks4..10, later public histories, or legal full-game victory.

**Proof:** The H352 enumerator calculates multinomial-original integer weights of each allocation `a_i,b_i,c_i`, sums over all 24,036,012,000 actual slot choices, and selects each seat's move exclusively from its own (private) counts and public agreed nominees. H353 separately loops over all 160 nominee charts, rejects no physical worlds, and compares exact integer measures; the paired exact result holds independently of random seeds. New tests recompute this global maximum, verify the nested reversal, sample truly original random deals independently as a sanity check, and ensure every first move is held privately and never triples a protected opening rank.

**Strategy implication:** Treat the multi-rank opening as a genuine distributed assignment/covering problem, not sequentially optimizing the first rank, then second rank, then third rank. The practical consequence remains unproven because the rest of the game can squander or exploit early card expenditures. H352 already registered six disjoint original 5,000-deal cross-count first-row comparisons. Future actual complete-game work MUST rebuild the original physical posterior under the changed nominee protocol; no transplantation of H262's old model and no premature championship holdouts.
