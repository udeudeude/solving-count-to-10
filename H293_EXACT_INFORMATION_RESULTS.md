# H293: MORE immediate progress can mean LESS public information

**2026-12-08, verified.** [Original-deck integer-mass script](h293_information_projection.py) · [two independently passing skeptical tests](https://github.com/udeudeude/solving-count-to-10/actions/runs/48155151240) · [H292 frozen own-hand count codebooks](H292_FROZEN_DUAL_RANK_OPENING.md).

## The exact channel

A seat's private type is the ordered pair (#rank1, #rank2). Its public first-turn rank is projected to a symbol in {1,2,0}, where 0 means a non-1/2 card. Thus the whole vector of projected public actions is a **deterministic function of the private two-rank count profile**. Under the original uniform thirty-card shuffle the joint count profiles have exact integer mass w(a,b)=PRODUCT_i C(s_i,a_i)*C(s_i-a_i,b_i) among D=11,875,500 physical placements. Therefore the mutual information between the private count vector and this projected public action vector equals the Shannon entropy of the projected public actions. This is **not** the mutual information contained in all actual public card values, and it is NOT the value of information to the subsequent game.

The script groups every exact physical occupancy profile by its public action vector, retaining exact integer probabilities; logarithms are then evaluated numerically to high precision.

| Players | Baseline opening public entropy | H292 locally improved opening public entropy | Difference | Difference in probability of immediately counting both 1 and 2 |
|---|---:|---:|---:|---:|
| FOUR | 4.317737 bits | 4.212089 bits | **-0.105648 bits** | **+1.4590 percentage points** |
| FIVE | 4.844629 bits | 5.211552 bits | +0.366923 bits | +0.3653 percentage points |
| SIX | 4.897442 bits | 5.472398 bits | +0.574956 bits | +4.3038 percentage points |

The FOUR case is an explicit counterexample to the unqualified claim that opening policies delivering more immediate counted ranks automatically transmit more low-rank private information. In SIX, the two desiderata align on this comparison. These are *properties of two specific preagreed policy tables*, not claims of universal entropy-performance monotonicity. The actual H292 first-round objective remains distinct from an overall game-winning objective.

## Next falsifier

Use ORIGINAL privately executable whole-game rules and independent matched decks to determine whether any of the extra public low-rank information in FIVE/SIX improves subsequent team decisions **without spending strategically indispensable cards**. Compare information, physical resource conservation, full-game victories, and posterior-conditioned follow-up value as separate measures. Do not improve a likelihood by conditioning on actual opponents' hidden cards. Keep 4/5/6 dominant; no THREE computations in H293.
