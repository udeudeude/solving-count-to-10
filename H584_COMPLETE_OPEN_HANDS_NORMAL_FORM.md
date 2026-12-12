# H584: Exact winning-normal-form theorem and unconditional collision-free schedules for FOUR/FIVE

**December 12, 2026. Scope:** standard one-card simultaneous FOUR (8/8/7/7; seven rounds; two extras never played), FIVE (6 cards per seat; six rounds), and SIX (five per seat; five rounds). All theorems here concern OFFLINE open-hands existence only. This is not a legal private-information policy and does not alter any qualified full-game champion.

## New Theorem A: Exact necessary-and-sufficient win criterion for an INDIVIDUAL original deal

Fix an original deal, player count `n`, legal number of rounds `R = 11-n`, and ten ranks `1,...,10`. This deal is omnisciently winnable **if and only if** there are:

1. A **nondecreasing** assignment `t(r)` of each rank `r` to a row in `{0,...,R-1}`. Rows may have **zero** assigned counting ranks, because a real game can stall.
2. A designated owner `s(r)` who physically holds at least one copy of `r`; within a row, no two different designated ranks share an owner.
3. For each player `s`, after removing one designated physical card of each of their assigned ranks, the remaining unassigned cards can fill their unreserved row slots, leaving one surplus card unused if `s` is a FOUR long seat; **none** of these fillers may have rank `r` in its designated counting row `t(r)`.

**Stronger local equivalence:** Condition (3) can be checked WITHOUT a search over filler permutations. For each seat, it holds iff **every unreserved row has at least one residual physical card whose rank is designated to count in a different row**.

### Proof of necessity

Take ANY successful legal game, even one which stalls several times. For every rank `r`, choose the first round in which the public target passes `r`. The rank occurs exactly once in that round, with one identifiable owner. The ten times are nondecreasing because the public count increases only in rank order. A seat cannot be designated owner of two ranks in the same round because each seat plays only one card. Those selected cards give the designated counting representatives.

If the game wins before round `R`, arbitrarily extend its physical play to `R` rows; later plays cannot undo an already achieved target 11. All ordinary non-designated cards played in the counted rank's designated row have other ranks, since that rank was publicly singleton there. FOUR leaves exactly one physical original card unplayed in each of its two long seats. Thus all three conditions are necessary.

### Proof of sufficiency

Place representative card `r` at cell `(t(r),s(r))`. Match each remaining seat-row slot to a leftover physical card, avoiding the one forbidden row `t(r)` for each rank `r`; this is the finite bipartite matching in (3). These placements produce original legal full rows, and every `r` occurs **exactly once** in its designated row.

Because the times are nondecreasing, the singleton sequence for each chronological block contains every needed rank in order; by induction the public target passes all ten ranks by the final row. Thus the resulting schedule wins.

### Exact residual Hall lemma

For one player, suppose `m` unreserved slots remain. They have exactly `m` residual cards in FIVE/SIX or FOUR short seats, and `m+1` in FOUR's two long seats. An individual residual card of rank `r` is prohibited from exactly **one** row, `t(r)`.

Every subset of two or more distinct slots is adjacent to **every** residual card, hence satisfies Hall's inequality automatically. A singleton slot `j` has no adjacent card precisely if every remaining card's forbidden row equals `j`. Consequently the quoted per-seat condition is necessary and sufficient. No independence assumptions, approximations or probabilistic bounds enter this proof.

The three-part condition is therefore a COMPLETE mathematical characterization of initial-deal winnability, rather than H579/H580's sufficient certificates based on balanced target ownership or three-rank window restrictions. Neither balanced ownership nor nonempty counting rounds may be assumed when claiming an exact negative result.

### Finite complete decision procedure

[H584 self-contained exact oracle](h584_complete_open_hands.py) enumerates all monotone counting-time assignments, every actual holding seat for each rank, and checks the exact residual Hall lemma. It constructs the full winning rows if possible; **a genuinely exhaustive search returning None proves the examined original deal unwinnable**. It tries fast strict boundaries first, but then searches all weak boundaries, including empty counting rows.

There are only `C(15,5)=3,003` complete counting-time vectors for FIVE and `C(16,6)=8,008` for FOUR. Each rank has at most three distinct holding seats, hence at most `3^10=59,049` putative owner words per time vector (many rejected immediately). This is finite, exact and checkable. Complete enumeration of *all original deals* remains a much larger task, and **neither universal FOUR nor universal FIVE winnability follows from this theorem**.

## New Theorem B: Every original FOUR/FIVE/SIX deal has a full collision-free physical timetable

