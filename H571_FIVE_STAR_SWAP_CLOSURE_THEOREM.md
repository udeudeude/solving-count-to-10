# H571: star-exchange closure enlarges the provably winnable FIVE class

**December 12, 2026. Rigorous, constructive, full-information theorem for FIVE STANDARD.** This report extends [H569](H569_FIVE_PURE_MONOPOLY_INTERVAL_TRANSVERSAL_THEOREM.md) and [H570](H570_FIVE_ONE_ROW_PERMUTATION_CLOSURE_THEOREM.md). It does **not** prove universal FIVE solvability and does **not** describe a legal hidden-hand strategy. FOUR and general FIVE remain open; SIX is universally open-hands winnable by H560. No championship holdout deals were touched.

## New theorem: simultaneously rearrange up to four DIFFERENT rounds

Start with any five-player pure numerical-monopoly deal: each of the five seats has precisely three copies of two distinct ranks, and different seats' numerical ranks do not overlap. Fix any seat C as a **center**. Choose k distinct other seats L1,...,Lk, where 2 <= k <= 4. Choose a physical rank x_j held by center C for each leaf, subject to **at most two selected copies of either original center rank**. Each leaf L_j independently chooses any one of its two original ranks y_j. Exchange the chosen card x_j at C with the chosen card y_j at L_j. The exchanges are of distinct physical cards and every leaf exchanges only once.

**Theorem:** For every choice of the original pairing of numbers, center, distinct leaves, chosen card values and physical copies satisfying these conditions, the resulting five-player initial deal has a legal, collision-free, six-round winning schedule. There is no exception for the worst-case chronological pure-monopoly pairing (1,2),(3,4),(5,6),(7,8),(9,10).

Unlike H570, which permutes up to five cards in **one common row**, these k swaps can occur in **k different rows**. The final center may hold six entirely different numbers; this was impossible in the H570 family.

### Proof using Hall's marriage theorem

By H569, choose five distinct rank boundaries that separate the two ranks held by each original seat. This assigns to every rank r a counting round t(r) in {1,...,6}, in nondecreasing numerical rank order; the two ranks a,b originally assigned to a seat have different counting rounds. Reserve that seat's rank a in t(a) and rank b in t(b). Because all ranks in the pure-monopoly parent are owned by different seats, every row will have pairwise distinct ranks after filling the unreserved slots.

For each proposed center/leaf exchange j, we want a row z_j in which the original center plays x_j and the original leaf plays y_j. Let x'_j be the center's **other rank**, and y'_j the leaf's **other rank**. The only forbidden rows are t(x'_j) and t(y'_j): at either of those times, that participant must supply the other rank for the guaranteed count. In any other row both selected cards can coexist, either alongside or coinciding with their own counting reservations. Consequently each exchange has **at least four allowable rows out of six**.

There are at most four exchanges, and each exchange's allowed-row set has size at least four. Any subfamily of q <= 4 such sets has a union of size >= 4 >= q, so Hall's marriage theorem gives **distinct allowable rows** z_1,...,z_k for all exchanges.

Reserve x_j at the center and y_j at leaf L_j in row z_j, on top of the original rank-counting reservations. These cannot conflict because we excluded the respective other-rank times, and distinct exchanges use distinct rows. The center requests at most two exchange copies of either original rank plus its one designated counting copy, so no rank is requested more than its three physical copies. Each leaf has just one exchange reservation of a selected rank plus its designated counting copy; again at most two out of three copies. Thus the other cells can be filled using exactly the remaining stock of original cards, without changing any designated counting singleton.

Now exchange the original row-z_j actions of C and L_j for each j. This produces exactly the post-exchange hands, one card from every player in every row. The **multiset of played ranks in each of the six rounds is IDENTICAL** before and after each swap. Each row is still collision-free; the chronological count therefore proceeds exactly as in the original H569 win and reaches 10. QED.

The conclusion is purely existential. Constructing these rows after seeing all hands is forbidden during ordinary hidden-hand play.

## An exact, independently reversible enumeration

There are **945** unlabeled pairings of the ten ranks, **5!** allocations of the pairs to labeled seats and therefore **113,400** original pure-monopoly parent rank-hand matrices.

In all four newly covered subfamilies, the center's final hand multiplicity pattern is distinctive and cannot equal an untouched (3,3) hand or a once-exchanged (3,2,1) hand from H570. The center and its exchange count are therefore identifiable from the finished deal.

