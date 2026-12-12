# H586: UNIVERSAL theorem: every original FOUR and FIVE deal is winnable with open hands

**December 12, 2026.** First mathematically complete proof of universal solvability for the remaining two original STANDARD variants. All 30 cards have exactly three copies of every rank 1,...,10. FOUR deals 8/8/7/7, plays exactly SEVEN simultaneous full one-card rounds, and permanently leaves one card unplayed in each long seat. FIVE deals six cards per seat, plays SIX full rounds. SIX already has the independent unconditional H560 theorem. **None of these open-hands constructions is a legal private-information strategy.**

## Main theorem

**Every legal original FOUR or FIVE deal, without exception, has a full-information coordinated schedule which reaches 10 within the original legal rounds.** Therefore, among original standard FOUR/FIVE/SIX deals, **there are zero deals that are impossible to win with open hands and perfect cooperation**.

The proof combines two previously proved finite results with a NEW general obstruction-repair theorem. It is a mathematical universal assertion, not extrapolation from sampled shuffled deals.

### Established ingredient 1: balanced physical ownership (H579, integral flow)

Choose one real physical copy of each of the ten ranks as its **designated counting card**, assigning it to an actual player who holds it. The H579 fractional rank-to-player flow `h(s,r)/3` and integral-flow theorem guarantee an assignment in which:

- FIVE has **exactly two designated ranks per player** (because each player holds six cards).
- FOUR has **two designated ranks at two seats and three at the remaining two seats**. All sizes 8/8/7/7 allow the integer rank-seat flow and the indicated floor/ceiling quotas.

The player retains at least **four non-designated physical cards** after this assignment. This is the critical numerical threshold: a FOUR short seat owning three designated ranks has 7-3=4; FIVE has 6-2=4; the other FOUR seats have at least as many.

### Established ingredient 2: chronological blocks of at most THREE ranks (H580 finite lemma)

Read the ten designated player names in increasing rank order. H580 exhaustively proves that EVERY such balanced FOUR/FIVE seat word can be divided into at most the legal number of chronological blocks, **each containing no more than THREE ranks and no repeated seat**. Split any longer partition into exactly SEVEN nonempty blocks for FOUR, or SIX for FIVE.

The finite certified cases are:

| Variant | Exhaustively verified rank-owner words | At most these counting blocks |
|---|---:|---:|
| FOUR, seat quotas (3,3,2,2) | 25,200 | 7 |
| FIVE, seat quotas (2,2,2,2,2) | 113,400 | 6 |

The complete 138,600-word finite lemma and an independent dynamic-program checker are preserved in [H580](H580_FOUR_FIVE_RANK_WINDOW_CERTIFICATE.md), [H580 source](h580_rank_window_certificate.py) and its [independent verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/48979962819). **Only the word lemma is used** here; H580's extra sliding-window restriction on physical hands is NOT assumed.

Assign every rank to count in its designated chronological block. Every designated rank has a different owner within that block.

### NEW Theorem C: universal repair of leftover-card Hall obstructions

**Hall-repair lemma.** Suppose every required rank has exactly **three** copies, one designated to count in a prescribed block. Each block contains at most **three** designated ranks and has distinct owner seats. Suppose initially every seat has at least **four** non-designated physical cards. Then we may change the designated **owner** of some ranks, *without changing a single block or its length*, until the remaining cards can all be played in the other available seat-round cells, leaving the permitted FOUR surplus cards unused.

**Proof.** As in H579, a remaining card of rank `r` cannot be played in the row designated for `r`, but is acceptable in every other unreserved row. The one-forbidden-row Hall theorem shows that a seat has a matching failure **if and only if** all of its remaining cards belong to the *same* numerical counting block `B`, and that row `B` is an unreserved row of that seat. Call such a seat **bad**.

Initially every seat has at least four remaining cards, so every bad seat initially has at least four. We show that each bad seat can be made permanently good with a single designated-card transfer, without making any other seat bad.

Let `s` be bad in block `B`. It holds `m_s >= 4` residual cards and all of them have their designated counting time equal to `B`. Since `s` is unreserved in `B`, none of the designated ranks of `B` is owned by `s`. Choose any rank `r` from these residual cards. Its designated owner is some other player `u`. **Transfer the designated ownership of rank `r` from `u` to `s`**, leaving its counting time `B` unchanged.

