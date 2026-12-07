# H202: an exact rank-one recovery theorem for FOUR, FIVE, SIX STANDARD

2026-12-06. The H186 optimal private-rank-one-multiplicity first-round charter provides more information than H183's fixed charter: **zero first-round rank-one claims proves** that the three copies reside at **three distinct seats outside the first-round charter**. It is therefore not wise to keep assigning two prospective rank-one claimants in SIX. A *single* new seat is the better next attempt.

Every rank uses three physical copies. The initial private-count charter is FOUR (seat 0), FIVE (seat 0), SIX (seats 0,1). Every player holding two or three rank-one copies claims; each charter seat with exactly one copy claims; other one-copy holders must discard a non-one. A public two-ones collision triggers a safe last-copy claim by its sole remaining holder next round.

**Exact independent 4,060-placement theorem**, rank-one success by first, second, and third round (not entire-game wins):

| Players | First-round success | H186 rotating success by round 2 | H202 singleton-recovery success by round 2 | By round 3, H202 |
|---|---:|---:|---:|---:|
| FOUR (8,8,7,7) | 3108/4060 | 4060/4060 | **4060/4060** | 4060/4060 |
| FIVE (6 each) | 2836/4060 | 3844/4060 | **3844/4060** | 4060/4060 |
| SIX (5 each) | 2560/4060 | 3810/4060 | **3935/4060** | 4060/4060 |

SIX's singleton recovery adds **125/4060 = 3.0788177 percentage points** to rank-one recovery by round two. It changes no first-round claim. It is the exact two-round optimum among second-round claimant subsets that are selected from the noncharter seats using *only rank-one multiplicity and the public count*, disregarding the informational content of non-one collateral ranks. Richer private/public collateral signaling could outperform it.

**Proof:** Enumerate the 4060 equiprobable triples of labeled physical positions for rank one. H186's claim counts in round one are FOUR (0:392, 1:3108, 2:560), FIVE (0:864, 1:2836, 2:360), SIX (0:500, 1:2560, 2:1000). If one claim appears, rank one succeeds immediately. If two appear, exactly one copy remains and a holder may safely claim next round; nobody else can claim. If zero appear, each of the three ones must have been held by a different *noncharter* seat; no ones have been spent. In FOUR, three noncharter seats all have one, so select seat 1 and rank one is guaranteed. In FIVE, three of seats 1–4 have one; choose seat 1 in round 2 (success 3/4), then seat 2 in round 3 if no claim (guaranteed). In SIX, three of seats 2–5 have one; choose seat 2 in round 2 (success 3/4), then seat 3 in round 3 if no claim (guaranteed). H186's rotating *pair* (seats 2 and 3) in SIX is uniquely successful in only half of those 500 no-claim placements: a pair can collide by having two of the three copies, causing the needless additional round. Hence H202 yields 375 rather than 250 recoveries in this case, an exact gain of 125. By round three all copies still have sufficient non-one collateral to avoid an uninvited rank-one claim; SIX starts with five cards per seat and only two previous rounds occurred.

The theorem does **not** establish better actual game victory rates, physical feasibility after the opening, or best complete-game strategy. To test that, [H202 legal adaptive charter](h202_zero_claim_rescue_standard.py) and [new physical-cohort workflow](.github/workflows/h202-zero-claim-rescue.yml) run two independently seeded full-deal opening-feasibility comparisons per player count. Omniscient feasibility evaluation is strictly offline; acting seats only see own cards and attributable public play. Any H202 altered SIX opening needs a **new conditioned Bayesian posterior** before a credible full-game challenge against H196. No hidden-hand leakage; no postdeal discussion; inactive unequal FOUR seats do not play.

**Unorthodox hypothesis H202-A:** fewer prospective volunteers after *no one* has volunteered causes faster guaranteed progress in an overloaded six-person group. **H202-B:** even if 125/4060 first-rank recoveries accelerate, future ranks may lose enough collateral to diminish physically winnable openings. **H202-C:** public non-one collateral is itself an information channel which could identify which noncharter seat is missing rank one, improving on 3/4 before any extra claim. Record evidence on all three; do not confuse rank-one theorem with a complete-game victory proof.

## Completed physical-deal tests, 2026-12-06

All four dedicated jobs succeeded [here](https://github.com/udeudeude/solving-count-to-10/actions/runs/47721822231), including 7 skeptical original-engine tests and the 4,060-placement enumerator for each primary count. Each player count used two **fresh disjoint 1,000-deal** blocks. These are offline full-game-opening feasibility tests, **not actual decentralized victories**:

| One-card STANDARD | Cohort seeds | H186 rotating feasible | H202 singleton feasible | H202 rank-one success by round 2 |
|---|---|---:|---:|---:|
| FOUR | 1131400000, 1131410000 | 1591 / 2000 | 1591 / 2000 | 2000 / 2000 |
| FIVE | 1131500000, 1131510000 | 1260 / 2000 | 1260 / 2000 | 1897 / 2000 |
| SIX | 1131600000, 1131610000 | **935 / 2000** | 922 / 2000 | **1944 / 2000** (rotating 1859) |

SIX A: feasible 461→453, 10 rescues/18 regressions, p=.18493; round-2 rank-one successes 931→970. SIX B: feasible 474→469, 11 rescues/16 regressions, p=.44207; rank-one 928→974. Pooled SIX physical feasibility **935→922**, 21 rescues versus 34 regressions, **exact paired p=0.1047894824**, a -0.65 percentage point difference. Both cohorts favored the old opener in physically feasible terminal positions, but this is NOT conclusive at a stringent statistical threshold. The new opener changed 197/2000 SIX public opening histories and no FOUR/FIVE openings. Example SIX physical rescue seeds 1131600121, 1131610027; lost-feasibility seeds 1131600020, 1131610041.

Thus a **proved increase in speed of reaching rank two** is not evidence for better progress toward reaching rank eleven. This rejects promotion by proxy on an isolated rank-one metric. The stronger rank-one position is not a bound on complete-game performance. No actual H202 policy championship promotion. H196 remains independently confirmed SIX champion; H189 FOUR and H188 FIVE unchanged.
