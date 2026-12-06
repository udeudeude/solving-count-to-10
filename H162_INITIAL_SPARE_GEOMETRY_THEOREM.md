# H162 exact opening-hand collateral scarcity theorem (2026-12-06 UTC)

## Exact statement and proof

For an original uniformly shuffled 30-card physical STANDARD deck containing three copies of each rank 1 to 10, condition on a fixed seat's initial hand (size `h`) containing at least one copy of rank **1**, the first target. Define `E` as the event that the *same* hand has at least two copies of **some rank 2..10**. Such a hand has a privately certified duplicate-backed future-rank collateral card in the sense of H153, although the actual H153 policy has several MORE restrictive conditions.

The original physical hand is a uniform size-`h` subset of the 30 distinguishable cards. The number of hands containing rank 1 is `C(30,h)-C(27,h)`. The number containing rank 1 but NOT event E is `sum_{t=1..min(3,h)} C(3,t) C(9,h-t) 3^(h-t)`, over valid `0<=h-t<=9`: choose `t` target cards, choose `h-t` distinct higher ranks and one of their three physical copies each. Thus, **exactly**

`P(E | at least one rank-1 card) = 1 - [sum_t C(3,t) C(9,h-t) 3^(h-t)] / [C(30,h)-C(27,h)]`.

No replacement assumption, opponent hand access or independence of card ranks is used. This is a theorem about the **initial** rank-1 opportunity, not a guarantee of actual H153 intervention, and not a causal explanation of later victory outcomes.

| STANDARD variant/initial seat | Cards h | Exact probability | Percent |
| --- | ---: | ---: | ---: |
| SIX | 5 | 445/1144 | **38.89860%** |
| FIVE | 6 | 3845/6617 | **58.10790%** |
| FOUR, shorter seats 2/3 | 7 | 5321/7085 | **75.10233%** |
| FOUR, longer seats 0/1 | 8 | 6548/7475 | **87.59866%** |

**Independent skeptical verifications:** [source](h162_initial_spare_geometry.py) uses exact binomial coefficients and rational arithmetic; a separately implemented *rank-occupancy dynamic program* enumerates all 0/1/2/3 multiplicities with their physical copy weights and confirms the closed formula for every initial hand size 1..30. Additionally, the test independently exhausts **all C(30,5)=142,506 literal physical five-card selections**, verifies the conditional SIX result, and checks all 4/5/6 hand sizes. Local source tests passed. A GitHub source workflow separately verifies the committed version.

## Interpretive constraint and next idea

The approximately **39%** SIX rate compared with **58%** FIVE and **75-88%** FOUR reveals a combinatorial supply disadvantage for duplicate-backed future-rank sacrifice before any opponent information is considered. This may partly explain why H153 reserve ideas helped FOUR/FIVE but H155 SIX lost independent games, but is **NOT** evidence for that causal inference: eligibility also requires a non-sponsoring seat with a target card, other unplayed target owners, a suitable baseline action, and the full opening's downstream coordination. A useful next experiment should stratify actual H126/H155 opening play by the certified opportunity event *and* terminal matched feasibility using fresh development seeds, not infer cause from these unconditional initial-deal percentages.

Wild hypothesis: the failure to scale SIX is a **combinatorial birthday scarcity**, not merely a deficient public team planner. Rival hypothesis: publicly less discriminating information sets dominate even when duplicate collateral is present. H161's independently measured oracle-versus-conversion decomposition can begin separating physical from informational explanations but cannot prove entropy effects.
