# H590: exact first irreversible joint-row interventions in original FIVE

December 12, 2026. [Source](h590_first_irreversible_row.py) · [Frozen outputs](H590_CAPTURED_JOINT_ROW_REPAIRS.json) · [independent GitHub success, 49010349165](https://github.com/udeudeude/solving-count-to-10/actions/runs/49010349165).

**New finding: a concrete original FIVE position requires TWO players to change cards simultaneously to preserve an omnisciently achievable win.** This is a mathematically exact **local** lower bound relative to the actual H588 bridge continuation, not a globally necessary number of changes from the initial deal.

## Setup and exact decision procedure

Two original six-round 5-player hands, seeds 20588950215 and 20588950290, appeared in the frozen H588 champion/bridge/shelter development cohorts. H589 proved that after each guard's certified first divergence from the qualified H398 champion, an omniscient win was still physically possible. Both legal H588 guards nevertheless lost.

For each corrected game, take its actual full public-play sequence. Starting at the physically winnable first corrected prefix, find the **first row after which even perfect-information cooperative play in all remaining rounds is impossible**. At this first irreversible row, hold the complete preceding game fixed and exhaustively enumerate every physically available action for every possible subset of altered seats, in increasing subset cardinality. After each candidate row, use H589's **complete** exact residual-game matching oracle to determine whether any winning continuation exists. Thus the first winning edit cardinality is the mathematically exact minimum number of simultaneous seat deviations relative to that specific legal guard row. The reconstructed winner is independently replayed with original physical hands and official one-card counting rules.

No player is given the offline oracle or any other player's private stock during actual play. The proof describes existence and causal necessity for a **fixed prefix**, not a playable protocol.

## Independently verified results

| Original FIVE seed | Guard | First irreversible guard row | Exact minimum seats to alter | Exhaustive candidate rows examined |
|---|---|---:|---:|---:|
| 20588950215 | bridge | 5 | **2** | 8 |
| 20588950215 | shelter | 5 | 1 | 3 |
| 20588950290 | bridge | 5 | 1 | 4 |
| 20588950290 | shelter | 4 | 1 | 7 |

The first seed's bridge mode provides the decisive two-seat witness. Before row five, the required target was 6. The legal H588 bridge agents actually played (9,9,6,7,6), which could not be salvaged in the one remaining round regardless of omniscient cooperation. Changing only seat 0 or only seat 2, or any other single seat, does not make a winning continuation possible: all seven possible zero-or-one-seat alternatives, plus the successful two-seat action, were evaluated by the exact oracle.

Changing **both** seat 0 from 9 to 10 and seat 2 from 6 to 4 yields row (10,9,4,7,6), counting from 6 to 8. The final sixth-round physical play (9,10,6,5,8) counts 8, 9, 10 consecutively, finishing at 11. Both rows use only actual player-held cards. The completed remote source and independent original physical replay validate this witness.

The alternative **shelter** policy on the *same original deal* needs only seat 1 to change (9 to 10) at its first irreversible row, yet even that legal privately distributed continuation did not produce the necessary correction. This is strong evidence that global repair distance and *discoverability by decentralized players* are fundamentally different quantities.

## Interpretation and limits

1. H223's own-hand death certificate proves that the proposed original champion move is a guaranteed loss, but does **not** imply a solo substitute will yield a win.
2. H589 identifies actual corrected states that remain fully mathematically recoverable with joint action, while H590 pinpoints subsequent rounds where legal agents squander that possibility.
3. In one fixed source trajectory, no single-player change in the irreversible round can save the game; simultaneous changes by two actors are necessary and sufficient **for that exact fixed prefix and baseline row**.
4. This study examines **two post-selected developmental FIVE deals and four corrected histories**, not a random estimate of how often two-player repairs are required, and not a new private-hand champion. Universal omniscient initial solvability H586 remains separate. FOUR H384, FIVE H398, SIX H196 and untouched championship holdouts remain unchanged.

**Unorthodox hypothesis for subsequent prospective testing:** Treat simultaneous decisions as a distributed fault-tolerant system with an explicit public action-codebook and bounded joint-error correction, rather than applying independent local vetoes. Test whether conveying a rank's *urgency* early through ordinary attributable plays can make a two-actor repair discoverable without illegal communication. Any new full-game protocol must condition its private posterior on its own actual action-selection mechanism, test fresh matched original seeds separately for 4/5/6, and preserve zero virgin-holdout use until promotion criteria are met.


## Independent recalibration audit: essential causal qualification

After obtaining the exact four original physical repair distances, a separately committed [H590 instrumented source run completed SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/49010577266), reporting the number of **legal but uncalibrated off-support H398 posterior fallbacks** in each actual H588 policy game. Repeated source winners and H590 exact repair distances remained identical, but the fallback counts expose an important confound:

| Original FIVE seed | H588 mode | Original-trajectory fallback calls | Exact local repair distance |
|---|---|---:|---:|
| 20588950215 | bridge | **5** | 2 |
| 20588950215 | shelter | **5** | 1 |
| 20588950290 | bridge | **5** | 1 |
| 20588950290 | shelter | **0** | 1 |

Because H588's deterministic fallback applies whenever the qualified original H398 posterior machinery rejects a public history created by the guard, this result is **not sufficient evidence that two well-calibrated decentralized players must fail to coordinate**. It proves a two-actor necessity **relative to one recorded physical row and prefix**, and that specific continuation may be influenced by an off-support fallback. This ambiguity does not invalidate the exact mathematical lower bound or the original full winning reconstruction; it limits interpretation as a general information-theoretic barrier. Designing a correctly reconditioned posterior is a more promising next practical experiment than optimizing an action after its posterior has become invalid. [Machine-readable audited fallback fields](H590_CAPTURED_JOINT_ROW_REPAIRS.json).


## Second independent implementation: complete original physical action brute force PASS

[H591 independently sourced original FIVE GitHub run 49010642519 completed SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/49010642519), and its [literal physical action results are archived](H591_CAPTURED_INDEPENDENT_BRUTE_REPLICATION.json). H591 does **not import either H589's row-matching oracle or H590's joint-edit optimizer**. Instead it enumerates every possible original physical one-card action tuple in each remaining round, recursively explores future legal physical play and independently replays the resulting actual-original-card winner. Thus H591 supplies a different algorithmic proof that a single-seat edit fails on seed20588950215 bridge at its fixed fifth-round prefix, while exactly two edits suffice. All four original H590 exact local minimum distances are reproduced independently: seed20588950215 bridge2/shelter1; seed20588950290 bridge1/shelter1, including identical original winning rows. H591 independently also confirms the 5/5/5/0 off-support incumbent-posterior fallback counts reported by the updated H590 source.

This strengthens the **fixed-prefix theorem** but does not remove the policy-conditioning confound discussed above. Original legal H588 agents have only own-hand/public information, while BOTH mathematical decision algorithms here run strictly offline with full information after the private games. No champion promotion or championship holdout use.
