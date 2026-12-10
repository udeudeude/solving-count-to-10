# H373 completed and independently verified: certificate-safe openings make SIX more salvageable but can catastrophically damage actual winning

**2026-12-10.** [Prospectively frozen before source outcomes](H373_FROZEN_PRIVATE_SAFE_FILLER_STANDARD.md) · [dedicated three-job workflow, skeptical tests and BOTH 300-original-game development cohorts PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48479921526) · [literal six original stdout records and independently decoded all original 300-game flags and paired tests](H373_VERIFIED_ORIGINAL_RECORDS.json) · [source implementation](h373_private_safe_filler_standard.py) · [skeptical source](test_h373_private_safe_filler_standard.py).

**Critical distinction:** Each trial is an actual legal, preagreed, private-own/public-only, physically dealt one-card game. However, the primary *physical opening feasibility* metric grants a **nonplayable full-information terminal oracle** the exact remaining hands. The second metric, **actual complete-game wins**, uses a deliberately weak, *fully coherent* `min(hand)` continuation after the opening cut, NOT the current qualified Bayesian champion. No changed-opening posterior is silently borrowed. All comparisons below are on 600 games for EACH of FOUR/FIVE/SIX (2 independently seeded blocks of 300 per player count), against that variant's own frozen original opening and the same weak continuation, not H262/H216/H196 full games. The last two columns have very different scientific meanings.

## Six separate 300-game original blocks, independently pooled

| Variant | Precommitted opening policy | Omniscient possible wins after cut / 600 | Actual wins with identical weak min-card continuation / 600 |
|---|---|---:|---:|
| FOUR (7 legal rounds) | Reference H189 opening | **458** | **404** |
| FOUR | Old obsolete last-copy guard | 460 | 355 |
| FOUR | Old nonlast-resource reroute | 432 | 315 |
| FOUR | NEW private-two-copy safe filler | 443 | 334 |
| FOUR | NEW target certificate plus safe filler | 443 | 334 |
| FOUR | NEW three-rank-ahead risk budget | **289** | **165** |
| FIVE (6 rounds) | Reference H188 opening | 393 | **136** |
| FIVE | Old obsolete guard | 393 | **136** |
| FIVE | Old resource reroute | 393 | **136** |
| FIVE | NEW safe filler | 393 | **136** |
| FIVE | NEW target certificate | 393 | **136** |
| FIVE | NEW near-target risk budget | **395** | 67 |
| SIX (5 rounds) | Reference H196 first three rows | 233 | **37** |
| SIX | Old obsolete last-copy guard | 245 | 34 |
| SIX | Old resource reroute | 268 | 34 |
| SIX | NEW private-two-copy safe filler | 248 | 30 |
| SIX | NEW target certificate plus safe filler | 248 | 30 |
| SIX | NEW near-target risk budget | **276** | **12** |

The **NEW SIX near-target guard** is the clearest paradox. It raises physical recoverability from **233/600 to 276/600** (+7.17 percentage points; 73 paired gains / 30 paired losses, exact two-sided p=0.00002718, approximate matched 95% interval +3.90 to +10.43). It lowers *actual complete-game victories under precisely the same weak endgame rule* from **37/600 to 12/600** (2 rescues / 27 regressions; -4.17 points, exact paired p=0.000001624, approximate interval -5.90 to -2.44). The physical lower bound of potential survival was improved, but the policy systematically generated hands where its own decentralized weak continuation couldn't finish.

FIVE's aggressive near-target embargo shows the same pathology, though physical feasibility did not improve materially (393 to395, paired 54/52, p=0.923), while genuine weak-ending wins fell **136 to67** (18 rescues/87 regressions; exact p=4.95×10^-12). FOUR's aggressive policy damages both metrics badly: physical 458 to289, actual 404 to165. So **the remedy does not transfer uniformly to 4-, 5-, 6-player seating geometries**.

SIX's gentler old resource reroute improves physical feasibility 233 to268, +5.83pp (64 rescues /29 regressions, exact p=0.000366), yet even that does not increase actual weak-end victories (37 versus34). It is a good physical opening candidate but not a qualified whole-game improvement.

### Negative result about the private numerical certificate

On EVERY one of the 1,800 original seeds (all 4/5/6 blocks), **`target_cert` and `cert_two` produced identical binary physical-feasibility outcomes and identical actual weak-game outcomes**. Their opening-change aggregate counts also coincide. This does not prove their entire detailed attributable traces are pointwise identical on all possible deals; the observed extra current-target double-copy certificate simply **established no incremental performance** in these trials. In FIVE, `cert_two` and `target_cert` matched the original reference on all 600 source games, reflecting how rarely the proposed public-two-last-copy with private-safe alternative activated in that opening family.

The private two-copy safety invariant itself is exact: two rank-s copies in own hand and at most one previously publicly exposed s make playing one s incapable of exhausting all three copies that very row. The tested *decision policy using that invariant*, by contrast, is **not automatically optimal**. It helps some local safety cases and costs tempo, information structure, or scheduling elsewhere.

### Checks, limitations and next work

Two distinct physical 300-game blocks per count, 30 original physical cards, source-engine simultaneous attributable moves, independent replay, FOUR's exact seven-full-row limit with two unplayed cards, other counts' six/five limits, and all weak actual wins being contained within the corresponding postcut perfect-information upper bound were checked. Independent JavaScript decoded every original binary result flag, verified source paired discordance and probabilities, and independently pooled all six blocks. All three H373 dedicated jobs PASSED. The broad legacy test suite has historical obsolete assertions about invalid four-player eighth rows; this does not overturn the passing targeted H373 tests.

**Most valuable new hypothesis:** A guard that raises resources surviving to the final two rounds can make those resources *harder to coordinate with the legitimate information available*. Instead of treating resource preservation and victory as the same objective, maximize the *joint distribution of physical survival AND publicly inferable terminal codebook quality*. The relevant next tests should use separately reconstructed original-deal-conditioned Bayesian team plans for the best public safeguards (especially SIX's resource reroute and a less intrusive near-target safeguard). The strongly damaging near-budget mode should not be promoted from optimistic physically feasible prefixes. FOUR needs to avoid broad defensive measures; FIVE needs a genuinely different double-copy collision-control design.

This experiment changes no current qualified champion: **FOUR H262, FIVE H216, SIX H196**. The three-player two-distinct-card variant was not studied; no untouched championship holdouts were used, and the dated December2–8 seven-day pilot evaluation is unchanged.
