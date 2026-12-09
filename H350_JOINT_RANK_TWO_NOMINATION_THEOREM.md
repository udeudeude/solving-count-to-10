# H350: exact joint rank-one/rank-two first-round nomination paradox

**Mathematical result, 9 December 2026, before H351 games.** [Executable exact original-deck calculation](h350_joint_nominee_geometry.py) · [independent skeptical tests](test_h350_joint_nominee_geometry.py). This is an **opening-only** result, not a complete-game win claim.

## A genuinely counterintuitive reversal across FOUR, FIVE, SIX

Preagree a **single rank-1 singleton nominee**, seat 0. Privately holding >=2 copies also authorizes playing 1. Every seat that does not claim 1 then plays rank 2 if it privately holds >=2 copies or is an appointed rank-2 singleton nominee. All other seats fill with a safe rank >=3. We measure whether exactly one 1 and exactly one 2 appear **simultaneously** on the first reveal. If so, the count advances through rank 2. This is the two-rank subsystem of H348's \`promote2\`, with varying rank-2 public permissions, **not** H348 conserve, and assumes a permitted non-1/non-2 filler exists when needed.

Every physical position assignment of three 1s and three 2s in the original **30 physical slots** has equal probability. The exactly weighted sample space has \`C(30,3) C(27,3)=11,875,500\` placements, including the genuine uneven FOUR (8,8,7,7) and equal FIVE/SIX hands. Enumerate seat occupancies \`a_i,b_i\` with \`sum a=sum b=3\` and weight \`product C(K_i,a_i) C(K_i-a_i,b_i)\`. This is exact, not Monte Carlo. A **separate [C++17 direct physical-slot enumerator](h350_independent_slot_census.cpp)** iterates all 11,875,500 actual 30-card rank placements without importing any Python formula, reproducing EVERY stated one-versus-two-nominee joint-count and duplicate-rank2 count in FOUR/FIVE/SIX; the [independent source-verification workflow](.github/workflows/h350-joint-rank-two-theorem.yml) compiles and runs both implementations. Each play depends only on its own rank multiplicities and preagreed public nominees, not hidden opponent cards.

| Original player count | Best ONE rank-2 nominee: both uniquely played | Best TWO rank-2 nominees: both uniquely played | Change with second nominee |
|---|---:|---:|---:|
| FOUR | 6,285,300 / 11,875,500 = **52.9266%** | 6,145,300 = **51.7477%** | **-1.1789 points** |
| FIVE | 5,353,640 = **45.0814%** | 5,346,440 = **45.0208%** | **-0.0606 points** |
| SIX | 4,449,000 = **37.4637%** | 4,644,750 = **39.1120%** | **+1.6484 points** |

For FOUR, optimum one rank-2 nominee is seat 1 (another eight-card seat); optimum two include seats 0 and 1. For FIVE, any nominee except seat 0 is optimal in the one-nominee class; optimal pairs include seat 0. For SIX, any single rank-2 nominee other than seat 0 is optimal; optimal pairs exclude seat 0. The paradox: adding an authorized rank-2 *claimant* can LOWER the probability of exactly one 2, especially when early rank1 claims already compete for seat 0's single move. These are maximizations within the nominated-certificate class, not over all possible strategies.

## SIX risk frontier: 1.65-point early-progress cost buys 16.48-point collision reduction

With rank1 nominee seat 0 and rank2 nominee **seat 1 only** (new sparse chart), double expenditure of 2 happens on **637,000/11,875,500 = 5.3640%** of initial original physical allocations. The H348 rank2 nominees seats 1 and 4 cause **2,594,500/11,875,500 = 21.8475%** of placements to play 2 twice. Switching to the sparse chart therefore reduces rank2 doubles by **16.4835 percentage points**, but decreases immediate unique-1-and-2 progress by **1.6484 points**. Both variants have identical rank1 unique rate (7,488,000/11,875,500) and **zero rank2 triple plays** under the same restricted certificate.

This does **not** prove that fewer rank2 collisions improve whole-game play; duplicate expenditure may itself transmit useful information. The tradeoff is substantial enough for a genuine paired full-game experiment with changed Bayesian inference.

## Covering-design feasibility cross-check

Retaining unconditional safe legal first moves while protecting ranks requires sufficient per-seat public permissions, as in [H349](H349_UNIVERSAL_RANK_SAFETY_COVERING_THEOREM.md). With **one nominee for each rank 1 and 2**, at most \`2+2(R-2)\` total permissions exist for protected ranks \`1..R\`.

* FOUR can **still protect all ten ranks**: remove seat 0 from H316's second list; every 8-card seat has >=3 permissions and every 7-card seat >=4.
* FIVE can **no longer protect eight ranks** within this certificate class: needs 15 permissions but at most 14. Protecting seven ranks is constructively feasible; for example \`(0),(1),(2,3),(4,0),(1,2),(3,4),(0,1)\` gives every seat at least two of seven permissions.
* SIX can **still protect ranks 1..5**: \`(0),(1),(2,5),(3,0),(4,1)\` covers every physical five-card hand, while protecting a sixth rank is prohibited by H349's stronger incidence obstruction.

These are structural feasibility guarantees, not good play guarantees.

**Independent direct C++ check (all variants):** FOUR one-vs-two joint counts **6,285,300 / 6,145,300**, rank2 double counts **976,864 / 2,255,456**; FIVE **5,353,640 / 5,346,440**, doubles **831,600 / 2,226,960**; SIX **4,449,000 / 4,644,750**, doubles **637,000 / 2,594,500**. All denominators are **11,875,500**. Independent direct slot enumeration passed locally; repository Actions verification remains separate and pending until independently completed.

## Proposed decisive falsifier, prospective H351

Use the constructive **SIX sparse rank-2 chart** while retaining H348's rank1 election, active rank2 promotion, later reference and **new independently reconditioned original 30-card Bayesian fourth-round prior**. Compare on frozen fresh original physical paired six-player complete games to H196, H317 and H348 promote2; record paired end-to-end victories, first-rank/second-rank collisions, first chain, posterior support and loss witnesses. [Pre-registered H351](H351_FROZEN_SPARSE_RANK_TWO_SIX.md). Unless H351 improves **both independent blocks** and passes a preagreed exact paired promotion gate, do not spend untouched championship holdouts.

**Limits:** The 11,875,500 slot-count result is exact for the first-turn rank1/rank2 claiming subsystem. It assumes a non-target certified filler is supplied, and thus is not an exact score for arbitrary full-hand policies that choose a different filler. Never treat it as a team-win percentage. FOUR's seven-round cap and unused eighth cards are irrelevant to this one-reveal census but mandatory for any actual whole-game comparison.
