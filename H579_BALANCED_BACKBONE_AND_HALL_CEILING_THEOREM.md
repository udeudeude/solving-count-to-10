# H579: Balanced rank representatives make the chronological Hall oracle universally non-obstructing

**December 12, 2026.** Exact new theorem for FOUR, FIVE, SIX STANDARD (one simultaneous card per active player), plus constructive *sufficient* full-winning schedules verified on 220,000 original deals. Full private hands are available to the offline prover ONLY. These are not playable hidden-hand strategies and do not change any legal-policy champion.

## Main mathematical theorem: Hall's chronological lower bound can NEVER exceed the legal round limit

Let there be n players, n in {4,5,6}, each rank 1,...,10 represented by exactly three physical cards. The original hand lengths are:

| n | Hand lengths | Full legal rounds R |
|---|---|---|
| 4 | 8,8,7,7 | 7 |
| 5 | 6,6,6,6,6 | 6 |
| 6 | 5,5,5,5,5,5 | 5 |

**Theorem A. For EVERY physical original deal**, there is an assignment of one representative physical card of each of the ten ranks to a holding player, and a partition of the ordered ranks 1,...,10 into at most R contiguous blocks, such that the representatives within EACH block belong to pairwise distinct players. Moreover each player is assigned either the floor or ceiling of one third of their original hand size: FOUR assigns 2 or 3 target ranks per seat, FIVE exactly 2 per seat, SIX 1 or 2 per seat.

**Proof.** Let h(s,r) be the number (0,1,2,3) of rank-r cards held by player s. Construct a rank-to-player flow network: rank nodes each supply one unit, an edge rank r to seat s exists iff h(s,r)>0 and has integer capacity one, and each seat's total inflow is bounded between floor(H_s/3) and ceil(H_s/3), where H_s is their original hand size. A feasible **fractional** flow sends h(s,r)/3 across rank-to-seat edges: every rank sends exactly 1, every seat receives H_s/3, and capacities are satisfied. Standard integral network-flow theory with integral lower and upper bounds yields an integral feasible assignment; hence each of the ten ranks has a genuine representative in a seat holding that rank, and each seat receives its prescribed floor-or-ceiling quota. Every seat receives at least one rank.

Read ranks in increasing order, writing down the assigned representative's seat label. Start a new contiguous block exactly when the next label has already appeared **within the current block**. Each block then contains distinct labels. Every new block can be charged to an occurrence **after that seat's first global occurrence**. With ten rank occurrences and n distinct seats, there are only 10-n such nonfirst occurrences. Thus there are at most 1+10-n = 11-n = R blocks. If fewer than R, split blocks arbitrarily until R nonempty contiguous blocks remain: splitting preserves within-block distinct seats. QED.

**Critical consequence:** The earlier [H565 chronological Hall lower-bound oracle](H565_CHRONOLOGICAL_HALL_IMPOSSIBILITY_ORACLE.md) measures the minimum number L(H) of contiguous blocks separately matchable into distinct holding seats. Theorem A implies **L(H) <= R for EVERY POSSIBLE original 4-, 5-, and 6-player deal**. Therefore searching for a deal with L(H)>R, the proposed H565 impossibility certificate, can *never* succeed. This is a rigorous elimination of one research avenue, not a proof that every deal can be WON: the matching ignores the mandatory filler card played by every other seat each round.

The proof does not assume or infer which opponent holds a particular card while *playing*; this is an omniscient mathematical certificate about deals viewed retrospectively.

## Theorem B: An exact, easily checked sufficient condition for a complete WIN

Fix one balanced assignment from Theorem A and split 1,...,10 into **exactly R** ordered nonempty contiguous blocks, each with distinct assigned seats. Let t(r) be rank r's designated counting row. Reserve one physical r card at the assigned seat in row t(r). Each seat has a collection of remaining cards and *unreserved* rows. Every remaining card of rank r is forbidden from row t(r), but may be placed in every other unreserved row. FOUR's two 8-card seats must leave exactly one original card unused each; the short seats, and every FIVE/SIX seat, play all their cards.

