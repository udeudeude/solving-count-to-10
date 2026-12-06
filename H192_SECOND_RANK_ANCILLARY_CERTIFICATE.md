# H192: Does a private rank-two signal help coordinate rank-one claimants?

**Scope:** original 30-card physical-deal STANDARD variants (FOUR 8/8/7/7, FIVE 6 each, SIX 5 each). Exactly one card per active player, no after-deal communication. This experiment concerns **the first round's rank-one singleton probability**, NOT complete-game victory. It extends the H186 private numerical-multiplicity charter.

## Counterintuitive hypothesis

A player's privately held number of rank-two cards might serve either as (1) information about opponents' distribution of rank ones, or (2) a *correlated private coordination signal* even when it conveys no predictive information. Distinguishing the two is essential: all physical card counts are dependent because cards are dealt without replacement.

## Proven exact information result

Let seat `i` have capacity `s_i` and `c_i` rank-one cards. Let `C=(c_0,...,c_{n-1})` denote the global rank-one ownership topology. There are `27` non-one slots after assigning the three rank ones. The number of ways to put `d` of the three rank-two cards in seat `i` is

`binom(s_i-c_i,d) * binom(27-(s_i-c_i), 3-d)`.

Therefore **P(own rank-two count=d | C)** depends on the topology **only through one's own rank-one multiplicity `c_i`**. For an independently randomized physical 30-card deal, learning one's own count of twos gives zero information about *which other players* possess the remaining ones, conditional on one's own ones count. This is an exact sufficiency statement, not a simulation. It does NOT show that correlated rank-two-based decisions cannot help overall group coordination.

The source independently verifies the identity for every rank-one occupancy vector and rank-two count, using integer combinatorial weights. Original-game `deal` checks verify hand capacities, 30 physical cards and three copies per rank.

## Exhaustive H186-local stability experiment

For each rank-one occupancy vector `c` and rank-two occupancy vector `d`, enumerate integer weight
`product_i binom(s_i,c_i) binom(s_i-c_i,d_i)`. The total is `binom(30,3)*binom(27,3)=11,875,500`. Baseline H186's count-only charter: all holders of 2+ ones claim; a one-copy holder claims at designated seat 0 (FOUR/FIVE), or seats 0 and 1 (SIX). Every alternative is **legal in the live game**, using only one's own rank counts and seat. Holding no ones never claims.

This exact enumeration exhausts **every single entry flip and every pair of entry flips** in the table of 1- or 2-copy holders indexed by their count of twos: 32/40/48 entries for FOUR/FIVE/SIX. It is a local-neighborhood certificate, NOT a globally optimal charter over all 2^(8n) tables.

| Variant | H186 singletons / 11,875,500 | Exact one-entry improvements | Exact two-entry improvements | Best one-entry change | Best two-entry change |
| --- | ---: | ---: | ---: | ---: | ---: |
| FOUR | 9,090,900 (76.5517%) | 0 / 32 | 0 / 496 | −1,470 | −2,940 |
| FIVE | 8,295,300 (69.8522%) | 0 / 40 | 0 / 780 | −720 | −1,440 |
| SIX | 7,488,000 (63.0542%) | 0 / 48 | 0 / 1,128 | 0 | 0 |


### Stronger exact unilateral theorem

Because the other seats' baseline decisions ignore rank two, changing one
seat's action for one particular (own-ones, own-twos) combination affects a
disjoint set of physical deals from changes for any other combination at
that same seat. Thus the single-entry nonpositive gains *add*. To verify
this independently of the separability argument, the code also exhausts
**all 256 contingent rank-two count action tables per seat**, keeping the
other seats on H186. Across FOUR/FIVE/SIX, respectively, that is
**1,024 / 1,280 / 1,536 exact unilateral policies**, with **zero improvements**.
There are 4 / 5 / 36 equally good policies respectively, counting unchanged
baselines. Rank-one count 3 must always claim and is pointwise dominant.
This is a complete unilateral best-response certificate at the H186
restricted benchmark, NOT a global multi-seat optimality proof.

SIX has eight neutral single-entry switches, because choosing only one of its two designated one-copy claimants preserves the same restricted optimum. Neither positive local deviation nor beneficial two-entry coordinated change exists. Changes of three or more entries are *not excluded*. This is mathematical evidence *against* a simple rank-two count tie-breaker as the next improvement, not a claim that all use of rank two is valueless.

Reproduce with `python h192_ancillary_rank2_standard.py` and `python -m unittest -v test_h192_ancillary_rank2_standard`. Full benchmark remains the actual decentralized win rate of promoted H189 FOUR / H188 FIVE / H126 SIX; this work does not affect champions.

## Unorthodox hypotheses ledger

- **H192-A (falsified):** Own rank-two count helps predict which other seats hold rank ones conditional on own count of ones. Exact ancillary theorem proves no such information.
- **H192-B (locally falsified):** One or two charter contingency changes exploiting correlated rank-two cards can beat the H186 restricted first-round singleton success. Exhaustive finite enumeration yields no improving deviations for all three primary counts.
- **H192-C (open):** More extensive coordinated contingency changes, or rank-two signal integration into later-round correctly conditioned Bayesian decisions, can help *actual wins*. Must be tested separately with entire-public-policy inference, source-replayed complete physical games and untouched seed holdouts.
- **H192-D (open, counterintuitive):** Use a public future-rank depletion *parity codebook* as a low-bandwidth shared commitment rather than maximizing first-round singleton ranks. It may decrease immediate progress while improving SIX's final conversion. Do not promote on physical feasibility alone.

**Research allocation:** 100% FOUR/FIVE/SIX STANDARD; no THREE computation. This certificate is independent of the new champion post-H191 test maintenance.
