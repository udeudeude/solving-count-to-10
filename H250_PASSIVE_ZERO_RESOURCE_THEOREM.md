# H250 passive authenticated pulse: a conditionally resource-neutral information channel

## Exact local theorem, not a victory-rate result

At a simultaneously chosen one-card round with public target t>=3, suppose every named player follows this agreed rule: if its incumbent choice is not 1, keep that choice. If the incumbent choice is 1 **and** its own private hand contains t, keep 1 and thereby emit a truthful public certificate. If it would play 1 but lacks t, replace the 1 with another obsolete rank 2,...,t-1 when any exists, otherwise replace it with a non-1 useful card. This is H250's *passive multicast*.

**Zero false positives:** Public 1 from any seat unambiguously proves that seat possessed target t at the decision. A residual STANDARD hand at round 1 has >=4 cards and at most two rank-1 copies, so an ineligible actor can always suppress 1 without inventing a card. This statement is pointwise for any original FOUR/FIVE/SIX residual deal with target >=3, not conditional on which other actors broadcast.

**Conditional physical nonregression theorem:** If **every** seat with incumbent choice 1 but lacking target t also holds an alternate obsolete rank in 2,...,t-1, the entire passive round can be modified to authenticate all rank-1 plays while (a) preserving the exact public counting target after the round, (b) spending no additional rank >=t, and (c) preserving whether any fixed preexisting complete physical card-play schedule is a win, using a deterministic retroactive swap of obsolete ranks. It does not guarantee identical subsequent **policies**, hence makes no actual end-to-end champion-win claim.

*Proof.* Every changed action replaces obsolete 1 with another obsolete q<t. All new and old actions below t are irrelevant to the count's unique contiguous sequence starting at t. Thus the count advance is identical, regardless of simultaneous other-player cards, duplicates, or the number of changed actors. The changed action spends q instead of rank1; all ranks >=t remain identical in the residual physical deal. For each changed seat, inspect any full continuation of the original physical schedule. If that continuation ever used one of the q cards which is now missing, substitute the retained rank1 at that first occurrence; otherwise retain the rank1 unused. All future counts are >=t and hence indifferent to the swapped obsolete identities. This is a legal one-card-per-active-player physical schedule and realizes the identical count trajectory. The reverse map is symmetric. QED.

The theorem fails without the alternate-obsolete condition: at t=3, hand (1,1,4,5) without 3 and incumbent choice 1 must spend 4 or 5 to suppress false 1. It also does not extend to the *full* broadcast mode: that mode can change a genuine current-target play to obsolete 1 and remove a needed unique t from the current round. H250 intentionally registers that competing risk.

## Independent exhaustive private-state check

An independent Python enumerator, not importing H249/H250 strategy code, exhausted bounded residual hands of sizes 4,5,6,7 with ranks 1...10, at most two 1s and 2s and at most three of any other rank. For every target 3...10 and each private hand containing 1 but **not** containing target t, it checked the required suppression of incumbent rank1. Results:

| Private suppression states | Alternative obsolete rank exists | No obsolete alternative, must spend useful card | False rank-1 certificates |
| ---: | ---: | ---: | ---: |
| 29,184 | 24,990 | 4,194 | **0** |

All 24,990 safe cases replace a rank below t with another rank below t. The 4,194 costly cases agree independently with the earlier H249 count of 4,194 forced-useful private cases (though this is an **unweighted synthetic private-hand space**, not original-deal frequency). The mathematical proof, not these finite checks, establishes conditional safety for any legal original-deal prefix.

**Substantive inference:** There is a narrow but exact opportunity to create authentic public information without modifying any immediately useful physical resource, **if** would-be false-signal senders have spare obsolete ranks. Whether subsequent privately executable posterior-aware response can exploit that information for more victories is unresolved. The frozen 2,000-game original FOUR/FIVE/SIX H250 experiment measures how frequently these circumstances arise and whether full/passed signaling changes immediate count; no champion promotion is implied.