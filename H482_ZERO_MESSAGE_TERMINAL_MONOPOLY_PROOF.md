# H482 exact zero-message terminal monopoly theorem, and sharp FOUR reversal

December 11, 2026. A **mathematical, conditional, unweighted** result about rank-ten ownership, not a champion qualification, full-game optimization or original-dealer probability estimate.

## Setup

The original deck has three of each integer rank 1–10. Every active seat chooses exactly one card simultaneously, and public counting advances on values represented exactly once in a round. No after-deal discussion or other player's unseen card can be inspected.

At FIVE/SIX's penultimate round all seats hold exactly two cards, with one completely forced round afterward. Suppose the current required rank is exactly 10. Write c_i in {0,1,2} for the number of 10s currently held by seat i, with S=sum(c_i)≤3. Other cards must be less than 10.

Define **ALL_MIN** as every seat playing its minimum held card. Define **PILOT** as public, fixed seat0 playing 10 if privately held, while all other seats (and seat0 if it lacks10) play their minimum. No public ownership bit is transmitted. Both protocols are fully determined before the deal.

## Exact terminal payoff theorem

Under ALL_MIN, a seat plays 10 now exactly if it holds two 10s. There can be at most one such doubleholder. If one exists, this seat supplies exactly one 10 immediately and the game is won. Otherwise no 10 is played now, and the physically forced next row will contain exactly S 10s, winning precisely when S=1. Therefore:

**ALL_MIN wins iff (S=1) or (there is a doubleholder).**

If c_0=0, PILOT coincides with ALL_MIN pointwise. If c_0≥1, seat0 contributes 10 now. If no other seat has two tens, this is the sole 10, so victory is immediate. If another seat has two tens, the response has a two-ten collision, but there are at most three original 10s; the doubler retains the only 10 in the deck, and the entirely compulsory final row has exactly one 10, guaranteeing victory. Consequently:

**PILOT wins iff (c_0≥1) or (S=1) or (there is a doubleholder).**

This yields both (a) unconditional weak PILOT dominance over ALL_MIN for EVERY compatible abstract hidden ten allocation, and (b) a strict PILOT advantage on every state where c_0≥1, S≥2, and each c_i≤1. Neither assertion implies that PILOT dominates the existing qualified champion, which uses a much richer policy-conditioned opening and terminal plan. This theorem applies to target10 only as a *winning* theorem, although the two-round collision argument can ensure progress through other target values without guaranteeing completion through ten.

## Exhaustive independent allocation checks

For FIVE and SIX, enumerate every vector in {0,1,2}^N with 1≤S≤3, counting each vector once rather than weighting by the physical dealer probability. An **independently written two-round physical selector** reconstructs each seat's 2-card hand and applies every choice and forced final draw.

| Players | Allocation vectors | ALL_MIN wins | PILOT wins | Strict PILOT-only wins | PILOT-only losses |
|---|---:|---:|---:|---:|---:|
| FIVE | 50 | 30 | 40 | 10 | 0 |
| SIX | 77 | 42 | 57 | 15 | 0 |

Source: test_h481_certificate_free_ten_mutex.py and H481's score_rank10_terminal. These two codepaths were authored independently; they agree on every allocation vector.

## Why FOUR reverses the result

FOUR's actual original deal has 8/8/7/7 cards. On the **seventh and last** simultaneous row, seats0/1 can have two remaining cards each but seats2/3 hold only **one** each. There is no eighth row. Therefore a short seat holding a 10 must contribute it regardless of the pilot's action.

Unweighted abstract FINAL-round vectors have c_0,c_1 in {0,1,2} and c_2,c_3 in {0,1}, and 1≤S≤3. ALL_MIN plays10 from a long seat only when the long hand contains two 10s, and from either short seat exactly when its one remaining card is10. PILOT additionally plays10 whenever seat0 owns any 10.

An independent exhaustive enumeration of all **22** vectors gives:

| FOUR final rank-ten states | ALL_MIN wins | PILOT wins | PILOT rescues | PILOT regressions |
|---|---:|---:|---:|---:|
| 22 unweighted count vectors | 12 | 9 | 2 | 5 |

A sharp regression witness is (c_0,c_1,c_2,c_3)=(1,0,0,1): under ALL_MIN, seat0 plays its non-10 and the sole forced short-seat10 wins; under PILOT, both seat0 and seat3 play10, collide and lose. A strict PILOT rescue is (1,0,0,0): under ALL_MIN, the pilot plays its non-10 and nobody contributes10; under PILOT, the unique10 wins. No eighth turn can fix FOUR's collision.

All these are structural classes, NOT estimates of real game likelihood or evidence of new qualified play. The critical empirical falsifier is [H481's fresh three-arm original-deal study](H481_FROZEN_CERTIFICATE_FREE_TEN_MUTEX.md), not the algebra.

## Cross-disciplinary interpretation

In distributed control, a team can condition one actor's contribution on its PRIVATE state while every other actor follows a fixed complementary policy. No private-state message is logically necessary to establish conditional success. Communication still has value for selecting **whether to activate that complementary policy**: without a message, teammates may withhold useful cards when the pilot lacks the target. The terminal geometry sharply determines whether the trick works at all. FIVE and SIX have a forced corrective round; FOUR does not.
