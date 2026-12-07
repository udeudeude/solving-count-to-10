# H231 completed: distance gating does not rescue true SIX wins (7 December 2026)

**Preregistered** [protocol](H231_FROZEN_DISTANCE_GUARD_PROTOCOL.md); [source](h231_distance_guard_standard.py); [all nine GitHub jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47853098258). Read *actual job logs*, not only workflow status. Before inspecting results, three distance-gate arms D=2,3,4 and disjoint independently seeded physical and true-win cohorts were frozen. One original shuffled 30-card physical deal per seed; same deal for all compared policies, one attributable card per active seat each round, no real other-player hands in live policies. Four-player unequal hands 8/8/7/7. Three-player mode not run.

## SIX actual complete-game victories (primary criterion)

| H231 strategy | SIX cohort A, n400 | SIX cohort B, n400 | pooled n800 | rescues / regressions versus H196 | two-sided exact paired p |
|---|---:|---:|---:|---:|---:|
| H196 incumbent | 92 | 98 | **190 (23.75%)** | — | — |
| D=2 | 88 | 88 | 176 (22.00%) | 38 / 52 | .170242395 |
| D=3 | 92 | 89 | 181 (22.625%) | 30 / 39 | .335557618 |
| D=4 | 88 | 87 | 175 (21.875%) | 16 / 31 | .039986057 |

**No arm meets even the prerequisite of a strictly positive sign in BOTH original-deal cohorts**; none meets frozen multiplicity-corrected p<.003333. D=4 pooled p=.040 *against*, not favorable, and not multiplicity-significant. All three are negative in cohort B, none positive in cohort A. No confirmation or promotion. The exact original-physical-deal posterior is conditioned on the corresponding changed opening; the over-cap/zero-world fallback is H126. Source independently replays all 3,200 live traces.

SIX changed opening across cohorts: D2 90+100=190/800, D3 62+60=122/800, D4 48+44=92/800; these are intervention frequencies, not evidence of benefit. Original-seed regression/rescue examples D2 1631600005 /1631600018, and 1632600011 /1632600012; D4 regression 1632600011 and rescue 1632600032.

## Independently seeded cross-count *physical ceiling* (not actual victories)

Two n500 original-deal cohorts per player count. At fourth/fifth-round oracle, *only retrospective*, exact omniscient final-two-round viability is measured after legal private opening policy choices. The oracle never makes live decisions.

| Count | incumbent | D2 | D3 | D4 |
|---|---:|---:|---:|---:|
| FOUR H220 | **820/1000** | 683/1000 | 762/1000 | 785/1000 |
| FIVE H216 | **674/1000** | 673/1000 | 673/1000 | 665/1000 |
| SIX H196 | 415/1000 | **431/1000** | 424/1000 | 423/1000 |

Pooled matched exact physical-feasibility discordances and probabilities:

| Count | gate | rescues/losses | change in percentage points | exact two-sided p |
|---|---|---|---:|---:|
| FOUR | D2 | 24/161 | -13.7 | 4.18e-26 |
| FOUR | D3 | 22/80 | -5.8 | 6.42e-9 |
| FOUR | D4 | 10/45 | -3.5 | 2.06e-6 |
| FIVE | D2 | 48/49 | -0.1 | 1.000 |
| FIVE | D3 | 35/36 | -0.1 | 1.000 |
| FIVE | D4 | 19/28 | -0.9 | .24296 |
| SIX | D2 | 28/12 | +1.6 | .01659 |
| SIX | D3 | 15/6 | +0.9 | .07835 |
| SIX | D4 | 12/4 | +0.8 | .07681 |

SIX D2 physical +1.6pp is unadjusted p=.0166: **does not pass the 18-contrast multiplicity-aware threshold**, and is specifically **not** a complete-game winning improvement. FOUR is strikingly harmed even at D4; no cross-count adaptation is justified. FIVE near neutral on ceiling but no true-win test.

## Falsification and next action

H231 falsifies the straightforward idea that removing protection of near-frontier cards solves H230's SIX regression. It does **not** prove resource conservation cannot help through another opening/ending codebook. It reinforces the difference between physical opportunity and private-information coordination; it does not prove the specific loss mechanism.

No champion change: **FOUR H220 / FIVE H216 / SIX H196** (sixteen historically independent actual-win promotions). Next high-value experiment: FIVE H216 contingent codebook is optimized by unilateral best responses; seek **strictly jointly improving pairs of seat-and-own-pair contingent decisions**, akin to escaping a coordination-game local optimum, with exact original-deal weights, no opponent-hand leak, a frozen implementation, and independent matched actual-win testing. SIX's cap and extinction remain separate avenues. Avoid repeated opening-conservation variations without new mechanism. Judge seven-day pilot by confirmed real gains and decisive falsifiers, not passing-job count.

**Reproduction:** `python h231_distance_guard_standard.py screen <seed> 500 --players <4|5|6>` and `python h231_distance_guard_standard.py six <seed> 400`, where all approved starts are in the frozen protocol and source. [GitHub job logs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47853098258) preserve all individual experimental outputs and seed witnesses.
