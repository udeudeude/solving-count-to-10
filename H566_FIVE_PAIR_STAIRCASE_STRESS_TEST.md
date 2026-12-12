# H566: Five-player rank-pair factorization and the chronology trap

**December 11, 2026.** Primary research target: FIVE-player STANDARD, exactly one card per seat per simultaneous row, six rows, all 30 original cards used. This report contrasts a new **universal combinatorial scheduling theorem** with an exact class of physically winnable deals where that otherwise idealized schedule **cannot win**. FOUR and SIX are used only as mathematical comparison; no THREE optimization and no championship holdouts.

## Theorem 1: EVERY FIVE deal has a perfectly balanced, collision-free six-row schedule

Partition ranks into five adjacent pairs:

`P1=(1,2), P2=(3,4), P3=(5,6), P4=(7,8), P5=(9,10)`.

Every one of the five players holds exactly six cards. Every pair contains exactly six physical cards, regardless of who owns them.

Construct a bipartite **multigraph**, with a vertex for each of five players on one side, and a vertex for each of five rank pairs on the other. A physical card is an edge connecting its owner to its pair. **Every vertex has degree six.** A six-regular bipartite multigraph has a perfect matching by Hall's theorem. Delete the matching, leaving a five-regular bipartite multigraph. Repeat to obtain six disjoint perfect matchings.

These matchings are six simultaneous rows. In every row each player plays exactly one card, and each adjacent pair supplies exactly one card. Therefore **every row has five distinct ranks**, and all original thirty physical cards are used. No per-deal exceptions or private postdeal communication are assumed in this retrospective existence theorem.

[Standard-library constructive matching algorithm](h566_five_pair_math.py). This strictly strengthens H562's unconditional FIVE collision-free full-round scheduling theorem by establishing the *additional five rank-pair quotas* in every row.

## Theorem 2: if this pair-balanced schedule wins, it MUST have a staircase

Let `t_r` be the time rank `r` counts. A six-row successful pair-balanced game must count all ranks with nondecreasing `t_1,...,t_10`. The two members of any adjacent rank pair **cannot count in the same row**, because that row contains just one card from the pair. Thus, for each of five pairs, `t_(2g)>t_(2g-1)`.

There are five such strictly increasing boundaries, while the total passage from the first possible row (0) to the last (5) permits **at most five strict row increases**. Consequently every pair boundary must advance by exactly one row, and every boundary *between* adjacent pairs must advance by zero. Since all five transitions are required, the only possible counting chronology is:

| Round (1-based) | New ranks required to count |
|---|---|
| 1 | 1 |
| 2 | 2, 3 |
| 3 | 4, 5 |
| 4 | 6, 7 |
| 5 | 8, 9 |
| 6 | 10 |

The rows may contain other ranks as filler, but each round must contain exactly one card from each rank pair. This schedule is here called the **rigid staircase**. The H566 [exact mixed-integer solver](h566_five_staircase_milp.py) decides whether this specific schedule is physically possible. Under pair-balanced constraints it is also an exact test for whether **any winning** six-row schedule exists. A solver timeout is inconclusive; infeasibility under this template says **nothing** about unrestricted game impossibility.

## Theorem 3: eight deterministic local obstructions, with exact original-deal probability

For each middle row `t=1,2,3,4` (zero-indexed), staircase demands the simultaneous counted ranks `2t` and `2t+1`.

* **Two mandatory cards in one seat:** If one player holds all three physical copies of both ranks `2t` and `2t+1`, only that player can supply either rank; playing both simultaneously is impossible. These four offending six-card hands are `222333`, `444555`, `666777`, `888999`.
* **No legal card in one seat:** If one player instead holds all three copies of both `2t-1` and `2t+2`, neither rank is permitted in row `t`: the immediately preceding rank pair must contribute `2t` and the immediately following pair must contribute `2t+1`. That player must play one card, but has no admissible card. These four hands are `111444`, `333666`, `555888`, `777(10)(10)(10)`.

Either motif is a rigorous counterexample to **pair-balanced universal winning**, not a counterexample to actual full-information winning. The eight edges `(2,3),(4,5),(6,7),(8,9),(1,4),(3,6),(5,8),(7,10)` form two disjoint paths of length four on ranks 1 through 10. Their matching-count polynomial is

`(1+4z+3z²)² = 1+8z+22z²+24z³+9z⁴`.

For a particular `k`-edge set of disjoint six-card rank bundles, the probability that each bundle monopolizes a different six-card seat in a uniformly random original FIVE deal is

`(5)_k / [C(30,6) C(24,6) ... C(30-6(k-1),6)]`.

Events whose rank bundles overlap cannot coexist; inclusion-exclusion with coefficients `8,22,24,9` gives the **exact probability of at least one of these eight sufficient failure motifs**:

`256506093533 / 3807983798859240 = 0.00006736008005334521`, about **one original deal in 14,845.59**.

