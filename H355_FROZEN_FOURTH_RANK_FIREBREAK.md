# H355: exact fourth-rank firebreak, frozen original all-count experiment

**9 December 2026.** FOUR/FIVE/SIX original 30-card one-card STANDARD only. FOUR has exactly seven full rounds; the two long-seat leftovers never play. [Independent exact C++17 mathematical source](h355_fourth_nominee_exact.cpp), [actual original physical experiments](h355_rank_four_firebreak.py), [independent skeptical tests](test_h355_rank_four_firebreak.py).

## Unorthodox hypothesis and exact structural proof

H352/H353 protected ranks1,2,3 with single nominees plus private >=2-copy certificates, but all other seats dumped their smallest rank >=4. Independent exploratory original physical shuffles (20,000 per count, seed family 14775..., not the prospective cohorts) found that lowest-high fallback had immediately spent all three rank4 copies on **0.37% of FOUR, 4.56% of FIVE and 14.11% of SIX** openings. Thus an apparently successful low-rank coordinated opening can permanently extinguish rank4 in one SIX deal out of seven. This is a first-round physical observation, not a completed-game result.

New theorem: authorize rank4 by ONE preagreed public singleton nominee plus anyone privately holding >=2 copies, and give ranks1,2,3 priority as in H353 for FOUR and H352 for FIVE/SIX. Otherwise play a privately held card >=5. This fallback ALWAYS exists: if a five-or-more-card hand contained only ranks1..4, the pigeonhole principle gives a duplicate, which is already an authorized choice. On every possible original deal, ranks1..4 have at most **two** claimants each. There are never three first-row plays of any protected rank. A player sees only their own hand and the common predeal chart.

Independent C++17 exact physical enumeration covers **C(30,3) C(27,3) C(24,3) C(21,3) = 31,967,895,960,000** equiprobable 30-slot rank1..4 assignments, with each seat occupancy quadruple weighted by its successive original capacity binomial coefficients. The exact nonzero occupancy arrangements are 155,570 FOUR, 1,409,100 FIVE and 8,735,680 SIX. All counts independently sum to the same physical denominator. Exact first-three success recovers H352/H353 times C(21,3)=1330.

Fixed first-three nominees: FOUR rank1 seat2, rank2 seat0, rank3 seats1 and2; FIVE/SIX rank1 seat0, rank2 seat1, rank3 seats2 and3. Every possible singleton rank4 nominee was exhaustively scored:

| Players | Lowest rank4 nominee performance | Best predeal rank4 nominee | Exact P(first simultaneous reveal counts 1 through4) |
| --- | --- | --- | --- |
| FOUR | Busy seat2: 7.7265% | **Unused seat3** | **5,104,120,891,520 / 31,967,895,960,000 = 15.9664%** |
| FIVE | Busy seat1: 9.8697% | **Unused seat4** | **4,462,723,920,000 / 31,967,895,960,000 = 13.9600%** |
| SIX | Busy seat1: 8.1132% | **Unused seat4 or5** | **3,613,787,620,000 / 31,967,895,960,000 = 11.3044%** |

This fourth-rank assignment **more than doubles** first-through-four opportunities in FOUR compared with rank4 nominating the rank1 owner. Rank4 collisions of three copies are exactly impossible with any authorized nominee. These are mathematical opening-only optima *within this restricted chart family*, not game-win improvements.

## Frozen prospective, untouched-original-disjoint validation

New independent ORIGINAL SHUFFLED physical seeds, 10,000 per block, two blocks per count:

* FOUR: **14984000000, 14985000000**.
* FIVE: **14994000000, 14995000000**.
* SIX: **15004000000, 15005000000**.

All new cohorts were fixed before looking at those seeds. Four paired own-hand first-row arms: **baseline_min4** (H352/H353 first-three nominee protocol, then smallest held >=4), **idle_min5** (rank4 private certificate plus unused-seat singleton, then smallest held >=5), **idle_cycle5** (same shield, with circular seat-dependent rank5..10 filler), and **busy_cycle5** (same shield/circular filler, but rank4 nominee overlaps the rank1 nominee). First-row comparisons independently replay each physical deal, score success through rank4, loss of rank4 and other future triple-spends, matched rescues/regressions and first counterexample seeds.

The first 2,000 deals in each frozen block additionally run **complete real 7/6/5-round games** for all four arms using the IDENTICAL weak non-Bayesian lowest-useful continuation, independently replaying all completed games. This cleanly tests whether early rank4 conservation survives an ordinary continuation, but it does NOT establish superiority to the true champions or allow using a mismatched old champion posterior. All 4/5/6 action decisions use only own cards, public rank/attributed history, and the fixed codebook.

The prior exploratory local samples on seeds 14775... and 14976... were used for designing the falsifier, not included as prospective evidence. Reproducible source jobs must verify the new frozen six cohorts. No untouched championship holdouts are expended.

## Safeguards and verdict scope

This H355 charter's opening optimization is not a solution of Count to 10. A sixth-seat cycle filler may dramatically reduce rank5–10 triple collisions but also delay useful rank5 counting. An observed increase in first-four success does not establish higher complete-game victory probability. Future legitimate champion challenge requires a NEW policy-conditioned original 30-card Bayesian posterior matching the full changed early protocol and independently paired actual victories. Current confirmed champions remain FOUR H262, FIVE H216, SIX H196. Seven-day pilot score stays based on actual work done 2–8 December, not today's activity count.
