# H625 verified: most SIX champion defeats are outside the H623 cheap-swap intervention class

December 13, 2026. [Frozen mathematical proposition](H625_FROZEN_FIRST_DIVERGENCE_CEILING.md) · [reproducible source](h625_first_divergence_ceiling.py) · [9 passing independent source tests and original-card replay](https://github.com/udeudeude/solving-count-to-10/actions/runs/49092398142) · [all literal per-count results](H625_CAPTURED_VERIFIED_FIRST_DIVERGENCE.json).

## Exact first-divergence theorem

Suppose Q is a deterministic original STANDARD strategy that, **until the first differing public action**, exactly follows the qualified champion P except that it may substitute a different *already obsolete* rank at an H623-eligible original champion site: before CAP[n]-2, target>=3, incumbent action obsolete, and own residual hand holds >=2 distinct obsolete ranks. After the first change Q may pursue any legal continuation. A narrower class additionally requires the sender's own hand to hold the current target rank. These are strictly defined **intervention classes**, not all conceivable protocols.

If the P trace on a particular original deal has no eligible first-change site, Q's trace is forced to equal P's trace on that deal. Induct on rounds: same public past and residual private hands imply same incumbent action; no legal first divergence can occur; therefore the simultaneous next row and next public target remain identical. Thus the maximum possible number of rescues on those original deals is bounded by the number of P losses containing at least one candidate site. This proof is exact, and *even allows magically optimal continuation after a permitted first divergence*, so it is intentionally generous.

| STANDARD | Champion actual wins | Champion defeats | All-obsolete candidate defeats (upper bound on rescues) | Target-certified candidate defeats (narrower upper bound) |
|---|---:|---:|---:|---:|
| FOUR H384 | 239/300 | 61 | **37/61** | **14/61** |
| FIVE H398 | 166/300 | 134 | **53/134** | **11/134** |
| SIX H196 | 66/300 | 234 | **52/234** | **14/234** |

Consequently the **best-case mathematical ceilings on this exact 300-deal sample**, if all candidate defeats could miraculously be rescued with no regressions, are FOUR 276/300 (target-certified 253/300), FIVE 219/300 (177/300), SIX **118/300 (80/300)**. **These are NOT achieved victories, population bounds, game-feasibility proofs or qualified policy outcomes.** They apply only to a first-divergence overlay on H623's existing baseline path. Entirely different early actions, a redesigned champion or more costly signals are outside the theorem.

The remaining champion defeats are unchangeable by *any* strategy in the class: FOUR 24/61, FIVE **81/134**, SIX **182/234**; for target-certified overlays FOUR47, FIVE123, SIX **220 of 234 defeats** lack a qualifying first-change opportunity.

Original physical reproducibility: the auditor independently decoded H623's six exact 150-deal winner/site/certificate bitstreams, cross-checked all block totals, and replayed seed 20627000000 (FOUR), 20628000000 (FIVE), and 20629000000 (SIX). Each selected defeat has no permitted original champion site, and champion versus legal pre-divergence wrapper yielded **exactly identical complete public traces**, including the required seven/six/five rounds. All 9 source/engine skeptical checks PASSED.

**Research judgment:** Cheap passive obsolete signaling is not the dominant place to search for improvements in SIX under H196's current opening. This is a scoped negative result that helps allocate work, not a universal prohibition on signaling. H243's prior signal-bipartiteness theorem and H250's earlier rank-neutral theorem are acknowledged; H625's contribution is a new exact **first-divergence strategy-class bound** based on the independently frozen H623 original cohort. Need early policies that create or access new information opportunities, followed by genuinely changed-policy posterior and full-game prospective validation. No championship holdouts consumed, three-player two-card variant secondary, historical December 2–8 pilot unchanged.
