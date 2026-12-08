# H297: exact opening monopoly certificates shift the claimant-risk phase diagram

**2026-12-08; exact local theorem, not a complete-game victory claim.** Original STANDARD 30 cards, three copies of rank 1, one simultaneous card per active player. Original hand capacities FOUR (8,8,7,7), FIVE (6 each), SIX (5 each).

## Legal preagreed protocol
Nominate public set A of players before dealing. A rank-1 holder self-claims if (a) their seat is in A or (b) privately holding all three rank-1 cards. Everyone else plays a non-1 card, always possible because all opening hands contain at least five cards. There is **no postdeal speech, shared opponents' hands, or hidden oracle**. An all-three monopoly claimant is unique, even when not publicly appointed.

Let D=choose(30,3)=4060, s_i the seat capacities, K=sum(s_i for i in A), and Z=choose(30-K,3). Without the private exception the exact H290 unique and collision numerators are
U=sum_{i in A}[choose(30-K+s_i,3)-Z], C=D-Z-U.
The monopoly exception changes them to:
- U' = U + sum_{j outside A} choose(s_j,3).
- C' = C (collisions unchanged).
- Z' = Z - sum_{j outside A} choose(s_j,3).

**Proof:** an unappointed holder of *all three* rank-1 cards would otherwise be silent; appointing no other claimant cannot create a collision in that world. All other worlds have the same active claimants as H290. These cases partition all 4060 equally likely labeled three-slot configurations.

## Exact enumerated original-deck outcomes

| Players | One public claimant + private monopoly | Two public claimants + private monopoly | Winning penalty threshold |
|---|---:|---:|---:|
| FOUR | **2646/4060 = 65.17%**, collision 0 | 2422/4060 = 59.66%, collision 1344/4060 | Single LONG seat dominates for all penalties >= 0 |
| FIVE | 2116/4060 = 52.12%, collision 0 | **2476/4060 = 60.99%**, collision 828/4060 | two if lambda < **10/23**, single if > |
| SIX | 1810/4060 = 44.58%, collision 0 | **2360/4060 = 58.13%**, collision 600/4060 | two if lambda < **11/12**, single if > |

The phase diagram is **exact for every nonnegative collision penalty**, not merely a sampled grid. To prove no overlooked set briefly dominates between tested penalties, compare every appointment's affine score U'-lambda*C' at lambda=0 and at the switch. The two-owner score dominates at both endpoints of [0,switch]; beyond the switch, the single-owner winner's zero-collision slope cannot be overtaken by any set with nonnegative collision count. In FOUR, the one-long-seat strategy already maximizes U' at lambda=0 with zero collision. These endpoint checks are executable exact rational assertions in the proof script.

At equality, the respective single and double configurations tie. Objective is the **local** probability numerator U'-lambda*C', not whole-game victory. With no appointed players at all, monopoly alone counts rank 1 with exact probabilities FOUR 182/4060, FIVE 100/4060, SIX 60/4060.

The surprise: **private numerical monopoly certificates are free collision-wise, yet collision-free single nomination loses 8.87 percentage points of first-rank coverage in FIVE and 13.55 in SIX versus two nominees**. The certificate shifts the H290 penalty thresholds from FIVE 95/207 to **10/23** and SIX 14/15 to **11/12**. These are precise, count-specific tradeoffs, NOT evidence that risky two-owner openings produce more complete-game wins.

## Verification and boundaries
[h297_monopoly_opening_phase.py](h297_monopoly_opening_phase.py) independently enumerates every THREE-card position subset across all **112 public appointment sets including empty** and asserts **454,720 exact first-round identities**. [test_h297_monopoly_opening_phase.py](test_h297_monopoly_opening_phase.py) provides a second seat-slot enumerator, arithmetic checks, and original one-card engine physical replays. [GitHub proof and skeptic workflow](.github/workflows/h297-monopoly-opening-phase.yml).

This result applies only to the uniform unconditioned **first round** and to this restricted rank1-presence-only appointment/certificate protocol family. It neither asserts optimality over all private-hand strategies nor transfers these percentages unmodified into H295's **conditioned second-round** posterior. Specifically, optimizing rank1 coverage can waste future ranks, as H292 established empirically. FOUR/FIVE/SIX only; no three-player computations.
