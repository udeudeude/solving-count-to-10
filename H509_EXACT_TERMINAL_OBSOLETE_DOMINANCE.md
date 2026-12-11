# H509 exact terminal-obsolete private monopoly dominance and original strict rescue

December 11, 2026. Mathematical and computational H509 is separate from the already prospectively frozen H506 live comparisons. It analyzes the legal two-row **FIVE/SIX standard** terminal stage using a player's own current-target monopoly certificate and a candidate **obsolete** replacement, rather than a future rank.

## Theorem (exact, not a winning-rate claim)

Fix a legal FIVE/SIX public prefix immediately before the penultimate simultaneous row. Every player has exactly two cards left. The publicly required target is t. A particular player privately holds the **only unplayed t** among all seats, certified by `publicly_used(t)+own_unplayed(t)=3`, and would otherwise choose an obsolete card v<t.

Compare (a) spending v in the first row and t in the compulsory final row with (b) spending t first and v in the compulsory final row, all other seats' actions fixed.

**Claim: (b) can never convert a win into a loss.** The baseline first row cannot count t because the monopoly owner abstains and nobody else can play it. Thus baseline can win only by a unique singleton count of every rank t,t+1,...,10 in the compulsory final row. Switching to (b) counts t in the first row (possibly followed by further future ranks) and leaves the final row with **exactly the same ranks above t**, changing only owner t to obsolete v. Consequently every rank needed from the updated final target through ten remains a unique singleton in the final row. If first row already won, success is immediate. Therefore any original winning continuation remains winning. QED.

The theorem is pointwise for an unchanged prefix and a **two-row compulsory terminal structure**. It does not extend to an earlier FIVE/SIX row with later voluntary actions, nor to spending a FUTURE rank v>t, nor to private uncertainty without the exact monopoly certificate. FOUR's seventh-row no-regression follows separately because it is the true final row with no eighth row.

This predicts why H506's `terminal_obsolete` arm exhibits no regressions in its 1,800-game original comparison, but it cannot predict a positive rescue frequency.

## Strict improvement is physically possible

H509 constructs two new full original 30-card, one-card-per-seat, publicly attributable examples at target8. Both have residual hands:

| Seat | FIVE | SIX |
|---|---|---|
| 0 | 1, 8 | 1, 8 |
| 1 | 9, 2 | 9, 2 |
| 2 | 10, 3 | 10, 3 |
| 3 | 4, 5 | 4, 5 |
| 4 | 6, 7 | 6, 7 |
| 5 | none | 1, 2 |

FIVE four prior full rounds (target progression 1→2→5→7→8):

```
(6,10,1,4,7)
(1,4,3,2,8)
(9,5,6,3,8)
(7,10,5,9,2)
```

SIX three prior full rounds (target progression 1→4→7→8):

```
(10,1,3,6,2,7)
(5,9,6,8,8,4)
(3,4,7,10,5,9)
```

Every full 30-card case has exactly three of each rank and the right original initial hand sizes. At target8, baseline first response `(1,9,10,4,6[,1])` stalls, compulsory final `(8,2,3,5,7[,2])` counts 8 only and loses. Switching seat0's obsolete 1 to its private last 8 makes first response `(8,9,10,4,6[,1])`, counting 8,9,10 and **winning outright**. Hence improvement is possible, although H506 observed no such winning rescue in its tested natural champion-conditioned deals.

Separately, H507 proves the opposite risk for replacing a *future* rank 9: original FIVE/SIX deals can win by deferring 8 and lose when 8 is played early, due next-row rank9 collisions. Thus the exact comparison hinges on whether the substituted card is already obsolete.

## Skepticism and scope

The independent scalar scorer `h509_terminal_obsolete_dominance.py` verifies complete original three-copy rank multiplicities for both constructive examples and exhaustively enumerates a rich subset of legal two-card residual states with the monopoly holder `(1,8)`, other seats' hands drawn from 1/7/9/10 and no rank exceeding original three-copy multiplicity. All baseline victories must remain victories when the obsolete card is substituted with 8; some additional rescues must exist. The proof itself applies beyond this finite class. No opponents' private cards are accessed by the playable H506 agents; complete hands are used solely for off-line mathematical proof and skeptical testing.

**Champion result unaffected:** H506 qualified controls H384/H398/H196 remain; no new holdouts spent or promotion.
