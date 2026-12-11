# H470 frozen: obsolete-order two-round signaling channel in all STANDARD counts

**December 10, 2026 Eastern. Original 30-card four-, five- and six-player standard games are primary.** No three-player optimization, no untouched championship holdouts.

## New cross-disciplinary hypothesis

A player's pair of two **different, already obsolete numbers** can function as a two-round **order-of-use code**. If the current target at round r is t, and a < b < t are in the same player's hand, sending a then b versus b then a leaves the target trajectory *exactly unchanged in both rounds*, provided every other player's chosen cards are held fixed in the comparison. In both worlds, after two rounds exactly the same multiset of cards remains in every hand. The public attributed sequence could represent one bit (increasing/decreasing) without sacrificing target progress, **conditional on both rounds actually occurring**.

This is a precise, falsifiable **conditional mathematics claim**, not proof of a freely available, publicly self-certifying signaling protocol. A receiver must know which preagreed code phase is being used, and whether an ineligible sender may imitate the same observable sequence. Actual teammates may alter their later choices after observing the signal, deliberately changing the target trajectory; their choices need not remain fixed in a playable strategy. The public pattern can be decoded only after the second round. Hence to use it on a third round, at least three turns must remain.

## Original-deck research frozen before results

On independent never-before-used *development* seed starts:
- FOUR: 20407940000 .. 20407940299, H384 champion
- FIVE: 20407950000 .. 20407950299, H398 champion
- SIX: 20407960000 .. 20407960299, H196 champion

Run complete original standard champion games, all 300 per count, with independent physical replay. At each legally encountered live decision, ask whether the actor privately holds >=2 distinct cards strictly smaller than the current target and there are at least three scheduled full rounds remaining. Observe eligibility *without changing the champion policy* or exposing another seat's cards to it. Offline, independently reconstruct original hands and construct both two-round orderings, holding the other seats' choices fixed. Check target equality after EACH of both rows, exact remaining physical cards, public attribution, and whether a third decision can legally occur; archive count-specific observation counts and representative exact seeds.

Hypothesis: the channel opportunity is nonzero in all 4/5/6 original games, but the prevalence and timing differ substantially with group size. This may be falsified. No promotion claim arises from this census. Further work should design a self-certifying no-talk code, ensure that receivers can identify erasures, and test it as an honest new playable strategy against each count's independent champion.

## Mathematical statement

Let t be the starting required target, and let a != b both satisfy a,b < t. Let A and B be fixed multisets of all *other* active seats' cards in rounds r and r+1. Let advance(t,S) increment t while the current number occurs **exactly once** in the simultaneous row S. Then for both choices a,b, in each round the row's singleton status at any currently needed rank is independent of whether a or b is played by the sender, since those cards are strictly below t and counting targets cannot decrease. Hence

    advance(t,A U {a}) = advance(t,A U {b}) = t1,
    advance(t1,B U {b}) = advance(t1,B U {a}) = t2.

The same two sender cards and the same two other-seat cards have been consumed after two rows, so physical remaining hands are identical. Under a preagreed codebook, increasing order can represent 0, decreasing order 1. This is a **conditional exact commutation theorem**, not a zero-error team communication theorem or a causal guarantee of win improvement.

## Independence and security

Live decisions take only (own_hand, target, public_history, seat, rng). All opponent-hand inspection is strictly after-the-fact mathematical auditing. FOUR must have exactly seven complete rows leaving two cards, FIVE six, SIX five. No discussion or revelation after dealing; rank-labelled public plays are attributed and revealed only after simultaneous choices. This work is separate from H467's exact-four terminal optimization and does not re-score the December 2–8 pilot.
