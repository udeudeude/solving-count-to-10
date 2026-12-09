# H313 COMPLETED: exact random-resource baseline and 30,000 original STANDARD opening trials (2026-12-09)

[Prospective freeze](H313_FROZEN_OPENING_EXTINCTION_NULL.md) | [all FOUR original-source jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48235797002) | [literal raw cohorts](H313_RAW_COHORTS.json) | [original-game implementation](h313_opening_extinction_null.py) | [independent generating-function skeptical suite](test_h313_opening_extinction_null.py).

## Exact mathematical result (theorem, independent of any champion)

When each active player uniformly discards one private physical card in the original 30-card uniformly shuffled deck, the selected **labeled physical cards** form a uniformly random `n`-subset of the 30 original card identities, even with FOUR's unequal 8/8/7/7 hands. Importantly, the *position indices* selected are NOT a uniform subset of positions: exactly one index belongs to each seat. Conditional on any such permitted position selection, the shuffled card identities are exchangeable and uniform, which proves the stated card-rank law. Inclusion-exclusion on complete rank triples gives exact future-rank destruction probability:

```
P(any rank 2..10 wholly exhausted in opening)
  = sum(j=1..floor(n/3)) (-1)^(j+1) C(9,j) C(30-3j,n-3j) / C(30,n)
```

| Players | Exact random probability of any future rank triple | Probability rank1 appears exactly once | Rank1 once AND no future rank triple |
|---|---:|---:|---:|
| FOUR | 9/1015 = **0.88670%** | 65/203 = **32.01970%** | 324/1015 = **31.92118%** |
| FIVE | 9/406 = **2.21675%** | 75/203 = **36.94581%** | 963/2639 = **36.49110%** |
| SIX | 2921/65975 = **4.42743%** | 414/1015 = **40.78818%** | 3726/9425 = **39.53316%** |

Important subtlety: the sum of the nine individual future-rank triple probabilities is NOT the probability of at least one triple in SIX because TWO different ranks can be exhausted simultaneously. Correct the naive union by subtracting exactly 36/C(30,6). An independent *polynomial coefficient* enumeration, not the same inclusion-exclusion implementation, agreed for all FOUR/FIVE/SIX and original-engine skeptics passed.

## Actual champion first-round results, 10,000 NEW original deals each

Each champion is the already frozen variant-specific original whole-game policy. Comparison to uniformly random private discards shares the original deck seed; original game replay verified twelve complete original traces/count, and all 30,000 one-card choices were independently verified physical and private.

| Players | Champion uniquely plays rank1 | Random uniquely plays rank1 | Champion exhausts a rank2..10 | Random exhausts rank2..10 | Champion exhausts ALL rank1 | Random exhausts ALL rank1 |
|---|---:|---:|---:|---:|---:|---:|
| FOUR H262 | **7,627** | 3,250 | **3** | 92 | **0** | 8 |
| FIVE H216 | **6,999** | 3,689 | **76** | 232 | **0** | 28 |
| SIX H196 | **4,402** | 4,063 | **319** | 458 | **734** | 56 |

**New SIX warning:** the proven successful H196 policy chose all three rank-one copies in **734 / 10,000 = 7.34%** of opening deals! This forces a nonunique rank-one count and permanently spends rank one's entire stock, mathematically making victory impossible *immediately*. SIX H196 also exhausted some future rank in 319 deals. Because three observed outcomes had both destructive events, its net **any wholly exhausted rank** count was **1,050 / 10,000 = 10.5%**, compared with **514 / 10,000 = 5.14%** for uniform random. In contrast, FOUR's H262 had only 3 such opening disasters in 10,000 and FIVE's H216 had 76. Strong evidence of a player-count-specific strategic vulnerability.

SIX H196's uniquely counting rank1 improved on random by only **339/10,000 = 3.39 percentage points** in these seeds, while its *rank-one triple-loss* rate increased by **678/10,000 = 6.78 points**. Neither observation says random has better complete-game performance: random strategy is overwhelmingly inferior later, and H196's overall champion status is based on untouched whole-game holdouts. The opening effects and their multiple tradeoffs merit a coherent modified-opening trial.

## Mechanistic witnesses, chronological attribution

- FOUR H262 future-triple seed **2613131308**, and uniform-only future-triple **2613130625**.
- FIVE H216 future-triple seed **2613131074**, uniform-only **2613130581**.
- SIX H196 future-triple seed **2613130610**, uniform-only **2613130607**; SIX's rank1 triple event is categorically irreversible independent of any later policy.

These seeds are **research consumed**, never virgin championship holdouts. No actual complete-game victory rate was measured in H313, and no new champion claim follows.

## H314 targeted next step

Prospectively frozen [H314 SIX collision firewall](H314_FROZEN_SIX_COLLISION_FIREWALL.md) converts this observation into an actual coherent and legal strategy: TWO publicly appointed rank-one singleton claimants, private 2/3-copy certificates, nonclaimant low/high alternative discards, otherwise the same H196 early charter, with **all changed first three rounds replayed** in the exact original-physical Bayesian terminal posterior. Separate full-game paired blocks will determine whether removing the certain 7.34% opening loss translates into more wins or merely shifts destruction to another rank. H314's exact pointwise rank1 triple protection is proved **in advance of actual outcomes**; not a guarantee of whole-game improvement.

Champions still FOUR H262, FIVE H216, SIX H196. Original one-card active-player rules intact, no three-player research, no virgin holdouts. The seven-day pilot is judged by independently verified whole-game improvements and mathematical discovery; the H313 empirical observation is a research lead, not itself a champion improvement.
