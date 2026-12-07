# H240 COMPLETE: a one-bit private-information obstruction at the terminal choice

7 December 2026. [Full theorem and two-world legal constructions](H240_PRIVATE_INFORMATION_OBSTRUCTION.md) | [reproducible source](h240_indistinguishable_original_worlds.py) | [passing original-engine and independent replay job](https://github.com/udeudeude/solving-count-to-10/actions/runs/47911820325).

## Exact theorem for each priority player count

FOUR (original unequal 8,8,7,7), FIVE (6 each), and SIX (5 each) each admit two **fully reachable legal 30-card original deals A and B** with these properties:

1. Actor 0 has the **same entire original private hand**, same own previous plays, and same two remaining penultimate options `(9,10)` in both deals.
2. The complete sequence of publicly attributed simultaneous earlier plays, target changes, number of rounds, and current target 9 are identical.
3. Other players use exactly the same pre-agreed, own-hand-only legal strategy in both worlds; no opponent private cards are disclosed to the actor.
4. The genuine original-engine outcomes are **opposites**:

| Hidden world | Actor plays 10 now | Actor plays 9 now |
|---|---:|---:|
| A | **WIN** | LOSE |
| B | LOSE | **WIN** |

In A, the early 9 leads to simultaneous final 10 collision, while holding 9 until last wins. In B, playing 9 now advances to 10 with the other player's simultaneously contributed 10; early 10 collides instead.

**Deduction:** No player-0 policy that depends only on its private hand and the public history can guarantee victory in both equally observed worlds. With an exact *adversarial conditional prior* assigning equal probability to these two possible worlds, the best achievable one-round win probability is **1/2**, even with a randomized choice. The missing distinction is literally one bit. This is **not** a universal 50% upper bound for all Count to 10 games, nor proof that a better pre-terminal team convention is impossible: earlier public actions might distinguish or prevent these two worlds.

## Independent original-engine verification

The same independently developed [h240_indistinguishable_original_worlds.py](h240_indistinguishable_original_worlds.py) checks every rank's exact three-card multiplicity, original 30-card hand sizes, the legality and attribution of every round, identical publicly visible traces, entire actor original private hand equality, the exact opposite outcome matrix above, and independent completed-game replay. All three counts produced the predicted outcome matrix and passed GitHub Actions job **47911820325**. The script uses legal fallback actions if a prearranged rank is not privately held, so its strategy is defined on EVERY physical deal; the special witnesses happen to hold all scheduled ranks.

## Research consequence

This is a rigorous explanation for why the huge three-round omniscient potential in H233/H236 cannot automatically become a last-round own-hand policy. To make actual progress, invent **earlier robust publicly attributable coordination and signaling**, and reconstruct the exact altered-policy original-deal posterior whenever changing those early plays. Novel third-last responsibility codes for FIVE/SIX and FOUR opening protocols deserve higher priority than another local terminal veto. The theorem is mathematical, not an empirical estimate of champion win rates. No new champion promotion and no THREE computation.
