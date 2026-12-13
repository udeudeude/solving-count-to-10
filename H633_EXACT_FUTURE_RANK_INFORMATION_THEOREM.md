# H633: the early rank-one information channel barely describes the next rank

**December 13, 2026. Exact original-physical-card mathematics for FOUR, FIVE and SIX STANDARD.** [Reproducible calculation](h633_rank_two_channel.py) · [independent skeptical tests](test_h633_rank_two_channel.py) · [dedicated source workflow](.github/workflows/h633-rank-two-channel.yml). This is **not** a new playable strategy or game-win estimate. H632 previously quantified the rank-one claimant-set information for SIX; H633 asks the new *decision-relevance* question about **rank TWO** and extends the information externality to FOUR/FIVE.

## Question and original-card model

Consider the preagreed private certificate charter: each player holding two or three copies of rank 1 publicly claims one rank 1; singleton holders claim rank 1 only if in the publicly nominated seat set. Compare one singleton nominee, seat 0, with two, seats 0 and j. All six/five/four seats still play one card; nonclaimants use unspecified alternative ranks. Observe **only** Y, the attributable set of seats claiming rank 1. Do NOT pretend to observe other filler ranks, or assume that a rank-one claim is a successful count.

Under the original 30-card triple-rank deck, simultaneously consider complete initial physical placements of both ranks 1 and 2. There are exactly **C(30,3) C(27,3) = 11,875,500** equiprobable rank1/rank2 placements. For seat sizes s, rank1 ownership a, and rank2 ownership b, the exact integer weight is the product over seats of **C(s_i,a_i) C(s_i-a_i,b_i)**. We condition the receiver on its privately known counts of BOTH ranks, and measure the conditional mutual information **I(Y; opponents' rank-two owner-count vector | own rank1, rank2 counts)** in bits. The other ranks in one's own complete hand do not affect this rank1/rank2 occupancy distribution once these two local counts are given, by physical exchangeability. For comparison, rank-one information is H(Y | own two counts), since Y is deterministic from all seats' rank-one counts.

The source builds this joint distribution **two independently different ways**: enumerate exact rank1/rank2 weighted occupancy profiles; and enumerate *every one of 4,060 physically labeled rank-one slot triples*, then independently enumerate rank-two slots conditionally. Both produce precisely the same complete profile histogram for all three standard counts. A second verification job validates literal results, exact mass, and invariants. The H345 rank-one marginal and H632 SIX rank-one conditional information are reproduced as independent known checks.

## Exact results (information bits per player averaged equally across seats)

| One → two singleton nominees | New rank-one information | Additional rank-one information | Additional **rank-two** ownership information | Additional rank-one cards played per deal |
|---|---:|---:|---:|---:|
| FOUR: seat 0 → seats 0,1 (both long) | 1.730350 | +0.169216 | **+0.000744** | +0.455172 |
| FOUR: seat 0 → seats 0,2 (short second seat) | 1.788175 | +0.227040 | **+0.001152** | +0.436207 |
| FIVE: seat 0 → seats 0,1 | 2.248250 | +0.339051 | **+0.001664** | +0.407882 |
| SIX: seat 0 → seats 0,3 (H314 versus H629 rank-one charter) | 2.475807 | +0.455916 | **+0.002588** | +0.369458 |

One-nominee reference mean rank-two information: FOUR **0.012806**, FIVE **0.017743**, SIX **0.021324** bits. After the new nominee: FOUR long **0.013550**, FOUR short **0.013958**, FIVE **0.019407**, SIX **0.023912** bits. The extra rank-one information is more than **100 times** the extra rank-two ownership information in all four comparisons; in SIX it is about **176 times** as much.

**Even stranger: condition on a first row in which rank 1 actually has exactly one claimant.** Rank-two owner information averaged over seats then changes FIVE **0.017803 → 0.017026** and SIX **0.024565 → 0.021810** bits. The two-nominee charter is *less informative about rank 2 on the successful-rank-one subset*. This is an exact conditional-population comparison, **not** a same-deal causal effect: the charters succeed on different sets of initial deals, as H630 proved.

## Permutation symmetry: this extends to every single future rank

Before any other cards are observed, the original shuffled triple-rank deck is invariant to permutations among labels **2 through 10**. The Y claimant set is a function of rank-one ownership alone. Therefore replacing rank 2 everywhere in the joint ownership calculation by **any fixed other rank 3, 4, ..., 10** produces exactly the same initial-owner mutual information, conditional on the receiving player's counts of rank1 and that future rank. The tiny extra information is **not peculiar to rank2**. This symmetry says nothing about information in the **joint nine-rank ownership vector**, because correlations among the remaining ranks need not be additive. Nor is information about rank1 worthless: even after the count passes 1, surviving ones can be useful obsolete filler cards in later simultaneous rounds. Both qualifications matter for actionable policy design.

## Two exact structural consequences

1. **Sender/receiver asymmetry.** The *newly nominated* seat gains exactly **zero** bits of information about opponents' rank-one or rank-two initial allocations from its new permission, conditional on its own private hand. The only changed claimant symbol is its *own* deterministic action, which it already knows. Any informational benefit goes to other players. All four independent numerical cases reproduce the equality seat by seat. This extends H632's prior SIX observation, not a novel claim that sending a bit always helps the sender.

2. **FOUR short-seat paradox.** With long seat 0 as the original nominee, adding a SHORT seven-card seat 2 rather than another LONG eight-card seat 1 produces **2,121 versus 2,044** original 4,060-placement unique-rank-one openings, uses fewer rank-one cards (**+0.436207 versus +0.455172** above the same reference), and provides more information about both rank1 and rank2. Thus choosing the short extra nominee locally dominates choosing the long one on all these listed **opening-only** criteria. BOTH two-nominee policies still count rank1 less often than the optimal one-nominee baseline **3,108/4,060**. The local comparison therefore does **not** justify adding a nominee or assert dominance in the complete seven-round game.

## Theorem versus strategy hypothesis

The stated values are **exact** finite-population Shannon quantities, not empirical success rates and not a universal bound on all possible public communication. H632's alluring 0.456 extra bits per SIX player concern primarily **rank one**, which successful play makes obsolete. Only 0.002588 additional bits on average describe the *initial location of the next rank*. Further uncertainty about rank-two *surviving copies*, actual nonrank1 first-row fillers, and later game dynamics is outside this simplified observation channel.

**New adversarial hypothesis H633-F:** An opening nomination justified by its rank-one claimant-set entropy alone will transfer poorly to complete-game coordination because it mostly reports a rank already passed. This is a *hypothesis*, not a proven causal explanation for H629's negative prospective game test. Potential falsifiers: a frozen, correctly reconditioned FIRST-ROW policy showing substantial rank-two posterior predictive improvement from the **entire attributable first row** (including fillers), followed by improved two-cohort complete-game wins in each relevant STANDARD variant. In particular, distinguish a signal about an obsolete rank from a signal about resources that still constrain winning.

**Integrity:** the mathematical prior art is H345 first-rank optimum and H632 original SIX rank-one information. No private opponents' cards are examined by a playable policy, no postdeal talk occurs, no championship holdouts consumed, no three-player two-card optimization, and the December 2–8 pilot is not retroactively rescored. Qualified champions remain FOUR H384, FIVE H398, SIX H196.
