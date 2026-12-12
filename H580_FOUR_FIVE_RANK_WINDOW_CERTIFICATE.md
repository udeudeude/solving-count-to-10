# H580: Four- and five-player rank-window Hall certificate

**December 12, 2026.** Original one-card STANDARD only: FOUR has seat lengths (8,8,7,7), seven rounds and two permanently unused cards; FIVE has (6,6,6,6,6), six rounds. SIX stays an independent universal full-information reference, and THREE is not optimized. This theorem is strictly about **omniscient after-deal existence**, not a legal private-hand policy.

## Theorem (conditional, constructive, computer-assisted finite lemma)

For either FOUR or FIVE, suppose the ten ranks 1,...,10 can each be assigned to an **actual seat holding that rank**, with each seat assigned the floor or ceiling of its hand length divided by three, **so that**, after reserving one physical card of each assigned target rank at its seat, **every seat holds at most three unreserved cards from any three consecutive numerical ranks**.

Then the original deal admits a collision-free, chronologically complete win, playing exactly one card per player in each of the original seven (FOUR) or six (FIVE) rounds, leaving exactly one unused card at each FOUR long seat. No communication or hand reveal after dealing is part of the original game; the construction is not a playable protocol because it uses all players' hands.

**Proof.** H579's balanced-representative theorem guarantees some assignment at the required per-seat quotas. The additional three-rank window bound is explicitly checked and is not automatic. For each acceptable assignment, read the ten assigned seat labels in rank order. For FOUR their multiplicities must be (3,3,2,2), and for FIVE they must be (2,2,2,2,2). The finite lemma below proves these label words can be partitioned into at most R chronological blocks such that each block has at most **three** ranks and no seat appears twice. Split blocks, if necessary, to obtain exactly R nonempty blocks. Reserve one physical card of each rank in its block and assigned seat.

Every player has at least four remaining physical cards (FOUR's short seat with three assigned targets has exactly four; every FIVE seat has four). By hypothesis their unreserved stock has **at most three** cards from any rank interval of length three, so cannot *all* have the same forbidden counting block. Each remaining card forbids only the block in which its rank is designated to count. H579 Theorem B's exact residual Hall criterion therefore succeeds at every seat; its matching fills all other player-round cells, leaving the two FOUR extras unused. Exactly one of each required rank appears in its designated chronological round, and the target counts to ten. QED, conditional on the explicit finite lemma.

## Fully enumerated word lemma (computer-assisted, independently cross-checked)

The number of distinct **labeled** words with seat quotas (3,3,2,2) is exactly 10!/(3!3!2!2!) = **25,200**; for (2,2,2,2,2) it is 10!/(2!^5) = **113,400**. For each of these **138,600** words, enumerate the longest valid next block of length at most three and distinct letters. Longest-prefix greedy minimizes the number of blocks: replacing any first block in another partition with its longest valid extension cannot harm the suffix because every substring of a valid block is valid. Complete atlas:

| Players | 4 blocks | 5 blocks | 6 blocks | 7 blocks | Total |
|---|---:|---:|---:|---:|---:|
| FOUR | 14,272 | 9,728 | 1,176 | 24 | 25,200 |
| FIVE | 92,640 | 20,400 | 360 | 0 | 113,400 |

Thus every possible balanced seat word fits the legal horizon, including FOUR's 24 and FIVE's 360 extremal words. The skeptical test uses a separately implemented dynamic program to check every one of the 138,600 greedy minima and every short-block witness. This is a finite computational lemma with a reproducible exhaustive certificate, not a general claim about arbitrary word lengths.

## 60,000 fresh original-deal certificates (local)

Canonical seeded original-physical-deck shuffles, one-card engine; seeds 20580000000 through 20580029999 for each count. The complete backtracking search checks every eligible rank owner, balanced per-seat quotas, and eight exact sliding three-rank occupancy constraints per player. It returns a proof certificate only when all constraints hold.

| Count | Fresh deals | Hands with original cap-three windows (without reservations) | H580 mathematical certificates | Excluded from H580 |
|---|---:|---:|---:|---:|
| FOUR | 30,000 | 607 (2.02%) | **29,745 (99.15%)** | 255 |
| FIVE | 30,000 | 5,575 (18.58%) | **29,834 (99.45%)** | 166 |

This is a marked expansion of a **sufficient proof criterion**, not a legal hidden-hand win rate, not a population-wide mathematical guarantee of 99%, and not universal FOUR/FIVE solvability. Each successful assignment is a checkable certificate. An additional 1,021 FOUR and 1,024 FIVE sampled positive cases were converted to complete physical original-game seven/six-row wins by the source constructor; 800 original seeds per count were examined independently, yielding 795 FOUR and 796 FIVE certified full-game canonical-engine replays with correctly attributable moves. The word atlas, canonical 4/5/6 round limits, and negative controls passed four local skeptical tests.

**Negative controls:** FOUR original seed 20580000214 and FIVE seed 20580000174 have **no qualifying balanced cap-three assignment**, although H579's more flexible general constructor produces actual winning rows. Thus H580 certificate failure is NOT evidence a deal cannot be won. Several five-player pure-monopoly adjacent-rank deals also fall outside this local-window class.

## Conceptual finding and next steps

An unusual reinterpretation of the game as **interval-capacitated transversal selection** produces broad, mechanically checkable sufficient certificates. The first Hall matching chooses target-rank owners subject to short sliding-window packing limits; the finite word lemma forces small chronological counting blocks; the second Hall matching slots leftover physical cards. The old H578 pure-monopoly exchange theorem covers 6.2887% of all FIVE deals, whereas this different sufficient criterion certifies 99.45% of one new 30,000-deal FIVE sample. Their overlap is not enumerated; **do not add these percentages** or call this a full-population probability proof.

Next mathematical target: characterize the rare excluded deals in which every balanced representative assignment violates the sliding-window bound, and prove those games winnable using larger chronological blocks, alternating representative cycles or unrestricted exact full-game search. Separately continue legal hidden-hand cooperation via paired-seed complete-game experiments. This result does **not** change FOUR H384, FIVE H398, SIX H196 champions or consume untouched championship holdouts.

**Reproduce:** Run python h580_rank_window_certificate.py --word-proof; python -m unittest -v test_h580_rank_window_certificate; python h580_rank_window_certificate.py --players 4 --trials 30000 --seed 20580000000, and repeat with --players 5. Recompute all seed-indexed counts; a successful construction is verified against H579's original physical-card conservation and counting progress, with additional independent canonical-engine skeptics.