In a FIVE original deal, each seat contributes exactly six cards and each rank has three. Model the cards as a bipartite multigraph: one side has players, the other numerical ranks, with a separate edge for every physical card. Maximum degree is six. Bipartite line coloring (König's theorem) partitions these edges into six matchings; each player has degree exactly six and therefore contributes one card to each matching, while each numerical rank occurs at most once per matching. Those matchings are six legitimate collision-free rows.

For SIX the identical argument uses five edge colors. For FOUR first set aside exactly one card from **each** eight-card seat, preserving the original rule that these two are never played. The remaining player degrees are all seven and every rank has degree at most three; seven matchings give seven legal collision-free rows.

The [H584 code](h584_complete_open_hands.py) independently constructs these timetables with repeated integral balanced flow, using a fractional flow `h(s,r)/t` and integral lower-upper rank quotas at each stage. The maximum remaining rank degree stays at most the number of rows remaining. **Theorem B is universal but is NOT a win theorem**: chronology remains essential.

### Strong negative control: collision-free is not sufficient

Consider a legal FIVE original deal in which player 0 holds three 1s and three 2s, player 1 holds three 3s and three 4s, and so on through three 9s and three 10s for player 4. One collision-free original physical timetable has THREE identical odd-rank rows `(1,3,5,7,9)` and THREE identical even-rank rows `(2,4,6,8,10)`. Every seat contributes one physical card per row and no number ever collides.

But **none** of the `C(6,3)=20` distinct orders of those six rows can win: each row contains numbers of only one parity and therefore counts **at most one consecutive rank**. Six rows can count at most six of the ten ranks.

Yet the **same deal is demonstrably winnable** under another collision-free timetable:

| Row | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 4 | Public count after row |
|---|---|---|---|---|---|---|
| 1 | 1 | 3 | 5 | 7 | 9 | 1 |
| 2 | 2 | 3 | 5 | 7 | 10 | 3 |
| 3 | 1 | 4 | 5 | 8 | 9 | 5 |
| 4 | 2 | 3 | 6 | 7 | 10 | 7 |
| 5 | 1 | 4 | 6 | 8 | 9 | 9 |
| 6 | 2 | 4 | 6 | 8 | 10 | 10, WIN |

Thus even free and perfect collision avoidance, plus freedom to reorder a fixed set of rounds, are insufficient in general. The scheduler must change **which cards occur together** as well as the order.

## Skeptical verification and actual deal studies

* [H584 independent skepticism](test_h584_complete_open_hands.py) enumerates **all 55 distinct rank-occupancy deals** in a miniature three-player / three-rank / three-copy / three-round game, then compares the normal-form oracle's verdict against a **separately implemented exhaustive simultaneous game tree** for each. **55/55 agree**.
* Separately confirms a miniature physically impossible instance: two players, two rounds, four required ranks, with ranks 1–3 all held by one player.
* Checks actual FIVE concentrated H583 Hall-relaxation counterexample and the earlier exact-H579 first-assignment negative seed 20579056682: both produce actual winning physical schedules.
* Verifies each of **100 independent original FOUR and 100 FIVE deals** by replaying the returned omniscient sequence through the canonical original physical game engine. Original FOUR legal round limit and unused cards are checked.
* Constructs **50 distinct original FOUR, 50 FIVE and 50 SIX collision-free timetables** and checks all individual physical-card totals and original round limits.
* Separate CLI source trial independently reconstructed **1,000 new original FOUR wins and 1,000 new original FIVE wins** and gave each a completely collision-free timetable. These are examples, not a claim of universal original-deal winnability.
* The explicit odd/even original FIVE obstruction above is checked against all **20** distinct round permutations, and its different six-round winning timetable is reproduced.

**Independent GitHub verification:** [H584 two-job workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48995867056) **2/2 jobs successful** on the first six-test version; the later odd/even skeptical negative control has been committed and requires its own follow-up passing workflow before claiming its remote verification.

## Research significance and remaining challenge

This result removes two ambiguities from the original research question:

1. There are **never compulsory same-number collisions** in the original legal 4/5/6 card stock. A purely combinatorial, collision-free timetable is universally available.
2. An actual **impossible initial deal** can now be certified conclusively by the H584 exact oracle, with no assumption of balanced target owner quotas or absence of stalled rounds. A failed H579/H580 heuristic is emphatically not an impossible-deal proof.

**Still UNKNOWN:** Whether the exact H584 test returns a win for every FOUR and every FIVE original deal. Its correctness for any tested deal is proved; its outcome on *every possible deal* has NOT been exhaustively determined.

**Next attack:** Search adversarial original deals for exact H584 negatives, starting from the concentrated FIVE H583 Hall witness and failures of the H580 local-window certificate. If none can be found, seek a universal existence proof of the H584 representative-times-plus-local-Hall condition, using exchange/augmenting paths through the two nested matroid and matching systems. Preserve the distinction between source-tested original-deal existence and the unmodified legal private-hand champion rates. THREE remains a secondary reference and championship holdouts are not consumed.
