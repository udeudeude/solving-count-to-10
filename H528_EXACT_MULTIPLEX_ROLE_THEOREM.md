# H528: role multiplexing beats disjoint early-rank nomination, exact original-deck theorem

December 11, 2026. Mathematical first-round result for the standard **one-card** FOUR/FIVE/SIX variants. **Not** a full-game result, nor a claim of global optimality across all role assignments. The three-card deck of each rank is intact; FOUR hand lengths are 8/8/7/7 and the whole game ends after seven complete rows.

## New counterintuitive hypothesis

The earlier H525/H527 atlas required **disjoint** claimant groups. Why prevent a player from having *two* possible responsibilities if they can choose just one? Assign to every seat a public three-bit eligibility mask for ranks 1–3, possibly overlapping between seats. If privately holding several eligible ranks, choose the *lowest*. Otherwise choose a privately held rank 4–10; if none exists, choose the lowest held rank. This is entirely legal, with no other hand knowledge or postdeal speech. It allows a player assigned 2 and 3 to cover 3 when absent 2, while still playing only one card.

For the complete uniformly shuffled physical original deck, compute the exact probability that simultaneous first-row cards contain exactly one each of ranks 1, 2 and 3, *including* legally forced low-rank filler exceptions. Separately compute the exact probability of triple expenditure of any of these ranks. No sampling error.

| Standard variant | Earlier exact best disjoint chart | New safe multiplex chart | Disjoint through 3 | Multiplex through 3 | Improvement |
|---|---|---|---:|---:|---:|
| FOUR | (1,4,2,2) | (6,1,6,0) | 1918342/8254125 = 23.241010% | 67789/286143 = 23.690602% | +0.449592 percentage points |
| FIVE | (1,2,2,4,4) | (4,1,1,6,2) | 26882957/150225075 = 17.895120% | 21536/110055 = 19.568398% | +1.673278 percentage points |
| SIX | (1,1,2,2,4,4) | (4,4,1,1,2,2) | 4539013/24036012 = 18.884218% | same | 0 |

All the listed disjoint/safe-multiplex charts have exact **zero** probability of triple expenditure of ranks 1, 2 or 3 during the first row. This is not a promise against triple expenditure of high-rank filler cards, nor future-rank depletion.

A more permissive exploratory chart FIVE (4,3,3,4,2) raises through-3 to exactly **31910323/150225075 = 21.241676%** but introduces **816/65975 = 1.236832%** probability of triple low-rank expenditure. For SIX, the exploratory (4,6,7,7,0,0) raises through-3 to **1043815/5341336 = 19.542208%**, while its low-rank triple risk is **622267/24036012 = 2.588895%**. These are exact competing objectives, not automatically favorable tradeoffs.

The safe multiplex FIVE chart alone illustrates the main mathematical discovery: preserving flexible, overlapping rank obligations creates a real gain even though no one sees other hands. Critically, unlike previous restricted ownership event E3, the calculations here evaluate the **actual legal fallback** for seats with no rank 4–10, so the percentages are genuine first-row counts for this defined policy class.

## Two separately programmed exact calculations

1. [Physical-slot enumerator](h528_role_multiplex_exact.py) enumerates three-copy allocations of ranks 1, 2 and 3 into the actual hand lengths with sequential weights `product(comb(remaining_slots, assigned_copies))`. Its denominator is `C(30,3) C(27,3) C(24,3)`.
2. [Seat-wise multivariate generating-function enumerator](h528_role_multiplex_exact.py) independently counts assignments per seat using `C(hand,a) C(hand-a,b) C(hand-a-b,c)`, tracking both global used copies and chosen-rank occurrence counts. It has the same combinatorial denominator by construction, but uses different iteration and accumulation logic.

Both methods agree exactly on every reported probability for every chart. [Skeptical tests](test_h528_role_multiplex_exact.py) independently verify all exact fractions, 180 original physical deals, own-hand legality, priority/fallback edge cases, and no fabricated fourth/EIGHTH round. A dedicated GitHub Actions workflow runs both methods.

## How it was found and what remains unresolved

An exploratory coordinate search on independent original physical deals suggested overlapping masks. Those exploratory candidate-selection samples were NOT championship holdouts; exact fractions above are from fresh full-population combinatorial enumeration. No optimality claim is made over all 8^n possible role charts. The underlying observation resembles packet-routing fault tolerance: a seat that can carry two addresses provides a backup only when its more urgent address is absent.

This is another **opening-only** gain. H521 showed that improving SIX through-rank-3 and dramatically preventing early fatal rank expenditure can still *lower complete-game wins*. The safe multiplex claim must therefore be tested on fresh matched original plays and then with an honestly policy-conditioned second/third-round continuation. The main research target remains complete-game strategies and second/third-round coordination for FOUR/FIVE/SIX; THREE is a secondary rules reference. No holdouts consumed, no champion promotion.

## Verification

[Dedicated workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h528-role-multiplex-exact.yml). Record verified completion separately; a queued or failed job does not qualify a theorem as independently CI-verified.
