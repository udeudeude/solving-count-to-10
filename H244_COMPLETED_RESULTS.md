# H244 COMPLETE: universal obsolete-card order coding versus a decisive SIX deadline

**2026-12-07.** [All seven H244 verification/cohort jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47943551381) (16 skeptical tests and 6 independent physical cohorts); [constructed 4/5 universal-decoder witness PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47943844098). **1,360 original 30-card STANDARD champion games**, 4/5/6 only, one card per active player. No new strategy or champion promotion.

## Exact mathematical result

Suppose a publicly designated sender holds two DISTINCT obsolete ranks a<b<current target and will play them on two consecutive rounds. The sender can encode a bit by playing a,b for zero or b,a for one. The receiver needs neither the sender's private hand nor advance knowledge of which pair it holds: it simply compares the two successive publicly attributable ranks. Both ranks remain obsolete because counting targets never decrease. For **fixed choices of other players**, both the counting trajectory and the remaining physical multiset after the two rounds are unchanged in either order, even with multiple simultaneous senders.

Thus H243's odd-cycle obstruction {2,4},{4,6},{2,6}, which rules out a **single-turn fixed rank-coloring** zero-error bit, disappears for the two-turn comparison code. It is optimal at two uses for that particular unknown-support family. Exact independent local mathematical enumeration verified all **240** possible target/pair/bit combinations. The H244 original-engine game audit exhaustively rechecked **4,376** simultaneous bit assignments with zero counting or resource violations, and the skeptical tests include three concurrent senders and a sharp public-reaction counterexample.

Critically, the generic two-turn **order** receiver (rather than pair-specific labels) also wins all FOUR H242 constructed original physical worlds: FOUR A sender 5 then 7 and B 7 then 5; FIVE A 2 then 7 and B 7 then 2. All four original games win under preagreed private/public-only actions. These are specially constructed witnesses, not random-game wins attributable to a new strategy.

## Exact timing obstruction

The missed coordination opportunities found in H233 arise at the **third-last round**: FOUR index 5, FIVE index 3, SIX index 2. For SIX, a bit completed before round 2 would have to occupy rounds 0 and 1. But round 0 starts at target 1, meaning **there cannot be an obsolete card**. Consequently NO two-consecutive-obsolete-action permutation code can transmit in time to influence SIX's third-last round. This is a theorem about this channel's latency, NOT an impossibility result for one-round or nonobsolete signaling.

## Frozen champion-game observations

Each row uses the incumbent FOUR H220 / FIVE H216 / SIX H196, with unchanged true-game policy. A candidate is a naturally observed pair of different obsolete card actions by the same actor in consecutive rounds, which would admit the order reversal if all other choices are frozen. These numbers are **not rescued wins, achievable success rates, or a prospective full signaling policy**.

| Players | Champion wins | Any two-turn bit window | Delivered before third-last | Delivered before penultimate | Losses with on-time third-last window |
|---|---:|---:|---:|---:|---:|
| 4 | 417/500 | 358/500 (71.6%) | 219/500 (43.8%) | 316/500 (63.2%) | 20/83 |
| 5 | 252/500 | 294/500 (58.8%) | 67/500 (13.4%) | 167/500 (33.4%) | 12/248 |
| 6 | 84/360 | 131/360 (36.4%) | 0/360 (0.0%) | 36/360 (10.0%) | 0/276 |

Independent predetermined two-block checks for delivered-before-third-last: FOUR **123/250 and 96/250**, FIVE **38/250 and 29/250**, SIX **0/180 and 0/180**.

- 4 players: at least two disjoint two-round sender windows in **238/500** games; a window beginning early enough for third-last with sender privately holding rank 10 in **101/500** games, including only **7/83** champion losses. Sender's privately checkable full remaining numerical monopoly plus any window: **62/500**.
- 5 players: at least two disjoint two-round sender windows in **171/500** games; a window beginning early enough for third-last with sender privately holding rank 10 in **26/500** games, including only **3/248** champion losses. Sender's privately checkable full remaining numerical monopoly plus any window: **32/500**.
- 6 players: at least two disjoint two-round sender windows in **64/360** games; a window beginning early enough for third-last with sender privately holding rank 10 in **0/360** games, including only **0/276** champion losses. Sender's privately checkable full remaining numerical monopoly plus any window: **0/360**.

A hidden bit is not automatically strategically valuable. In losses, even the availability of a pre-third-last window is uncommon for FIVE and impossible for SIX; having such a window while privately holding 10 is rarer still. These conditions do not show the *other possible bit value* is also available at a matched public information set.

## What is NOT proved

A changed first action can cause other actors to change their second action, invalidating the frozen-others resource certificate. Actual policies need publicly known sender/receiver windows, error/erasure handling when the sender lacks the requisite pair, and a coherent original-deal posterior for all changed public actions; arbitrary fallback plays can falsely resemble valid codewords. The SIX theorem rules out ONLY this two-obsolete-card, two-round early channel. There is no new candidate actual-win comparison or holdout, so **FOUR H220, FIVE H216 and SIX H196 remain champions**.

**Next:** For SIX prioritize one-round early signaling under public-history-conditioned support families; for FIVE act before third-last index 3 and for FOUR before index 5. Implement an erasure-aware full private/public-only strategy with correct posterior, then conduct fresh paired original-deal actual-win comparisons and untouched holdouts separately by player count. No three-player computation.

[Preregistered seeds and falsifiers](H244_FROZEN_ORDER_CHANNEL_PROTOCOL.md) | [complete raw outputs and witness seeds](H244_RAW_COHORTS.json) | [source](h244_order_channel.py) | [skeptical tests](test_h244_order_channel.py) | [original four/five general-decoder source](h244_h242_order_witness.py).
