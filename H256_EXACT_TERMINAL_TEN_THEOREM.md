# H256 exact theorem: a public mini-lottery over rank-10 claimants

Date: 7 December 2026. This is a **mathematical, original-deck-compatible result**, not a claim of improved average game victories. Source: [H256 code](h256_terminal_ten_public_lottery.py), [independently implemented skeptical enumeration](test_h256_terminal_ten_public_lottery.py), [frozen real-game protocol](H256_FROZEN_LAST_TEN_LOTTERY_PROTOCOL.md).

## Trigger and exact endgame reduction

At the **penultimate** simultaneous round with public current target **10** and **zero previously played 10s**, three copies of 10 remain. The active hands at that instant have capacities:

- FOUR: (2, 2, 1, 1), after six complete rounds.
- FIVE: (2, 2, 2, 2, 2), after four complete rounds.
- SIX: (2, 2, 2, 2, 2, 2), after three complete rounds.

Every player with one card is forced to play it. All other ranks are then obsolete. If J tens are played this round, the team wins **iff J=1 or 3-J=1**: one 10 succeeds now, or exactly one copy survives for compulsory final play. Thus J=1 OR J=2 wins, and J=0 OR J=3 loses. The two possibilities are disjoint because no other rank is needed.

No later Bayesian posterior or strategic decision is required: remaining hands contain one card each (or, in FOUR, only the original two longer hands remain active).

## FOUR: a pointwise deterministic rescue rule

A player with two tens plays 10. Any player with a compulsory one-card hand plays that card. A long-hand player with exactly one 10 plays the *other* card, not 10. Other players play their incumbent legal choice.

**Theorem:** Under the trigger, this privately executable rule wins for every original-deck allocation, without inspecting another player's hand. It therefore cannot turn a baseline win into a loss when applied only at this single late trigger after identical preceding plays.

**Proof:** Let J be the number of tens played now. If J=0, neither short-hand player has 10 and neither long-hand player has two tens. But then at most one 10 is held by each of the two long-hand players, contradicting the three remaining copies. If J=3, all three tens would have to originate from short-hand compulsory players (at most two exist), or from at least one long-hand double-ten holder. The latter accounts for two physical copies but at most one present play: two short compulsory tens plus one double-ten holder would require at least four physical tens. Therefore 1<=J<=2, which wins now or at the forced final round. QED.

The hypothesis *three remaining tens* is indispensable: with two copies, the two short seats might each be forced to play a 10 simultaneously and lose, and neither has another choice.

## FIVE/SIX: 90% minimax victory using negatively correlated public choices

Choose a uniform **public subset before dealing**, independently of all hands. In FIVE select exactly two of five seats; in SIX select exactly three of six. Double-ten holders always play 10. A singleton-ten holder plays 10 if selected, otherwise its other obsolete card. The subset is common public knowledge, not a message passed after dealing.

Only two partitions of three tens across length-two hands exist:

- **2+1:** The double-ten holder plays 10 now. The singleton-ten holder either plays or waits. Thus J is 1 or 2, and victory is certain.
- **1+1+1:** Let X be the number of three holders included in the uniformly selected public subset. The only losing cases are X=0 and X=3.
  - FIVE, subset size two: X=3 is impossible; P(X=0) = C(2,2)/C(5,2) = 1/10. Win probability = **90%**.
  - SIX, subset size three: P(X=0 or X=3) = [C(3,3)+C(3,3)]/C(6,3) = 2/20. Win probability = **90%**.

Thus the *worst physical allocation* succeeds with probability 0.9 over the independent common-public draw. This is not 90% overall game success, and it is not a fixed-subset guarantee. If the lottery is predetermined and adversarially correlated with the hidden deal, the guarantee does not apply.

Contrast independent equal-probability **private** coins: for three distinct holders the success event J=1 or2 has probability 1-(1-p)^3-p^3, at most **75%** when p=1/2. A common-public *fixed-size subset* creates useful negative correlation and raises this precise conditional probability to 90%. The gain is not from learning who holds the cards, but from preventing independent choices from landing all together on the same extreme.

## Why this matters, and its limits

1. It is a fully executable, **no hidden-hand-leak**, no-postdeal-talk protocol, with public attributable cards and unequal FOUR hands.
2. The remarkable FOUR pointwise guarantee is a complete mathematical result for the extremely narrow endgame trigger; it may occur too seldom to improve observed win rates.
3. FIVE/SIX can regress on a specific deal for a specific public subset. Their 90% bound applies over genuinely independently sampled predeal public subsets, and must not be confused with champion-relative improvement.
4. A strategy that changes an *earlier* round would need a reconditioned exact Bayesian posterior. Here no adaptive decisions remain after the changed round, so the original champion's inference is used only on an unchanged prefix.
5. The [frozen paired original-game trial](H256_FROZEN_LAST_TEN_LOTTERY_PROTOCOL.md) separately determines trigger frequency, actual rescues/regressions, uncertainty and whether count-specific champion promotion is warranted.

**Independent check:** the test suite enumerates all three-copy distributions compatible with (2,2,1,1), (2,2,2,2,2), and (2,2,2,2,2,2), and independently reimplements the resulting compulsory plays, comparing each exact rational probability with the mathematical source enumerator. The proof above does not depend on sampling.
