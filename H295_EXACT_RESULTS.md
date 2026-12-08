# H295: exact coarsened-posterior rank1/rank2 second-turn audit

**2026-12-08, original STANDARD FOUR/FIVE/SIX.** These are *exact local
conditional probabilities of a chosen second-turn target claim*, **NOT whole-game
victories**. The H295 original-game trials were frozen independently in
[H295_FROZEN_PUBLIC_REPAIR.md](H295_FROZEN_PUBLIC_REPAIR.md) before inspecting
any resulting wins.

The independently reimplemented integer enumeration (separate local code for
H292 coordinate ascent and each world's claimant score) confirms that the
actual frozen H292 tables have 6,458,564 / 5,397,020 / 4,960,100
joint-first-rank success masses for FOUR/FIVE/SIX out of 11,875,500 original
rank1/rank2 slot placements. Rank1/2 projected first actions are *observed*,
not opponent hands. Of all source placements, the first turn leaves the next
target equal to 1 or 2 in the following exact mass:

| Count | Stalled projected transcripts | Stalled original-placement mass | Conditional unique target in round 2, H295 | Static public seat0/seat1 nominee | Private monopoly only |
|---|---:|---:|---:|---:|---:|
| FOUR | 29 | 5,416,936 | **5,381,656 (99.349%)** | 2,191,672 (40.460%) | 2,089,192 (38.568%) |
| FIVE | 79 | 6,478,480 | **5,902,120 (91.103%)** | 5,496,760 (84.846%) | 3,791,440 (58.524%) |
| SIX | 127 | 6,915,400 | **5,545,725 (80.194%)** | 3,179,800 (45.981%) | 2,976,900 (43.047%) |

The static comparison publicly appoints seat 0 for target1, seat 1 for target2,
plus **the same private all-remaining-copy exception**; it is NOT champion
H262/H216/H196 nor H186 and is NOT an actual-game control. Exact local
collision mass is **zero** for H295, static and certificate-only in this audit,
because each appoints at most one seat and private certificates never conflict
with another real holder. All mass is integer weighted under uniform original
deals. Original HIGHER-RANK physical actions are ignored in this coarsened
posterior; this is exact for the deliberately less informative observation
alone, not for the whole public transcript.

**New structural observation:** among 29, 79, 127 possible eligible projected
transcripts in FOUR/FIVE/SIX, the exhaustive penalized posterior optimum selected
exactly one public seat in 12, 18, 22 cases and zero in 17, 61, 105 cases,
respectively. No optimum needs two public claimants in this frozen H292
conditional population with penalty 2. A zero-owner decision relies exclusively
on the all-remaining private numerical monopoly certificate.

**Mathematical explanation:** For exactly two surviving target copies, a
same-hand owner knows its monopoly and claims uniquely regardless of public
nomination. If split into two distinct seats, selecting precisely one of the
two seats yields a unique target; selecting both causes collision. Therefore
under an arbitrary conditioned world distribution, the nominated-set objective
has the weighted cut term plus the collision penalty on selected internal
edges. For ONE surviving copy the certificate guarantees unique claim. This
is a local counting identity, not a guarantee that target cards survive in
every deal, that future ranks survive, or that complete games succeed.

**Independent checks:** The source script
[h295_exact_audit.py](h295_exact_audit.py) reaggregates the exact original
placement masses and asserts all count-specific integers. The separate
local enumerator reconstructed the H292 deterministic table search from
scratch before computing these figures. [Skeptical action tests](https://github.com/udeudeude/solving-count-to-10/actions/runs/48164148941)
also test exact posterior partitioning, all candidate public seat subsets for
selected observations, one-card physical replay, private certificates, and
unequal FOUR sizes.

**Do not interpret 99% as 99% winning:** Even a unique low-target play can
fatally exhaust ranks 3..10. H292's earlier experiments proved that local
target success can be maximized while complete victories deteriorate. Inspect
full physical H295 game comparisons before changing any champions.
