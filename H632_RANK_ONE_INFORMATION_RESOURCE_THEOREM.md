# H632 exact information-versus-physical-card conservation paradox under SIX rank1 nominees

December 13, 2026. Original one-card SIX STANDARD, thirty physical cards, three copies of rank1; the previously known H345 one versus two public singleton nominee systems are compared. [Executable independent original-slot/weighted-occupancy calculations](h632_rank_one_information_resource.py), [skeptical tests](test_h632_rank_one_information_resource.py), [dedicated verification](.github/workflows/h632-rank-one-information.yml). **Not a new H345 first-rank optimum or a complete-game claim.**

**Question:** The H630 exact same-deal theorem found that changing one to two singleton rank1 nominees flips which opening uniquely counts rank1 on 1500/4060 original physical deals while leaving mean rank1 success identically 2560/4060. Does the additional nominee also change the information available to other players? Quantify the INFORMATION conveyed by the PUBLICLY ATTRIBUTED SET OF RANK1 CLAIMANTS, without assuming the unobserved other-rank filler carries no signal.

## Exact conditional information comparison

Under the original uniformly shuffled physical deck, treat X as opponents' rank1 ownership and Y as the complete public set of seats playing rank1 in opening row. Fix the full predeal claimant code and each player's private hand H_i. Since Y depends only on initial rank1 seat multiplicities, the ranks of other cards in one's private hand give NO further information about rank1 placement among other seat slots once the player's own count of rank1 is fixed (exchangeability of 30 physical labeled cards). Therefore the conditional mutual information I(X_opponents;Y | own private hand) is exactly H(Y | own rank1 count). This is specific to the **public rank1 claimant subset**, not the entire first-round cards or the full actual posterior of other ranks.

| Quantity across all 4060 equally likely physical rank1 placements | ONE nominee (seat0) | TWO nominees (seats0,3) |
|---|---:|---:|
| Rank1 uniquely counted in first row | 2560/4060 | 2560/4060 |
| No rank1 claimant | 1250/4060 | 500/4060 |
| Two rank1 claimants | 250/4060 | 1000/4060 |
| Expected physical rank1 cards spent in opening | 3060/4060 = **0.753695** | 4560/4060 = **1.123153** |
| Entropy of public rank1 claimant SEAT SET | **2.549662 bits** | **3.123966 bits** |
| Mean information about opponents' rank1 ownership given own rank1 count, averaged equally over six seats | **2.019891 bits** | **2.475807 bits** |

Thus two nominees reveal about **0.455916 additional bits per player**, on average, about opponents' rank1 occupancy via the identity of rank1 claimants, at an expected cost of **0.369458 additional rank1 cards spent per original deal**. Unconditional entropy of the claimant seat set increases by 0.574304 bits. These are information-theoretic **identities**, not measured total-game wins, and information advantage is not additive across players or independent of conservation damage.

Every number comes from separately enumerating ALL 4060 distinct original rank1 physical three-slot placements AND the physically weighted rank1 seat-count multinomial, with independent numerical skepticism. No opponent's unseen hand is an input to any playable charter: each seat reads only its rank1 multiplicity and predeal role. Three-player variant remains secondary.

**Strategic prediction and falsifier:** H629 is a genuine original-deck 600-game full-play ablation using the same H314 low filler and distinct, reconditioned late Bayesian planners under one/two nominees. It may reveal that preserving more rank1 cards at the cost of publicly communicable role information **fails to increase** whole-game victories, or that information is less valuable than preventing irreversible rank/resource loss. Interpret H629 full actual paired wins, future-rank triple extinction and posterior complexity before endorsing either. This exact isolated information comparison does NOT include additional information conveyed by the actual different nonrank1 filler cards, and cannot be used to predict full-game outcomes without measuring them.
