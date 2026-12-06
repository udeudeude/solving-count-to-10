# H193: Full TWO-seat correlated private-rank-two codebooks cannot improve H186's rank-one election

**Research scope:** exact original one-card STANDARD 30-card physical deal for FOUR (8/8/7/7), FIVE (6 each), and SIX (5 each). No THREE. This is about **first-round exactly one rank-one card played**, not complete-game victories or the actual H189/H188/H126 champions.

## Stronger exhaustive result

H192 ruled out every single player's arbitrary eight-bit private rank-two claimant rule, and every one- or two-bit perturbation. Those results left open a *coordinated two-seat intervention changing many contingent decisions simultaneously*. H193 closes that hole **exactly** for all 31 distinct pairs of seats across the three variants.

| STANDARD players | Initial H186 unique-one probability | Full two-seat codebook pairs inspected | Exact two-seat improvements |
| --- | ---: | ---: | ---: |
| FOUR | 3,108 / 4,060 (76.55%) | 6 x 65,536 | **0** |
| FIVE | 2,836 / 4,060 (69.85%) | 10 x 65,536 | **0** |
| SIX | 2,560 / 4,060 (63.05%) | 15 x 65,536 | **0** |

Exactly **31 x 65,536 = 2,031,616** distinct ordered *seat-pair codebook combinations* are covered by the proof algorithm, including codebooks with many simultaneous differences. The baseline is an exact global two-seat best response for each fixed pair while every other seat remains H186. There are neutral plateaus, especially in SIX. The result is **not** a global optimum when three or more players coordinate changing their tables.

## How full search is exact without brute-running two million games

There are three physical ones and three twos; conditional tables depend only on private own counts of each. Enumerate the 400/1,225/3,130 feasible joint multiplicity vectors for FOUR/FIVE/SIX, weighted by the integer product of seat-wise binomial coefficients. The total is **C(30,3)C(27,3)=11,875,500** equally weighted original card-placement possibilities per variant.

A seat with three ones always claims; a seat with zero ones cannot. Other seats have at most eight (one-count or two-count x four possible own-two counts) hypothetical action bits. Fix two seats i,j; write the EXACT objective difference from H186 as

`Delta = sum_t A[t]x[t] + sum_u B[u]y[u] + sum_{t,u} Q[t,u]x[t]y[u]`.

The coefficients are sums of four explicitly recomputed exact one-claim outcomes in each weighted world: unchanged, flip i, flip j, flip both. **There are no higher-order terms** when all other seats are held fixed. For each of 256 possible full i codebooks, the optimal full j codebook chooses each bit independently iff its linear marginal gain is positive. Thus we solve each of the 31 unrestricted 256x256 two-seat searches **globally**, with no local-search approximations. A second direct weighted-world enumerator independently checks every optimum and nontrivial alternate masks. Skeptical original `game.deal` and `game.play(...cards_per_turn=1)` tests verify legal physical rules and FOUR's unequal hands.

## Judgment and unorthodox hypotheses ledger

- **H193-A falsified within a strong restricted class:** shared rank-two count variation lets *two cooperating seats* escape H186's locally optimal first-round election. None of 31 exact two-seat codebook optimizations can improve.
- **H193-B open:** coordinated *three-or-more*-seat action-table changes may find a remote basin unreachable by all two-seat deviations. Its combinatorics differ from the two-seat bilinear problem.
- **H193-C open:** the public symbolic meaning of wasted rank-two cards might improve **SIX actual decentralized terminal conversion** even when it cannot improve first-round singleton rank-one probability. Such a strategy requires a correctly conditioned whole-protocol physical posterior, source replay, and disjoint complete-game holdouts, not this rank-one-only certificate.

Reproduce: `python h193_pair_signal.py`; `python -m unittest -v test_h193_pair_signal`. NO champion promotion. FOUR H189, FIVE H188, SIX H126. Thirteen historical confirmed improvements.

## Independent source verification

[H193 GitHub original-game skeptical tests and complete exact outputs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47697458246): three independent tests, 31 seat pairs across 4/5/6, all nonpositive changes, no missing physical weighted deals. The earlier first-run verification [also passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47697407684). This does not extend the theorem to actual full-game victories.
