# Obsolete-card one-round erasure beacon

## New theorem: a reliable information channel without a two-round swap

For a standard 30-card deck containing exactly **three copies** of each number, preannounce a signaling seat `p`, a particular round `r`, and private marker value `m != 1,2`. Suppose the public target entering the round is at least 3 and `p` holds **at least four** physical cards. Let `b` be the action the existing prearranged policy would have taken.

Preagree this deterministic local modification:

1. If `b` is already obsolete (`b < target`) and the sender currently holds **both** 1 and 2, play **1** when it also holds marker `m`, otherwise **2**.
2. If the first condition fails but `b` is 1 or 2, play the lowest other available value.
3. Otherwise play `b`.

A receiver, seeing only the attributed public card played by `p`, interprets 1 as bit 1 and 2 as bit 0; anything else is an erasure. It ignores signals unless the public target is at least 3 and the seat's publicly computable remaining hand size is at least four.

**Exact zero-false-positive theorem:** Every decoded 0 or 1 corresponds exactly to the sender's actual private marker membership in a state satisfying condition 1. The receiver never needs to know the sender's hand. **Proof:** Condition 1 directly establishes the bit when a codeword appears. If condition 1 is false and the original card is a codeword, the sender lacks at least one of 1,2. It can hold at most three copies of the other codeword, hence with four cards in hand must hold at least one other value. Case 2 always emits that non-codeword; case 3 also cannot emit a codeword, otherwise case 2 would apply. Therefore no erasure can masquerade as a bit. QED.

**Immediate progress theorem for genuine bit transmissions:** Since both the original action and both codewords are strictly below the public target in case 1, replacing the original action with the codeword leaves every current-round singleton count at and above the target unchanged. In particular, the target after the signaling round is exactly the same as before the modification. This says nothing about later information-driven teammate choices.

**Important qualification:** An erasure requiring case 2 may replace an obsolete codeword with a *future useful* card, potentially changing immediate progress. An early card replacement also changes residual inventories. No non-regression or average win improvement has been proved. And reusing a five-/six-player Bayesian posterior from the **unmodified** opening is invalid when an action has changed: exact conditioning on this new policy must precede any championship evaluation.

## Why this is more promising than two-round order

It requires **one** already obsolete baseline action, rather than finding two consecutive obsolete plays by one seat. The receiver can distinguish a valid one-bit message from an erasure by construction, even when it has no idea which cards its teammate holds. It is an error-detecting, erasure-aware protocol: the sender's missing codeword is not misinterpreted as a zero or a one.

It has a cost, however: when both codewords are available, the sender spends one codeword it might otherwise have retained; at erasure, changing a planned 1/2 play to a sentinel may change later counting. The protocol is *not* a free communication channel.

## Reproducible empirical examination

`erasure_beacon_standard.py` is a fully legal private-information sender/decoder. The experiment here compares **only the first two rounds** (or another precommitted signaling slot). After the slot it deliberately chooses the same simple, local fallback in both arms, so that no invalid inherited posterior is silently invoked. The original `game.play` engine independently replays the entire 30-card game and verifies attributable one-card reveals and physical supply. Only the signal-slot statistics are reported; neither arm's full-game wins under the artificial fallback are interpreted.

Use **separate independent seeds for each 4/5/6 STANDARD variant**, first to measure eligibility and actual bit yield, then predeclare altered sender/round conventions. Track: whether target 3 was reached before the nominated slot; whether the baseline was about to play an obsolete card; whether both codewords remained; actual bits 0/1; erasures; forced sentinels; and any changed immediate target. Only then should we build a posterior conditioned on the modified policy and compare whole-game victories to DualLateFour, ConditionedFifth, and shield/high-spare on separately frozen paired deals.

The three-player two-distinct-card variant is outside this theorem's immediate research priority.

## Unorthodox hypotheses ledger

- **H70:** A zero-error *erasure* beacon can outperform the consecutive-card timing beacon because it needs only one public action and no second-round coordination. **Proof of legal coding mechanism; population yield and cost not yet established.**
- **H71:** With target at least 3, forcing an obsolete codeword to a non-codeword sentinel when a codeword is missing might paradoxically **improve** immediate progress by playing a needed future card. **Mechanistically possible; count and outcomes require empirical tests.**
- **H72:** A receiver that treats erasure as missing data, rather than bit zero, may avoid the severe false-belief failures found in earlier posterior work. **Exact decode theorem; actual endgame performance untested.**