This is a rigorous lower bound on the probability that rigid staircase fails. The failure probability of the complete unrestricted game is NOT bounded below by this number.

## Three independently replayable physical winners that disprove staircase universality

[Independent physical-engine tests](test_h566_five_pair_math.py) reproduce each complete 30-card deal and an explicit actual-game winning schedule, with no row collisions and one card per player. All three lose **only** the pair-balanced staircase restriction.

1. **Mandatory rank collision**, original seed `20601238622`: seat 3 holds exactly `666777`. The staircase's fourth row needs both 6 and 7, which only seat 3 can supply. Yet a different complete six-row rainbow schedule counts 1 through 10.
2. **Stranded seat:** seat 0 holds exactly `111444`. The staircase's second row must contain 2 and 3; its pair quotas prohibit both of seat 0's possible values. A different rainbow schedule still wins the unrestricted game.
3. **Global resource deadlock (not explained by any of eight local motifs):** seat 0 holds `444888`, seat 3 holds `333999`. In the staircase, row 2 forces seat 3 to play 3 and seat 0 to play 8; row 3 forces seat 0 to play 4 and seat 3 to play 9; row 4 forces seat 0 to play 4 and seat 3 to play 9; row 5 forces seat 0 to play 8 and seat 3 to play 9. Seat 3's remaining two cards for rows 1 and 6 must therefore both be 3, which forces seat 0 to play 8 in both. Seat 0 would have to play **four** rank-8 cards, impossible since only three exist. Yet the [test fixture](test_h566_five_pair_math.py) gives a legitimate unrestricted six-row rainbow win. Thus the eight local motifs are NOT a complete obstruction classification.

The third witness proves a **global multirow depletion obstruction**, not merely a bad simultaneous rank-to-seat matching. Its impossibility follows directly from card conservation and pair quotas; the solver is an independent check.

## Reproducible development data and strict limits of interpretation

**Frozen original physical FIVE deals**, seeds `20601232000..20601241999`, 10,000 total: exact staircase mixed-integer feasibility on **9,999/10,000**, infeasible on **one** (seed 20601238622; provable six-seven monopoly). No unresolved timeouts in the local completed cohort. These are *template* feasibilities, not playable private-hand rates.

**Adversarial cohort:** [targeted stress script](h566_targeted_staircase_stress.py) fixes one seat to hold three copies each of every unordered pair of ranks, tests all **45 pairs x 40 fresh physical completions = 1,800 deals**, and gives **1,479 feasible, 321 infeasible, zero unresolved**. Exactly **320** failures belong to the eight guaranteed all-failure motifs (8 pairs x 40), plus **one** additional failure for seat `444888` combined with another seat `333999`. This designed adversarial sample is NOT an estimate of random original-deal failure rates.

**Separate ordinary one-factorization baseline:** one deterministic complete pair-balanced schedule per deal, followed by optimal ordering of those *fixed* six rows, won **5,922/10,000** original random physical deals generated by sequential shuffles from `Random(20601233000)`. The algorithm is an omniscient offline constructor; this 59.22% is **neither** a legal play-strategy result **nor** an upper bound on full-information winning. Two of those ten thousand deals had a certified local staircase motif. Choosing an arbitrary otherwise perfect card allocation can badly degrade chronological counting.

All of the above concern FIVE standard only; FOUR and SIX remain under their separate qualified champion procedures. No new legal private-hand strategy was promoted. Qualified complete-game champions remain **FOUR H384, FIVE H398, SIX H196**; no untouched championship holdouts were used.

## Independent checks and research consequence

[Proof/construction and probability source](h566_five_pair_math.py) · [Real-game skeptic](test_h566_five_pair_math.py) · [Exact mixed-integer staircase test](h566_five_staircase_milp.py) · [Independent strict template/physical replay test](test_h566_five_staircase_milp.py) · [45-pair adversarial grid](h566_targeted_staircase_stress.py) · [four-job GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h566-five-pair-staircase.yml).

The general Hall-matching factorization and rational eight-motif calculation are proofs. Numerical 10,000/1,800 cohorts are reproducible observations that should be treated as **locally verified**, pending independent workflow results. The three negative witnesses have explicit human-understandable arguments, and independent unrestricted winning schedules.

**Next research target:** replace fixed adjacent pairs with a *deal-adaptive perfect matching of the ten ranks* or admit a controlled number of pair-quota deviations, chosen to avoid both local seam monopolies and global depletion traps. This suggests the previously missing component in H562's rainbow theorem is **chronological design, not card distribution**. Any improvement for the playable FIVE variant must be expressed as a public-history/private-hand policy, use the correct induced Bayesian posterior, and be tested on frozen whole-game paired original deals rather than retrospective all-hands schedules. In parallel, continue adversarial exact FOUR/FIVE impossibility search; none of the H566 examples is an impossible unrestricted deal.