* The transfer is physically legal: `s` really holds a copy of `r` and previously had no designated rank in block `B`. No within-block seat duplication is introduced.
* Seat `s` loses one residual card (it becomes designated). Every remaining card still belongs to `B`, **but row `B` is now occupied by its designated card**. Every actually free row for `s` is different from `B`; all residual cards can play in each such row. Seat `s` is no longer bad.
* Each rank originally contributes exactly **two non-designated copies** globally. Thus block `B`, with `b<=3` distinct ranks, contains exactly `2b<=6` residual physical cards, regardless of ownership assignments. Because seat `s` held at least four, **all other seats combined held at most two residual `B`-cards** before the transfer. Former owner `u` gains its formerly designated `r` card as residual, and thus has **at most three residual cards from `B`** afterward.
* Seat `u` has at least four residual cards afterward: initially every seat had at least four; receiving a designated card can decrease a seat's residual count by one, but a recipient is immediately made good and cannot be selected again as a bad recipient. Therefore every seat always has at least three residual cards, and any donor gains one, so afterward it has at least four. Consequently `u` has at least one residual card **outside** `B`, so it can fill newly freed row `B`. For any other row `C != B`, its newly gained residual `r` card (forbidden only from `B`) can fill `C`. Hence `u` is not bad.
* Other seats and all counting times are unchanged. No other bad seat is created.

The number of bad seats therefore decreases strictly after every transfer. A recipient holding three residual cards afterward is good and stays good unless later donating a designated card; such a donation is proved to leave it good as above. Thus the residual count always remains at least three and no recipient with only three residual cards ever needs another incoming transfer. After at most the number of seats in successful repair operations, **no bad seats remain**.

H579's exact local Hall criterion then guarantees a matching of every residual physical card to all remaining legal simultaneous seat-round cells, with exactly one surplus left unplayed in each FOUR long seat. Every designated rank appears exactly once in its selected chronological row; their times are nondecreasing, so the public count passes all ten ranks. **QED.**

### Conclusion for the original games

Ingredients 1 and 2 provide the necessary initial counting blocks and at least four residual cards at every seat for **every original FOUR and FIVE deal**. The new transfer lemma proves that the filler assignment can **always** be repaired. Thus every original FOUR and FIVE deal is winnable with omniscient cooperation. SIX is independently universally winnable by H560.

**The critical inequality is `4+3>2*3`**: four residual cards concentrated at one seat force every other seat to have too few cards from that block to become the next obstruction. The obstruction moves into free space rather than propagating.

## Constructive implementation

[H586 independent constructive code](h586_universal_four_five.py):

1. Acquire one balanced actual-physical rank-owner assignment through H579's integral-flow-compatible generator.
2. Compute chronological `<=3`-rank blocks through H580's independently verified finite-word lemma.
3. While a residual Hall obstruction exists, transfer ownership of one counting representative to the obstructed seat. Assert **strictly fewer obstructions** on every operation and assert no seat's residual stock drops below the theorem's permitted minimum.
4. Place every remaining physical card via the independent H579 per-seat augmenting matching, respecting all original 7/6-round limits and FOUR's unused 8th cards.
5. Validate that every counted rank is singleton in its specified row, verify the original physical multiset, and independently replay actual simultaneous counting.

[Independent skeptical tests](test_h586_universal_four_five.py) check formerly problematic H579/H580 exclusions, the complete **945 pure-monopoly FIVE pairings**, new seed-isolated original FOUR and FIVE deals, the concentrated H583 Hall-relaxation counterexample, and actual canonical-game win replay. [H586 three-job independent workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h586-universal-four-five.yml) must be inspected for final job conclusions before claiming a remote pass.

**What the proof does *not* do:** supply a legal decentralized private-hand strategy, justify postdeal communication, increase established empirical FOUR H384 or FIVE H398 winning rates, or retroactively change the December 2–8 pilot. It removes mathematically impossible **initial deals** as an explanation for private-coordination losses.

## Relation to H584 and earlier negative results

* [H584](H584_COMPLETE_OPEN_HANDS_NORMAL_FORM.md) already proved a **complete necessary-and-sufficient per-deal criterion** allowing empty counting rounds and arbitrary designated-owner quotas. H586 goes further: it proves a solution exists for **every possible** original FOUR or FIVE deal.
* H580's restricted cap-three window reservation condition was previously disproved as universal (H581–H583). H586 does **not** rely on that false condition; it repairs reservations *after* the finite chronological block lemma, so all previously found H580 Hall obstructions are admissible.
* H583's four-seat colorful-Hall deficiency rejects a different, overly restrictive representative-selection condition; H586's targeted transfers avoid that restriction.
* The original SIX H560 construction remains independent.

**Open-hands existence problem is solved for every primary player count.** The substantially harder remaining problem is devising the best *legally decentralized* strategy without seeing teammate hands after dealing.
