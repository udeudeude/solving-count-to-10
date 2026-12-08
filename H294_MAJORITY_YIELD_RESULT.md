# H294 exact private-majority yield paradox for original 4/5/6 STANDARD

**Scope:** first-turn local ORIGINAL-deck joint count objective under frozen H292 codebooks only. This is not a complete-game champion strategy, an exact global codebook optimum, or a recommendation to always yield. [Reproducible code](h294_majority_yield.py) · [independent exact skeptical checks](test_h294_majority_yield.py) · [verified 2 Python tests plus independent JavaScript exact slot enumeration, all PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48156580838) · [13 complete exact witnesses](H294_EXACT_WITNESSES.json).

## Surprising constructive counterexample

In the H292 FOUR preagreed original-deal codebook, player 1 (zero-index seat 1) who holds two copies of rank 1 and one copy of rank 2 **plays the 2** in round one even though rank 1 is the immediate target and that player privately knows it holds a majority of rank 1.

Why could this be sensible? The actual team objective is to have exactly one player play rank1 AND exactly one player play rank2 simultaneously. A private majority is a certificate about where copies reside, **not** a certificate that other players' preagreed private responses will be suitably coordinated to allow both unique outputs. Other seats may be covering rank1 sufficiently, while rank2 would be silently missed without this player.

The fixed surrounding codebooks are those deterministically selected by H292. Change the action of only this one private count type, from rank2 to rank1, preserving all other types and all other players' decisions. The exact original physical 30-card posterior gain in *joint unique 1/2 event* from **yielding to rank2** is:

| Player count | Seat | Its private (rank1 copies, rank2 copies) | Original joint-event probability lost when instead claiming rank1 |
|---|---:|---|---:|
| FOUR | 1 | (2,1) | **75,264 / 11,875,500 = 0.633776 percentage points** |
| FOUR | 1 | (2,2) | 70,560 / 11,875,500 = 0.594164 percentage points |
| FIVE | 0 | (2,2) | 2,700 / 11,875,500 = 0.022736 percentage points |
| SIX | 1 | (2,2) | 600 / 11,875,500 = 0.005052 percentage points |

To verify without simulated noise: enumerate each legal joint seat-count profile of the three rank1 and three rank2 cards, give it the exact integer original-deal mass

\[
w(\mathbf a,\mathbf b)=\prod_i \binom{s_i}{a_i}\binom{s_i-a_i}{b_i},
\]

and calculate the sum of weights of profiles meeting (exactly one seat plays 1, exactly one plays 2) under frozen tables, then calculate the score again with that one private-type entry changed to rank1. The difference is exactly the integer shown in the table, divided by \(\binom{30}{3}\binom{27}{3}=11,875,500\).

The result disproves a universal **heuristic** such as 'holding two surviving rank1 cards implies you should play rank1 immediately' when the team's reward depends on jointly counting 1 and 2 in the same turn. It **does not** disprove that claiming rank1 could improve ultimate games in other states or under different teammate codebooks. H292 itself lost heavily to the genuine 4/5/6 champions in full games, so its majority-yield prescription is not a promoted policy.

**Follow-on experiment:** Try an early-round contingent owner-yield mechanism that conditions on PUBLIC expected coverage of the *next* rank as well as the current rank, using only an unaltered or correctly rederived original-30-card posterior. Test complete-game wins against champions and same-tail control, not this local witness.
