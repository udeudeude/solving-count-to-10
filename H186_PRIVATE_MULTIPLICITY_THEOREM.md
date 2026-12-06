# H186: optimal private rank-one multiplicity certificates (2026-12-06)

## Exact stronger theorem

H183 maximized exactly-one-first-round rank-one claim with a designated subset of seats, permitting only **fixed seat-specific** claimant decisions that do not depend on rank-one multiplicity. Now give each seat the extra *legal private information* whether its own initial hand has **one, two, or all three rank-one cards**. This yields a strictly larger strategy family, with a dramatically stronger exact optimum.

| STANDARD players | H183 fixed-charter optimum | H186 private-multiplicity optimum | Improvement |
| --- | ---: | ---: | ---: |
| FOUR | 2,520/4,060 = 62.07% | **3,108/4,060 = 76.55%** | +14.48 percentage points |
| FIVE | 2,416/4,060 = 59.51% | **2,836/4,060 = 69.85%** | +10.34 points |
| SIX | 2,320/4,060 = 57.14% | **2,560/4,060 = 63.05%** | +5.91 points |

**Exact winning rule for this restricted first-round objective:** every seat holding at least **two copies of rank one** claims it; a seat holding exactly one copy claims it only if in a preannounced charter consisting of **one eight-card seat in FOUR, one seat in FIVE, or either one or two seats in SIX**. Every other seat refrains using its own non-one collateral. Importantly, a seat holding all three copies is *certain* no other seat can claim rank one: a private numerical monopoly certificate. A two-copy holder has only a near-monopoly, but claiming still optimizes the average within this restricted family.

**Proof of *global* optimality within the count-only class.** Let x_i(k) be seat i's deterministic claim bit when it holds k=1,2,3 copies of rank one. For k=3, claiming succeeds with certainty and abstaining fails, so x_i(3)=1. The three physical occupancy types have exact multiplicities: (A) all three at seat i, C(s_i,3); (B) a pair at i, a singleton at j≠i, C(s_i,2)·s_j; (C) one at each of i,j,k, s_i·s_j·s_k. In (B) exactly one claim occurs if and only if x_i(2) XOR x_j(1)=1. In (C) exactly one occurs if and only if x_i(1)+x_j(1)+x_k(1)=1. For any choice of all singleton bits x_i(1), each double-holder bit x_i(2) is independently optimized by comparing its two weighted sums over j. Enumerating all 2^players singleton-bit patterns and taking each double-holder best response proves a global maximum within the deterministic count-only family. Any *independent randomized* count-only strategies also have a multiaffine objective, and therefore a deterministic vertex achieves their global maximum. Exhaustive independent C(30,3)=4,060 marked-position enumeration verifies exact totals.

This theorem is **not** a solution to the full game. Multiplicity knowledge can help leader election but cannot guarantee future useful cards survive. Strong H183 first-round singleton gains rarely translated into extra physically feasible openings, and H182 showed that physical-feasibility gains may not translate into actual wins. Therefore test the effect on the original 4/5/6 one-card STANDARD simulator before celebrating.

## Frozen experiment and unorthodox ledger

Five precommitted legal opening policies: **count_first**, **count_first_certificate**, **count_rotate**, **count_rotate_certificate**, and **duplicate_only** (alter just the champion's initial move when a player privately holds two or more ones). All decisions depend only on own hand, seat and public attributed history. Rotation changes charter seats after rank-one stalls; public last-copy certificate compels a surviving one when two have been publicly spent. For collateral spend the own duplicated non-one rank if possible, otherwise highest non-one; after the 6/4/3-round cutoff use safe own-hand minimum rather than an incompatible old Bayesian posterior. No hidden-hand oracle enters player decisions.

Frozen two independently seeded 1,000-deal original physical STANDARD cohorts per count: FOUR 1001400000 and 1001410000; FIVE 1001500000 and 1001510000; SIX 1001600000 and 1001610000. **Note:** SIX 1001600000 was already reserved for H184 actual-win development, so instead use **1001700000 and 1001710000 for SIX** and **1001400000/1001410000, 1001500000/1001510000** for FOUR/FIVE, all disjoint from earlier same-variant experiments. Every count gets 2,000 fresh paired physical opening opportunities, 6,000 total. Source-game replay and independent combinatorial tests required. Feasibility is omniscient *offline only*. If favorable, construct a correctly conditioned Bayesian complete-game policy on new untouched seeds; do not reuse previous terminal posteriors or claim actual wins. No THREE work.

**Unorthodox hypothesis:** the player who privately holds *more* identical scarce cards is an especially valuable speaker, despite having apparently lower marginal scarcity per copy. A designated oligopoly plus self-evident near-monopoly certificates might outperform uniform rules, but the impact on the ten-rank succession objective is unknown.
