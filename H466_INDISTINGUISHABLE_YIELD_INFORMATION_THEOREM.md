# H466 exact impossibility: two physically indistinguishable deals require opposite actions

**December 10, 2026. A zero-error information-theoretic impossibility theorem for each original FOUR, FIVE and SIX STANDARD variant.** This is not a measured policy gain and requires no opponent-hand disclosure during actual play.

### Statement

For each number of players n=4,5,6, there exist **two fully legal original 30-card deals** satisfying all standard dealing, simultaneous attributed play and round limits, and one identical globally preagreed opponent policy, such that at the critical target-8 decision:

1. The publicly revealed, seat-attributed COMPLETE history is *exactly the same* in the two deals.
2. The acting seat's entire original hand, current remaining private pair (2,8), seat index, current target, preagreed strategy, and any deterministically reconstructible own action memory are *exactly the same*.
3. In the first world, **yielding 8 to obsolete 2 wins**, while **playing 8 loses**.
4. In the second world, **playing 8 wins**, while **yielding to 2 loses**.
5. Opponents make all decisions from their *own cards* and the shared public preagreed chart. Nobody looks at hidden hands or talks after dealing.

Therefore no deterministic decision function of the legally observable public history and acting player's private cards can guarantee to select a winning action in **both** worlds. Any randomized selector that plays target with probability p has victory probabilities **p** in the target-world and **1-p** in the yield-world. An adversary who selects the world before that action can guarantee success probability *at most one-half*. The equal mixture of the two worlds also gives exactly one-half expected success for ANY local randomized policy. This result concerns this two-world conditional decision subgame, **not an upper bound on winning the entire game over uniformly shuffled original decks**, and does not prevent better probabilistic strategies.

### Fully reproducible construction

[H466 exact source](h466_indistinguishable_yield_worlds.py) reconstructs the full original 30-card hands, runs the preagreed early action chart, replays all four combinations in each count with the original independent physical game auditor, and asserts full equality of the observed prefixes and the actor's entire original and remaining hand. [Independent skeptical tests](test_h466_indistinguishable_yield_worlds.py).

In each row below all pairs are **the other players' privately held cards AFTER the shared public prefix**; the acting seat always has (2,8). Opponent action chart is the same in both worlds and depends only on the playing seat's own pair: FOUR seat1 plays its maximum (seats2,3 compulsory); FIVE/SIX seats1,2 play their maximum and all other opponent seats their minimum; final FIVE/SIX turn is compulsory.

| Original variant | Other private residual hands in YIELD-WINS world | Other private residual hands in TARGET-WINS world |
|---|---|---|
| FOUR | (1,8), (9), (10) | (8,9), (10), (1) |
| FIVE | (3,8), (4,8), (1,9), (5,10) | (8,9), (8,10), (1,3), (4,5) |
| SIX | (3,8), (4,8), (1,9), (5,10), (6,7) | (8,9), (8,10), (1,3), (4,5), (6,7) |

The FOUR shared SIX earlier rounds, each four seat-attributed cards in seating order:

```
(1,2,3,8)    -> count 4
(4,5,6,7)    -> count 8
(1,2,3,4)    -> count 8
(3,4,5,6)    -> count 8
(5,6,7,9)    -> count 8
(7,9,10,10)  -> count 8
```

FIVE's four shared early rows and SIX's three shared early rows are those in [H462](H462_ORIGINAL_DECK_YIELD_RESCUE_THEOREM.md), again ending target8. Each original entire-deck partition has exactly three copies of every number, and the actor's complete original hand is identical between worlds. The other seats' last pairs are redistributed without changing public history or the multiset of all remaining cards. Public checksums, available-rank counts, public surplus, attributed history and obsolete-bank measurements are therefore also identical in the opposed worlds.

FOUR yield-wins world: other planned final cards are **8,9,10** so actor's 2 yields unique 8/9/10 to win; actor's 8 would duplicate 8 and lose. FOUR target-wins world: others plan **9,10,1**, so actor's 8 completes the unique 8/9/10 chain; actor's 2 would leave target8 absent and lose.

FIVE/SIX yield-wins world: other penultimate planned cards include **two 8s**, so actor yielding 2 preserves its own last 8 for a unique final round with 9,10, winning. Actor playing its 8 would exhaust all three copies, and lose. FIVE/SIX target-wins world: opponents' planned penultimate cards contain **9 and 10 but no 8**, so actor playing 8 immediately finishes the 8/9/10 chain and wins. Actor yielding 2 leaves the target uncounted, and the final row has three 8s, losing.

### What this means, and what it does not

H461's four public-nominee protocols lost games on all THREE counts even though legal target yields rescued three FIVE and one SIX game. H466 proves a formal reason why public attribution plus private numerical possession alone cannot produce a **universally correct zero-error** late-action chart in these worlds. The obstacle is unavoidable informational ambiguity, not merely poor numerical threshold tuning. Even a strategist informed of the opponents' *policy descriptions*, but not their unseen hands, can encounter opposite intended-action outcomes under identical public observations.

The next valid question is probabilistic, not deterministic: what are the **correctly conditioned** odds of each world given the original dealer, all public earlier actions and known policy? Can a legal action chart improve expected actual victories with a conservative confidence threshold? The proof does not foreclose that project, and must not be presented as a universal bound of 50% on original-game victory rates.

This theorem adds to [H464's exact FOUR expected-gain sign](H464_FOUR_TERMINAL_YIELD_POSTERIOR_THEOREM.md) and [H462's legal single-world rescue constructions](H462_ORIGINAL_DECK_YIELD_RESCUE_THEOREM.md). All are mathematical claims with independent executable original-deck witnesses; [H465 H461 prospective original paired games](H465_COMPLETED_H461_ORIGINAL_RESULTS.md) are separate empirical evidence and show no new qualified champion. FOUR ends after seven full rounds/two unused cards; FIVE has six full rounds and SIX five, with public attributable plays and no postdeal communication.