**Theorem B.** All the remaining cards can be assigned to the unreserved player-row cells, leaving the prescribed FOUR surplus unused, **if and only if** there is NO player s whose entire unreserved stock of cards has the same forbidden counting row t which is still an unreserved row for s. If the condition holds, the resulting ordinary simultaneous game counts through 10 within R legal rounds.

**Proof.** Consider one player with m empty row slots. They have exactly m remaining physical cards, or m+1 in FOUR's long seats. Every remaining card has at most **one** forbidden slot, its rank's designated counting row. Apply Hall's marriage theorem with slots on one side and remaining physical cards on the other. For a set of at least two distinct slots, *every* remaining card is adjacent to at least one of those slots, so the neighborhood has m or m+1 elements, at least the number of slots. For a singleton slot, Hall fails exactly when **every** remaining card forbids that one slot. Therefore the stated condition is necessary and sufficient; choose one card for each slot and leave the one surplus FOUR card unused where applicable. The reserved card of every rank r is unique in its designated row, since no other copy of r may be placed there. Consecutive nondecreasing designated block times guarantee the singleton counting chain reaches rank 10. QED.

This proof does **NOT** establish that a qualifying assignment and block partition always exist. Failure to find one is only failure of this particular certificate, not a proof of an unwinnable deal.

## New reproducible algorithm

[H579 constructive source](h579_balanced_backbone.py) selects original-deal rank-to-player representatives satisfying integer quota bounds; enumerates all six/seven/five-round chronological rank cuts (84 FOUR, 126 FIVE, 126 SIX); checks Theorem B's exact local Hall obstruction; if necessary it tries another balanced representative assignment; and builds a complete physical winning timetable, verifying original card conservation and ordered target progress. It never draws on opponent hands in a legal live policy. It is an omniscient after-deal feasibility oracle.

For each successful deal, the output is a **full witness**, not a solver claim: an array of player-ordered simultaneous cards, verified against the untouched original deck. The [independently implemented skeptical tests](test_h579_balanced_backbone.py) replay through the canonical game engine, check the 8/8/7/7 seven-round FOUR limit, all 945 FIVE pure-monopoly rank pairings, 45 x 30 adversarial rank-monopoly completions, and original SIX rules.

## Completed original physical-deal evidence (local)

The first 100,000 independent original shuffled seeds for FOUR and FIVE were **each fully certified winning by this one certificate class**, and a separate 20,000-deal SIX cohort was certified. SIX has its independent *unconditional* universal proof [H560](H560_SIX_PLAYER_UNIVERSAL_THEOREM.md); these SIX samples are an additional technique crosscheck.

| Original game count | Fresh original deals | Actual complete full-information winning schedules produced | First balanced representative works | Rescued by changing representatives | No certificate found |
|---|---:|---:|---:|---:|---:|
| FOUR | 100,000 | **100,000** | 100,000 | 0 | 0 |
| FIVE | 100,000 | **100,000** | 99,999 | **1** | 0 |
| SIX | 20,000 | **20,000** | 19,962 | **38** | 0 |
| Total | 220,000 | **220,000** | 219,961 | 39 | 0 |

Seeds for each player count: 20579000000 through 20579099999 for FOUR and FIVE, and 20579000000 through 20579019999 for SIX; these are actual independently shuffled 30-card original decks under each count's original 8/8/7/7, 6x5, or 5x6 assignment. Unchanged legal engine reproduces the same standard dealing algorithm. The source local run is deterministic and locally completed. Independent GitHub checks are a separate gate; confirm their completed status before calling them passed.

**Concrete failure of a too-confident shortcut:** FIVE original seed **20579056682** defeats the *first* balanced representative assignment under all 126 six-block partitions, but the **second** balanced assignment produces a certified win. Hence it would have been mathematically unsound to promote a single greedy matching's success into a universal theorem.

