# H209 completed: deliberate one-bit public messages almost solve rank-one detection, but consume winning cards

**Completed 2026-12-06.** [Frozen source-first protocol](H209_ACTIVE_PARITY_SIGNAL_PROTOCOL.md), [original physical one-card implementation](h209_active_parity_signal_standard.py), [passing seven-job rerun](https://github.com/udeudeude/solving-count-to-10/actions/runs/47748876839). FOUR/FIVE/SIX each used TWO distinct 20,000-deal original-game classification cohorts plus TWO separate 1,000-deal physical and actual-naive-game cohorts. No THREE computation. Only a player's own hand and publicly attributed cards are used to make decisions.

## Major information-theory finding: players can transmit their own possession bit through the *rank parity* of an unwanted card

An outside-charter seat with exactly one 1 intentionally chooses an **even** non-one discard and a rank-one-empty seat chooses an **odd** one, or vice versa in a separate preregistered opposite-bit alphabet. First-round rank-one claimants remain exactly identical to the certified H186/H202 claimant charter; this is a *public side channel* rather than a new claim schedule. Within the intended parity prefer an own duplicate, then higher rank. Physical parity availability sometimes prevents truthful expression, so it is a **highly reliable probabilistic signal, NOT a proof**.

In a first-round no-claim state, exactly three outside-charter seats have one 1 and (for FIVE/SIX) one lacks a 1. Selecting the lowest-index public seat signaling *holder* instead of H202's fixed next seat has the following blind-seed success:

| STANDARD variant | First-round no-claim deals / 40,000 | Fixed second-round claimant correct | Active even-holder correct | Active odd-holder correct |
| --- | ---: | ---: | ---: | ---: |
| FOUR | 3,930 | 3,930 (100%) | 3,930 (100%) | 3,930 (100%) |
| FIVE | 8,589 | 6,454 (**75.14%**) | 8,556 (**99.62%**) | **8,576 (99.85%)** |
| SIX | 4,982 | 3,755 (**75.37%**) | 4,941 (**99.18%**) | **4,968 (99.72%)** |

All eight FIVE/SIX claimant comparisons against fixed H202 had highly decisive paired counts and extremely small exact probabilities. First-round claim set was checked equal on **all 120,000 new physical validation deals**, not merely on no-claim cases. The same first-round singleton probability therefore remains exactly H186's certified one within this protocol.

### Crucial distinction: predicting the missing player

The unique public opposite-parity label **when one exists** identified the true missing player with the following **correct / issued** rates: FIVE even **8,212/8,226 (99.83%)**, FIVE odd **7,636/7,649 (99.83%)**, SIX even **4,422/4,457 (99.21%)**, SIX odd **3,859/3,885 (99.33%)**. These are not full coverage of all no-claim positions. For example, SIX even had 4,457 such labels among 4,982 zero-claim deals.

There are honest false labels: e.g. FIVE seed **1250502527**, SIX **1250600824** for even; further independent errors occur in the B cohorts. The skeptical test now constructs complete, physically legal adversarial FIVE/SIX deals (all three copies of every number accounted for) in which an empty seat is forced to display a holder's parity and the sole opposite-parity seat actually holds a 1. The first draft test incorrectly demanded a rare error in only 1,000 samples; the **source policy, experimental seeds and results did not change**, only that brittle probabilistic test was replaced by the much stronger deterministic counterexample. All seven rerun jobs and nine skeptical tests pass.

## Counterintuitive negative: almost perfect information **does not** imply more achievable victories

The deliberate signaling changes nearly every first-round public collateral (98-99%). This sacrifices physical cards that may be crucial later. A full original game is played through the final turn, and a separate **OFFLINE omniscient** two-round auditor upper-bounds games still physically salvageable after the opening. Do not confuse this auditor with a legal live player's information.

| Variant, 2,000 NEW paired deals | H202 fixed opening physically winnable | H209 even physically winnable | H209 odd physically winnable |
| --- | ---: | ---: | ---: |
| FOUR | **1,552 (77.60%)** | 1,280 (64.00%) | 1,304 (65.20%) |
| FIVE | **1,311 (65.55%)** | 1,159 (57.95%) | 1,215 (60.75%) |
| SIX | **892 (44.60%)** | 854 (42.70%) | 873 (43.65%) |

**Independent exact pooled paired tests for physical feasibility vs H202**: FOUR even 206 rescues/478 regressions p≈8.24e-26; FOUR odd 215/463 p≈8.39e-22. FIVE even 297/449 p≈2.91e-8, FIVE odd 320/416 p≈0.000454. SIX even 370/408 p≈0.185, SIX odd 366/385 p≈0.511. Thus the physical *harm* is strongly supported for FOUR and FIVE; SIX's small numerical decrease remains inconclusive.

**Actual complete original-game wins using ONLY each opening's naive fallback** over the same 2,000 paired deals: FOUR H202 **1,483**, parity-even **1,157**, parity-odd **1,170**; FIVE H202 **441**, even **366**, odd **380**; SIX H202 **153**, even **106**, odd **118**. All six sampled differences are negative. These are legitimate decentralized legal complete-game outcomes but do **NOT** evaluate a compatible Bayesian terminal, nor compare the variants with existing H189/H188/H196 champions. In SIX naive even 76 paired rescues /123 losses (p≈0.00106), naive odd 87/122 (p≈0.0185). A change in early information requires refitting the final-round posterior to the changed opening before judging ultimate strategy quality.

**Rescue/loss physical witnesses:** FOUR even rescue 1252400008, loss 1252400000; FIVE even rescue1252500003, loss1252500002; SIX even rescue1252600003, loss1252600002. These seeds reproduce from public code and `game.deal`. No hidden opponent hands in policy.

## Hypothesis ledger outcome

- H209-A active parity greatly improves identification of rank-one holders and single missing seat: **strongly verified empirically**, with near-perfect but fallible labels.
- H209-B communication physically consumes needed ranks: **verified harmful in paired FOUR/FIVE feasibility; SIX effect weak/inconclusive**.
- H209-C bit orientation changes card resource damage: **observed difference**, not proof of a globally preferable encoding.
- H209-D missing desired parity defeats certainty: **proved by adversarial complete physical counterexample**.
- H209-E FOUR cannot benefit from absence information and loses feasible openings: **supported and numerically decisive**.

### What this changes

The strongest surprising result is that the bottleneck is **not necessarily the inability to communicate private information**. The rules permit highly reliable one-bit communication through attributed public cards, but **those messages irreversibly spend the very resources the team needs to count to ten**. Better signals must minimize *opportunity cost*, and ideally encode something useful well after the current 1 has been resolved.

The next pre-registered [H210 coherent SIX terminal](H210_COHERENT_PARITY_SIX_PROTOCOL.md) correctly conditions on the entire new early signaling policy and will determine if its large informational gain can survive into *actual late-game victories*. Do not infer any H210 outcomes before checking those jobs. Champions unchanged FOUR H189, FIVE H188, SIX H196; fourteen independently confirmed historical real-victory promotions.
