# H246: a one-round publicly decodable **bit-or-erasure** before SIX's third-last move

**Exact constructive result**, 7 December 2026. Four-, five-, and six-player original STANDARD, one simultaneous publicly attributed card per active player. No new complete-game champion claim.

## Protocol

After the first simultaneous round, if the public current target is at least 3, the public has necessarily seen exactly one rank 1 and exactly one rank 2 counted. There are exactly **two physical copies left of each**. Every active seat's residual hand has at least four cards: FOUR 7/7/6/6, FIVE five each, SIX four each.

Prearrange the sender seat and a private Boolean fact to communicate. On round 1:

* If that sender holds **both 1 and 2**, play rank 1 for bit zero, rank 2 for bit one. Both choices are obsolete and cannot change the contemporaneous counting result when others' cards are frozen.
* Otherwise play any own rank at least 3, which must exist. This publicly means **erasure**, not an inferred zero or one.

The receiver, knowing only the public round and attributed rank, decodes 1 to zero, 2 to one, any rank 3..10 to erasure. This is **zero-error even when the sender's private eligibility is unknown**. It requires no discussion after dealing or opponent-hand access. It is legally available in every physically consistent state reaching the qualifying round, with exact original-deck multiplicities.

**Proof of erasure legality:** an ineligible sender lacks rank 1 or rank 2. At most two remaining copies of the other low rank can be in its hand. Since its hand has at least four cards, it must hold at least two cards of rank 3 or greater. Its erasure marker is therefore always available.

**SIX deadline:** its third-last move is zero-indexed round 2; a round-1 signal or erasure arrives on time. H244's impossibility applies only to two-round *obsolete permutation* messages. The new one-round protocol avoids it.

**Information limit:** there can be at most TWO eligible senders simultaneously, because each uses at least one of the two surviving copies of each low rank. If all active seats try to transmit, most must send erasures.

## Essential qualification

The binary branches are **physically nondestructive only with other players' actions held fixed**, because 1 and 2 are already obsolete. The erasure branch may force a rank 3 or higher that would otherwise have been saved. Publicly responsive downstream champions may change decisions; an early altered public history requires a completely rebuilt policy-conditioned posterior. Thus this is a proven *channel with an erasure cost*, NOT a free general strategy, an actual-win improvement, or proof that useful bits are common.

The H245 observational audit separately measures naturally available pairs, actual obsolete choices, loss-conditioned opportunities, and false bit-looking ranks played by an unsignaling champion. Those false positives are removed by the **explicit erasure branch**, at an as-yet-unmeasured strategic price.

## Independent verification

The new exact Python checker enumerates every legally bounded private residual hand multiset of sizes 4,5,6,7, with at most two copies each of ranks 1 and 2 and at most three of every other rank, checking both bits, public decoding and the existence of a distinct erasure rank in all ineligible states. It also exhausts labeled arrangements of two remaining ones and two remaining twos across all four/five/six player residual seats, independently validating policy-blind capacities. A complete six-player original game witness shows the early channel is usable by an actual selected seat. This remains a **mathematical and constructive** result pending end-to-end prospective true-game trials.

**Next falsifiers:** Build a loss-targeted sender election, quantify erasure forced-useful-card destruction, condition receiver likelihood on the entire altered policy, and then test 4/5/6 original paired actual victories on genuinely untouched holdouts before promotion.