**Separately tested adversarial structures:** All 945 different ways to partition ranks into five pure-monopoly rank pairs construct full wins. All 45 choices of a seat monopolizing two ranks, each completed with 30 independently shuffled legal remainder deals (1,350 constructed deals), also construct full wins. The sharply deadline-bound, rank-clustered originals from H564 for all three counts construct exact legal wins, respecting FOUR's two unplayed cards. FIVE's previously discovered pair-balanced staircase counterexamples belong to the larger problem: failing an earlier *restricted* design need not fail this more flexible rank-backbone design.

## Research consequences, unresolved work, and skeptical next steps

1. **PROVED:** H565's Hall-only lower-bound oracle cannot possibly produce an impossible-deal certificate in any 4-,5-,6-player original physical deal. Do not spend further hourly cycles attempting to make L(H)>R.
2. **PROVED:** For any deal with a balanced representative assignment and chronologically partitioned target groups meeting Theorem B's exact leftover condition, a complete unrestricted winning schedule physically exists, for all three original counts.
3. **OBSERVED, not proved universal:** The new certificate succeeds on all 100,000 sampled FOUR, all 100,000 FIVE, and all 20,000 SIX initial deals; on all 945 FIVE pure monopoly parents; and 1,350 additional concentrated completions. This is not an overall win-rate estimate for legal private-hand players and does not establish 100% universal winnability for FOUR or FIVE.
4. **NEW conjecture to attack:** Perhaps **every** original FOUR and FIVE physical deal admits *some* Theorem B representative assignment and set of chronological cuts. This would immediately prove universal perfect-information winnability for both. Seek exact adversarial counterexamples to the *certificate* and stronger extremal flow/matroid arguments, rather than merely random wins. A certificate counterexample would not necessarily be an unwinnable game.
5. **Separate legal strategy track:** Qualified original hidden-hand champions remain FOUR H384, FIVE H398 and SIX H196; nothing about this full-information theorem uses permitted live private-hand inputs alone. Holdouts remain untouched. Retain paired-seed qualified championship and policy-conditioned Bayesian standards for any future playable protocol.

**Research-method assessment:** This approach supersedes attempts to enlarge a tiny pure-monopoly exchange subclass as the primary *existence* direction, because it builds constructive actual winning schedules from essentially all sampled original hands rather than only those visibly close to an extreme family. That is qualitative progress, but an adversarial or mathematical universal proof is still required.


## Independent GitHub verification: COMPLETED, all four jobs succeeded

[Exact H579 independent GitHub run 48973872727](https://github.com/udeudeude/solving-count-to-10/actions/runs/48973872727) completed with **4/4 job success**, on December 12, 2026. Five skeptical canonical-engine tests passed, including ALL 945 numerical-monopoly five-player pairings, ALL 1,350 concentrated rank-pair 5-player completions, reproduction of original 4/5/6 deal/round rules, and full-original-game replays. Three separately seeded **new** entire physical original cohorts also succeeded, each with **zero** uncertified deals:

| Newly checked independent original cohort | Fully certified wins | First balanced rank assignment | Alternate assignment rescues |
|---|---:|---:|---:|
| FOUR, starting seed 20579100000 | **12,000/12,000** | 12,000 | 0 |
| FIVE, starting seed 20579200000 | **12,000/12,000** | 12,000 | 0 |
| SIX, starting seed 20579300000 | **6,000/6,000** | 5,986 | 14 |

Combining the original 220,000 local **different seed/count deal** certificates and the 30,000 new independent remote certificates gives **250,000 physically legal open-hand winners found and verified**, including **112,000 FOUR, 112,000 FIVE and 26,000 SIX**. This is a finite sample of complete ORIGINAL winning schedules plus an independently proven universal **Hall-only** upper bound. It is still NOT a proof of universal full-information winning for FOUR or FIVE, and no private-information strategy promotion is authorized.