The original center's ranks are also identifiable: they are its two ranks with residual multiplicity at least 2, when applicable; otherwise they include the unique rank(s) split **1+1+1 across three seats**. Foreign ranks received from leaves are instead split **2+1 across two seats**. Every leaf's own original rank pair is recovered from its multiplicities 3 and 2, while its received singleton identifies which center rank it got. This reverses the entire parent and exchange construction uniquely, so the classes below have no duplicate rank-hand matrices across parents or descriptions.

| Distinct star exchanges | Final center hand profile | Distinct rank-hand matrices | Physical deals |
|---|---|---:|---:|
| 2, both center cards same rank | (3,1,1,1) | 27,216,000 | 1,469,664,000 |
| 2, center cards different ranks | (2,2,1,1) | 27,216,000 | 2,204,496,000 |
| 3, center choices (2,1) | (2,1,1,1,1) | 108,864,000 | 52,907,904,000 |
| 4, center choices (2,2) | (1,1,1,1,1,1) | 54,432,000 | 158,723,712,000 |
| **NEW H571 subfamilies** | | **217,728,000** | **215,305,776,000** |

Here the physical-deal multiplicity of an original rank split **2+1** is 3, while splitting all three physical copies **1+1+1** across three seats contributes 3! = 6. The respective per-matrix multipliers are 54, 81, 486 and 2,916. No invalid factor of (3!)^10 is introduced.

The previously proved H570 family has **45,943,443,000** physical deals, all with final hand profiles (3,3) or (3,2,1). Since the new center profiles above are different, the two families are disjoint.

**Exact new cumulative lower bound for provably winnable FIVE initial deals:**

    Newly certified via H571: 215,305,776,000
    Previously certified H570: 45,943,443,000
    Total disjoint certified:   261,249,219,000

With the original physically distinguishable deck, the sample space has

    30! / (6!)^5 = 1,370,874,167,589,326,400

equally likely five-seat deals. The cumulative class therefore has the **exact** probability

    261249219000 / [30!/(6!)^5]
      = 209435 / 1098985223336
      = 0.00000019057126115331586...

This is **about one randomly shuffled deal in 5,247,381**. The class is **5.686 times** as probable as the previously proved H570 class. Crucially, this is a **lower bound on how many physical deals we have proved winnable**, not an upper bound on the actual maximum win rate and not the win rate of any playable private-hand policy. It remains a very small fraction of all deals.

## Local and independent verification

* [Constructive standard-library source](h571_five_star_swap_closure.py): builds the six chronological rank counting times, finds distinct star rows by independent finite matching, reserves all physical cards, verifies the exact untouched per-round multisets, and independently replays public singleton counting. **18,900 distinct constructed physical winning certificates** passed local source checks: all 945 pure rank pairings x five centers x four center-swap patterns.
* [Skeptical physical-engine tests](test_h571_five_star_swap_closure.py): replay the original unmodified `game.play` engine with a row-fixed offline oracle. Exhaustively enumerate all **1,920 different rank-hand ownership matrices generated from the single extreme consecutive-pair parent** and assert no duplicates; test 80 additional adversarial crossed-rank swap schedules; verify hand totals and exact physical probability. The four test cases passed locally against an equivalent copy of the public game-playing loop. GitHub independently runs them against the canonical `game.py`.
* [Independent GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h571-five-star-swap.yml) runs the source and original-engine skeptic separately. Workflow results must be checked before claiming remote PASS.

### Scope and next direction

**PROVED:** All original FIVE initial deals in this explicit H571+H570 class are winnable with cheating/full information. **NOT PROVED:** Every FIVE or FOUR initial deal is winnable, or that this can be achieved under private information. The SIX theorem is still stronger: all SIX deals are omnisciently winnable.

A possible new path to a general theorem is the **exchange graph** on complete original rank-ownership matrices: nodes are five-player initial deals, edges swap cards between seats in separate rounds. H570 moves one entire simultaneous row and H571 gives a larger guaranteed multirow star neighborhood. Rather than guessing greedy chronological plans, seek a theorem that an arbitrary deal can be connected through such independently certified ownership exchanges to a pure-monopoly seed. The present proof gives only a restricted neighborhood and does not establish graph connectivity.

The playable FOUR H384, FIVE H398 and SIX H196 champions are unchanged; no private policy was tested or promoted, and no untouched championship holdouts were used.
