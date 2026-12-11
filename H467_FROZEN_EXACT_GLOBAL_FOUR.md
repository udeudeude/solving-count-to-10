# H467 frozen BEFORE results: exact global posterior optimization for FOUR STANDARD

**December 10, 2026. Primary four-/five-/six-player original-deck program; this specific experiment isolates a potentially unfinished FOUR subproblem.** Earlier H384 qualified FOUR via true independent championship holdouts and is not replaced automatically.

## Motivation and hypothesis

H384's seventh-row strategy performs a multistart *coordinate* optimization of each long-hand seat's action table, using a correct initial-deal-conditioned original 30-card likelihood. There is no guarantee that coordinate stationarity is a **global** maximum: simultaneous rescues can interfere, as earlier H426/H428 proved. H467 computes the exact global optimal **joint contingent team codebook** on the very same H384 posterior, with no additional information.

**Falsifier:** every tested six-round public prefix has exactly the same score as H384, or global score improves but the actual paired games have no reliable additional victories. Posterior-mass improvement is not the same thing as realized win improvement.

## Exact algorithm

There are six unplayed cards after six full FOUR rows (original hands 8/8/7/7). Two long seats hold two each, two short seats one each. H467 reconstructs seat-private possible remaining pairs by checking every candidate original initial hand against the **unchanged H384 opening policy** on each of the six complete, public, attributable rows. Each jointly compatible four-seat residual allocation is weighted by the exact same original initial-deal weight function used in H384. No real opponent hand is supplied to a live player.

Build a weighted two-person terminal reward table for every possible pair of private hand types. Let seat 1's binary contingent action table be fixed. Then seat 0's globally optimal binary table is obtainable **independently per seat-0 private pair**. Enumerate all seat-1 binary tables using Gray-code incremental updates, computing the exact optimal seat-0 response to each. There can be at most 15 distinct nonidentical two-card private hand types from six remaining cards, hence at most 2^15 = 32768 seat-1 tables per public prefix. No approximate or greedy search remains inside this last-round optimizer.

If (and only if) the fully enumerated global posterior score is **strictly greater** than the current H384 codebook score, play the new common chart. Otherwise reproduce H384 exactly. Both seats derive the same chart solely from public history, and each selects from its own remaining pair. Earlier six rounds are **bit-for-bit unchanged**. Original FOUR still stops after seven full four-seat rounds, leaving two cards unplayed.

**Proof claim:** conditional on every feasible exact H384 public posterior, H467 expected terminal victory probability cannot be lower than H384's, because its optimization includes H384's complete codebook as a feasible candidate. This is NOT a proof of per-original-deal winner nonregression or of improved overall winning rate in samples.

## Prespecified development and gates

Exactly two new disjoint ORIGINAL 30-card paired 300-deal FOUR development blocks, distinct from H384 and previous H450-H466 original seeds:

- A: 20407840000..20407840299.
- B: 20407841000..20407841299.

Compare the qualified H384 to H467 on each identical shuffled deal and random offset, independently replay every complete original physical game, archive per-seed literal winner bytes, exact discordant-pair probability, candidate changes, posterior-expectation gain and first rescue/regression. Pass advancement only with **strict net positive in BOTH 300-deal blocks**, pooled exact two-sided paired p < 0.0025, complete independent source-byte/tamper audits, and independent replication before consuming virgin 2x3000 championship holdouts.

The global solver itself must pass a wholly separate brute-force check on small synthetic binary pairwise games. This test is independent of the chess-like H384 coordinate solver and verifies global, not merely coordinate, optimality.

**Research allocation:** This run retains FOUR/FIVE/SIX one-card STANDARD as the primary research program. Exact late-team-codebook optimization for FIVE/SIX requires separately checking original opening-conditioning and early private deviation memory; do not transplant FOUR tables or falsely label this as a FIVE/SIX success. THREE two-distinct-card play is not an optimization objective here.

**Historical qualification:** H384 FOUR, H398 FIVE and H196 SIX remain champions unless a wholly new qualified result passes. No historical December 2-8 seven-day pilot re-scoring and no use of championship holdouts.
