# H494 exact no-premature-monopoly theorem

December 11, 2026. A small but strategically decisive impossibility theorem, motivated by the H491 target bottleneck and the H492 certified-cascade experiment. Applies to original 4/5/6 STANDARD and, more generally, any singleton-advance variant with a finite multiset of cards; no private teammate information is required for its statement.

## Theorem: irreparable last-copy extinction

Let the current target be `t`, and let `v >= t` be a numerical rank whose first two original physical copies have **already** been publicly played. A player privately holds the only remaining copy `v` and elects to play it in the next simultaneous row. Let `t'` be the publicly computed target **after** that row. Then:

1. Rank `v` is certainly a singleton **in that row**, regardless of the other players' unknown choices, because its other two physical copies have been discarded.
2. If `t' > v`, rank `v` has been successfully counted in this row. This is possible only if the same row also supplied a unique copy of **every rank from t through v-1**.
3. If `t' <= v`, victory is mathematically impossible from that point onward, regardless of any remaining cards, hidden information, future decisions or extra rounds. All copies of `v` have been spent *before* counting `v`. No future simultaneous row can contain it, so the target can never advance beyond `v`.

**Proof:** Exactly three physical copies of `v` exist; two are in prior public history and the private third is in the newly played row. Hence the row contains exactly one `v`. The singleton advancement loop visits consecutive integers in increasing order; if it advances past `v`, it must have encountered singleton copies of every preceding rank in that row, proving (2). If it ends at or below `v`, subsequent rows have zero `v` cards and cannot contain the required singleton `v`. The target is monotone, so it cannot skip `v`, proving (3). This is a strict logical impossibility, not an empirical probability.

## Counterintuitive design consequence

A publicly and privately authenticated singleton is **not necessarily safe to spend**. At current target `v` it is guaranteed to count immediately. At current target `t < v`, that same safely unique card can be a self-destructing action if there is even one unfilled or colliding intervening rank. Merely choosing a lower `v`, narrowing the future-cascade window to `t+1`, or electing a public leader cannot eliminate the risk unless the complete intervening singleton chain is guaranteed.

This precisely separates **ownership certainty** from **timing certainty**. In particular, H492's `cert_cascade` permits future certified ranks and is exposed to irreversible premature burns; `cert_target` cannot prematurely burn *its selected current rank*, though it may hurt for other reasons. No theorem says either intervention beats the original champion. A guaranteed safe future-rank policy would require proof that the intervening chain is secured, not only proof that the chosen rank is unique.

## Verification

The exhaustive independent test [test_h494_no_premature_monopoly.py](test_h494_no_premature_monopoly.py) checks all **28,160** abstract singleton sets for every `t<=v<=10` without `v` in any future row, plus illustrative simultaneous rows with and without complete intervening chains. The test proves the finite 1..10 enumerated consequence independently of H492 policy code. [H493 separate original-deck physical audit](h493_independent_certified_cascade_audit.py) additionally classifies real H492 candidate injections as prematurely spent if the candidate end-of-row target does not exceed the newly played certified rank; every such real case is irrevocably lost. As with any source workflow, do not report audit success until its jobs pass.

## Limits

This theorem does **not** claim that all H492 regressions are caused by premature burns, nor that a future certified number is always a bad play; when its entire prefix chain is unique in the same row it can contribute correctly. It does not permit a player to inspect teammate choices before choosing. Rank extinction is a necessary failure criterion, not a complete decentralized strategy for maximizing wins.
