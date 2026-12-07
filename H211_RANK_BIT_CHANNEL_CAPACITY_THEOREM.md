# H211: exact finite channel-capacity certificate for one public card

**Frozen mathematics 2026-12-06.** H209 discovered that deliberate even/odd public collateral sends rank-one ownership information with 99+% correctness in FIVE/SIX. Is a perfect error-free version of this message possible, while leaving rank-one claimants unchanged? **No, not if every individual seat must communicate its own bit through the rank of a single non-one card with disjoint, preagreed symbol alphabets.**

## Precise theorem and assumptions

Consider a legal FIVE or SIX original 30-card first deal under the H186 rank-one first-round rule, conditional on a zero first-round claim. Its four outside-charter seats have rank-one counts exactly (1,1,1,0), in some order. For an outside seat holding one 1, its remaining hand contains k=5 non-one cards in FIVE and k=4 in SIX; a seat holding none contains k=6 non-ones in FIVE, k=5 in SIX. Conditional on these rank-one placements, the ranks of the other cards form an exchangeable sample without replacement from **27 physically distinct non-one cards, 3 copies of each rank 2..10**.

Let A be the ranks publicly decodable as “I hold a 1” and B the ranks publicly decodable as “I do not hold a 1”. If the one-card sender is always to communicate without error regardless of its physically possible other cards, then every holder hand must contain some A-ranked card, and every nonholder hand must contain a B-ranked card. These alphabets must be disjoint. For a collection of a distinct non-one ranks and k physical cards, the event that the hand lacks the collection has exact probability

```
Pr(no rank in alphabet of size a | k non-one cards)
  = C(3(9-a), k) / C(27, k),
with numerator zero if 3(9-a) < k.
```

Consequently, to make this probability ZERO for a holder (k=4 or 5), its alphabet requires **at least 8 ranks**; to make it ZERO for a nonholder (k=5 or 6), its alphabet also requires **at least 8 ranks**. But A and B are disjoint subsets of only NINE available ranks. Thus **zero-error per-seat one-rank signaling is impossible**. This proof does not assume that an even/odd split is the best code.

The theorem does **not** forbid more sophisticated joint decoding of all seats' displayed ranks, timing signals across turns, explicit multi-card communication, richer own-hand state, or reliably completing the game. There is no blanket impossibility theorem for Hunter's Count to 10.

## Exhaustive optimal per-seat rank-only channel under strict fallback-decoding

The objective here is the probability that a seat physically lacks the rank alphabet for its truthful bit, given a preagreed disjoint alphabet and strict fallback counted as error. In a zero-claim world three of four noncharter seats are holders, so the relevant average is 3/4 of the holder-absence error plus 1/4 of nonholder-absence error. We searched all **3^9 = 19,683 assignments** (holder symbol, nonholder symbol, unused) and independently confirmed with all **2^9** full binary splits. Both FIVE and SIX have optimal A size **5 ranks** and B size **4 ranks**. Which numerical ranks are assigned to which letter doesn't change this information-only error probability, though it absolutely changes what physical resources get discarded.

| STANDARD | Holder 5-rank alphabet absent | Nonholder 4-rank alphabet absent | Minimum weighted per-seat error | Reverse orientation weighted error |
| --- | ---: | ---: | ---: | ---: |
| FIVE | 0.9810% | 1.6908% | **1.1585%** | 2.8679% |
| SIX | 2.8205% | 3.7198% | **3.0453%** | 6.0786% |

**This is not H209's measured claimant error rate.** H209's decoder examines four *correlated* publicly attributed messages, then chooses a caller, so it can be much better than per-seat bit fidelity. In fact H209's odd-holder code has a less favorable single-seat bit-error rate, yet won more early claimant guesses than even-holder in both FIVE/SIX sampled deals. That contrast is exactly why the metric must follow the game's objective rather than a seductive information surrogate.

## Reproducibility

Run `python h211_rank_bit_capacity_standard.py` and `python -m unittest -v test_h211_rank_bit_capacity_standard`; source outputs exact fractions, independently tested against combinations and all complete binary partitions. Dedicated Github Actions workflow records passing/failing jobs. This is an **exact mathematical result within a carefully defined channel class**, not an actual decentralized complete-game win rate, and so cannot promote any champion.

## Unorthodox hypothesis ledger

- H211-A perfect one-rank per-seat private-bit communication is attainable: **disproved** in the strict specified code.
- H211-B a 5/4 split is optimal over all disjoint rank alphabets for weighted per-seat fallback error: **proved by finite complete enumeration**.
- H211-C better per-seat bit fidelity must give better later-game victories: **refuted as an inference**; H209's reversed orientation already outperforms in early claimant accuracy while having worse per-seat bit fidelity; actual coherent endgames still require H210.
- H211-D joint four-seat decoding could repair local alphabet erasures and be better than per-seat independent decoding: **open**.
- H211-E optimizing the resource value of sent messages, rather than bit fidelity alone, can preserve FOUR/FIVE and aid SIX: **open**.

Primary variants FIVE/SIX exact math, FOUR control in empirical H209, ZERO THREE computation. Confirmed champions still FOUR H189, FIVE H188, SIX H196.
