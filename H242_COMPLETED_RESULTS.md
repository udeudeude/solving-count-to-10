# H242: A no-sacrifice public action bit defeats both H240 hidden worlds

**7 December 2026. FOUR/FIVE/SIX STANDARD only.** [Executable original-engine proof](h242_obsolete_action_signal.py) | [Skeptical tests](test_h242_obsolete_action_signal.py) | [passing GitHub verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/47922474972).

## Constructive theorem

H240 exhibited, in EACH player count, two complete legal original 30-card worlds with identical actor-0 entire initial hand and identical public past plays, but opposite winning penultimate card choices. If the prefix is kept identical, no private/public-only actor rule can win both.

**H242 proves a different, stronger *possibility* statement:** for EACH of those 4/5/6 world pairs, the players can instead agree BEFORE dealing on a single deterministic private-hand/public-history-only protocol in which an earlier *obsolete-card action* publicly reveals exactly one relevant bit and **wins both worlds**. In these witnesses, revealing the bit does not discard a needed 9 or 10, does not change the public counting target at any preceding round, and requires no after-deal conversation or hand reveal. H240's original fixed-prefix impossibility remains correct; H242 deliberately changes that prefix in one world.

The sender is always **seat 2**, who can privately determine whether it holds an extra 10. All other players need only look at its publicly attributable play:

| Players | Public signal round (1-indexed) | If sender lacks extra 10 | If sender retains extra 10 | Resource cost in constructed worlds |
|---|---:|---|---|---|
| FOUR | Round 5 | Play 5 in round 5, 7 in round 6 | Play **7** in round 5, 5 in round 6 | Reorder two already obsolete cards; same remaining private cards |
| FIVE | Round 3 | Play 2 in round 3, 7 in round 4 | Play **7** in round 3, 2 in round 4 | Reorder two already obsolete cards; same remaining private cards |
| SIX | Round 3 | Play **4** | Play **3** | Replace one obsolete play by another, retaining the 10 and a different obsolete card for the penultimate choice |

The next decision, with actor 0 holding (9,10), is fixed in advance: **if the sender signaled extra 10, actor 0 plays 9; otherwise actor 0 plays 10**. In the sender-has-10 case, seat 2 plays its 10 now and the simultaneous public rank sequence uniquely counts 9,10. In the sender-lacks-10 case, another player saves the last 10 for the final turn, so actor 0 plays 10 now and 9 in the last turn. This exactly transmits the action-relevant *one-bit scheduling statistic* identified in H241.

## Original-source result

Under the same preagreed policy (not a hindsight-world lookup), source `game.play` and separately implemented `independent_replay` agree on these complete physical outcomes:

| Count | World A automatic decoded choice | World B automatic decoded choice | Win with decoded choice | Win with wrong forced choice |
|---|---|---|---|---|
| FOUR | 10 now | 9 now | A and B | Neither |
| FIVE | 10 now | 9 now | A and B | Neither |
| SIX | 10 now | 9 now | A and B | Neither |

**Six of six** full original-deck, publicly attributed constructed witness games win under ONE legal private/public rule. The *six wrong-bit controls* lose. All eighteen original source traces are checked for complete 30-card conservation, original hand-size schedule, card ownership, public targets, correct rank uniqueness, and independent replay. Additional skeptical tests show legality on 120 ordinary randomly dealt 4/5/6 source games (40 per count). Those random games establish ONLY legal execution, not a better win rate.

This solves H240's exact constructed adversarial pair **under a new public signaling policy**, NOT the real population problem.

## Interpretation and limitations

1. **PROVED (existential):** An indispensable bit of hidden information can sometimes be signaled without spending a scarce needed rank. Thus an existing information obstruction need not remain an obstruction under a different earlier convention. This is a precise example of **implicit communication through control actions** in the [common-information decentralized team framework](https://arxiv.org/abs/1209.1695).
2. **PROVED (conditional):** All signaling changes in these six physical worlds use cards numerically below the then-current target 9. Earlier count trajectories are identical, and the last required 9/10 resources remain countable.
3. **NOT PROVED:** That such an obsolete-card option exists on all 65,532 H241 compatible rank worlds, that the bit can generally be transmitted without cost, or that an independent real-game win-rate improvement occurs. A swap may be unavailable, ambiguous, or sacrifice an indispensable card in more general hands.
4. **No champion promotion:** FOUR H220, FIVE H216, SIX H196 remain the true-win reference. The H240 exact prefix is also extremely rare under the scripted policy, per H241; this proof is about the *mechanism*, not frequency.

**Falsifiable next experiment:** On naturally occurring FOUR's sixth, FIVE's fourth and SIX's third rounds, calculate the original-deal posterior *under the entire new prospective signaling prescription*. Prefer signals that use obsolete alternatives and incur zero measured future-rank feasibility cost; test both the predicted information benefit and the complete-game paired wins separately against frozen champions, with independent holdouts. Reject an accurate signal if it reduces actual victories. The objective is winning, not communication alone.
