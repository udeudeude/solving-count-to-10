# H291 theorem: FOUR's original-physical terminal target-ten codebook is an exact integer minimum cut

**Proved reduction, independently verified against actual original `game.py`; December 8, 2026.** [Implementation](h291_graphcut_four.py) · [four skeptical tests](test_h291_graphcut_four.py) · [independent passing workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48142525157) · [complete original-game results](H291_COMPLETED_RESULTS.md).

## Setting and physical cases

Original FOUR STANDARD deals: the two long seats have eight cards and two short seats seven. After six publicly attributable simultaneous one-card rounds, the long seats have private two-card hands; short seats have one forced card each. Consider public target rank **10**, with one remaining round in which all four seats play, followed, unless already won, by an eighth round in which only the two long seats play. The public transcript fully specifies the reference H262 first-six-round policy and physical original-deck likelihood. For any possible original residual hand type, rank-10 action choices are binary: play a 10 now when holding a 10/non-10 pair or play the non-10 instead. A hand with no 10, or two indistinguishable 10s, has a forced effective rank-10 action. At target10 any non-10 is obsolete, so the identity of the non-10 alternative is irrelevant to eventual counted rank10.

Let x,y be long seats' binary indicators of playing 10 in the seventh round. If both long hands are flexible (one10 and one non10), rank10 occurs in at most one short hand, because there are exactly three physical copies.

When **zero** short hands contain a 10, the physical full-game terminal outcome table is an exclusive-or:
  
| x / y | y=0 | y=1 |
|---|---:|---:|
| x=0 | 0 | 1 |
| x=1 | 1 | 0 |

If neither plays10 now, both long seats play10 simultaneously next round, losing; if both play10 now, they collide; if exactly one plays10, the team counts 10 now.

When **exactly one** short hand contains10, the complete two-round terminal table is a negated conjunction:

| x / y | y=0 | y=1 |
|---|---:|---:|
| x=0 | 1 | 1 |
| x=1 | 1 | 0 |

For (x,y)=(0,0) the short singleton10 wins immediately. For exactly one voluntary long10, both 10s collide this round but the other long seat has a final singleton10 next round, and succeeds. When both long seats volunteer10 simultaneously, all three copies are expended, so the team loses. If either long type is not flexible, the corresponding decision is forced and the factor is purely a unary potential. Other public targets are not covered by this theorem.

## Attractive interaction and exact graph reduction

Replace seat1's decision by **z=1-y**. For each original-physical hypothetical posterior world w with positive integer initial-deal weight `m_w`, define the transformed payoff g(x,z). Its cross-difference
`g(0,0)+g(1,1)-g(0,1)-g(1,0)`
is nonnegative: exactly **2** for the exclusive-or table, **1** for negated conjunction and **0** for a forced action (multiply by m_w when weighted). Thus the complete original-posterior expected winning score is a sum of attractive pairwise binary potentials, one factor for each compatible pair of own-hand types at the two long seats.

For any factor write `g(x,z)=g00 + a*x+b*z+w*x*z`, with `a=g10-g00`, `b=g01-g00`, `w=g00+g11-g01-g10 >=0`. The exact identity `2*x*z=x+z-|x-z|` transforms maximizing the weighted g into minimizing, up to an irrelevant constant,

`(-2*a-w)*x + (-2*b-w)*z + w*|x-z|`.

Sum these terms across every legal original-physical posterior world, maintaining integer weight. Every private long-seat residual pair becomes a graph vertex. Add a nonnegative cut edge for each interacting pair and source/sink edges for the signed unary terms. Standard source-reachable vertex labeling in the minimum s-t cut globally minimizes the objective over **all** publicly preagreed own-hand response tables simultaneously, not merely one-response-at-a-time coordinate descent.

The graph is constructed entirely from the PUBLIC six-round attributed history, deterministic known reference policy and all H262-compatible **hypothetical** original deals. It does **not** observe the actual opponent's residual hand. Every live player computes or uses the same preagreed codebook and chooses its own response indexed by its **own** pair only, respecting no speech after dealing.

This is a proof of exact *restricted terminal target10 codebook* optimization, NOT a proof of whole-game universal solvability or any causal improvement from global planning.

## Verification and a counterintuitive near-null

Independently checked with the current `test_h291_graphcut_four.py` (4/4 PASS): (1) min-cut versus independent brute-force optimum on 630 random weighted signed-unary graphs up to seven vertices; (2) the two actual terminal XOR/NAND physical tables using the original physics; (3) physical unchanged opening, legal original one-card trace and full independent replay on 45 original FOUR games; (4) original H262 posterior mass identical and all H291 exact scores weakly dominating the H262 scores on 110 additional examined deals, 9 of which were public terminal target10.

In the pre-registered **1,200 original FOUR complete-game pairs**, there were **150** eligible rank10 terminal prefixes, **58** weighted interaction edges, but only **one** prefix on which the global mincut made a strict original-posterior expected improvement. Even that produced **zero observed changed actual-game action traces** and no extra actual victory; the gain on sampled conditional prefixes was only **0.06153846153846154 expected wins across 1,200 deals**. Full results [H291_COMPLETED_RESULTS.md](H291_COMPLETED_RESULTS.md). A globally optimal local optimizer need not deliver a noticeable whole-game improvement if useful decision latitude is extremely rare.

**Next scientific direction:** To overcome this late-stage scarcity, allocate priority to public successive-round information and timing protocols for FIVE/SIX, whose own original-deal posterior must be reconstructed when an opening changes. Keep untouched holdouts protected.
