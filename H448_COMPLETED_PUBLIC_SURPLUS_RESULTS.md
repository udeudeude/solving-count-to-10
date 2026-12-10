# H448 report: Public rank surplus predicts hidden flexibility and actual success differently

2026-12-10. **1,800 NEW original 30-card FOUR/FIVE/SIX champion games** in six independently frozen 300-deal cohorts. The actual original [H445 full seven-job source workflow PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48661774013), including independent original physical result replay on every complete game. The source winner/feasibility/public-target/public-surplus/secret-cut vectors are preserved literally in [H447_CAPTURED_H445_ORIGINAL_RECORDS.json](H447_CAPTURED_H445_ORIGINAL_RECORDS.json), with original six source job identifiers. The separate [H447 second-source original archive, tamper and independent 10,000-permutation audit](https://github.com/udeudeude/solving-count-to-10/actions/runs/48662734703) **PASSED**, including both primary preregistered outcomes; six further physical-mirror jobs were queued at this addendum and must be checked independently before claiming those reruns passed.

## 1. Prospectively frozen primary predictions

[H445 preregistered its directional tests, independent fresh seeds, conditional randomization within PUBLIC target, and Bonferroni 0.025 threshold](H445_FROZEN_PUBLIC_SURPLUS_VALIDATION.md) after seeing the H444 exploratory result but before viewing any of the H445 outcomes. Public surplus is

`S = sum_{v >= current_target} max(0, 2 - number_of_publicly_seen_copies(v))`.

Only public attributed rows and the publicly known next target enter S. Secret residual cards are used **after play** to label true feasibility and temporal cut multiplicity, never to select a legal action.

| Predeclared target-conditioned test (AUC 0.5 = no ordering) | H445 cohort 1 | H445 cohort 2 | Combined 600 within-target AUC | 10,000-label-permutation one-sided p |
|---|---:|---:|---:|---:|
| FOUR: larger S predicts **multiple** versus unique secretly feasible cuts | .65285 | .65923 | **.66163** (3,907 comparable pairs) | **.00009999** (0 exceedances in independently audited 10,000; add-one) |
| FIVE: larger S predicts **fewer champion victories** within secretly feasible endgames | .37969 | .44429 | **.41240** (3,419 comparable pairs) | **.009699** (96/10,000 exceedances in independently audited permutation; add-one) |

**Both prespecified primary tests satisfy the fixed directional + both-blocks + p<.025 criterion in the completed H447 independent archive and permutation audit.** This is an original physical-deal *observational* confirmation of two predictive associations, not a winning strategy or cause-and-effect proof. The independently written H447 source-byte, corruption and permutation checks have passed. Its physically replayed original-game matrix remains a separate verification step, with no claims about its result until each job concludes. P-value Monte Carlo uncertainty is material at the last few digits; the reported thresholds are not exact permutation enumeration.

## 2. Full six-cohort original-game outcomes

| Standard variant | Qualified champion actual wins / 600 | Oracle-physically-feasible late positions | Unique cuts | Multiple cuts | Actual victory versus public S, conditioning on PUBLIC target only |
|---|---:|---:|---:|---:|---:|
| FOUR H384 | **471** | 374 | 67 | 307 | **AUC .39932**, 4,852 pairs |
| FIVE H398 | **329** | 370 | 149 | 221 | **AUC .38687**, 7,721 pairs |
| SIX H196 | **135** | 233 | 56 | 177 | **AUC .39402**, 4,161 pairs |

These original-prefix physical-oracle ceilings also quantify the remaining coordination problem: adding the already completed early victories to the still-feasible late positions gives **FOUR 537/600**, **FIVE 409/600**, and **SIX 240/600** physical winning possibilities with each champion's observed opening fixed. Compared with actual 471, 329 and 135 victories, respectively **66, 80 and 105 otherwise physically salvageable losses** remain. These aftergame omniscient ceilings are not new playable strategies or absolute global optimum bounds.

The last column is **unconditioned on the unavailable physical-feasibility label**: it uses all positions that actually reach the final two rounds and compares publicly observable S with actual later victory, stratified by public current target. In all three variants, more publicly counted necessary-rank redundancy is associated with *worse* champion conversion rather than better. This last finding is **secondary exploratory analysis**, not one of H445's two preregistered significance tests; no p threshold is claimed.

Additional held-out H445 secondary discrimination, each within public current target:

| STANDARD | S predicts actual late feasibility | S predicts multiple rather than unique cut, among feasible | S predicts actual win, among feasible |
|---|---:|---:|---:|
| FOUR | .64791 | **.66163** | .33692 |
| FIVE | .38507 | .48753 | **.41240** |
| SIX | .43014 | .66569 | .39138 |

In FOUR and SIX, extra rank copies correlate with **more different physically possible ways to win** but also **less realized success**. In FIVE, they correlate with less feasibility and less realized success, with little discriminatory value for hidden cut multiplicity. These distinctions explain why collapsing all three player counts into one heuristic would be misleading.

## 3. Independent preliminary discovery and exact mathematical caution

The prior [H444 study](https://github.com/udeudeude/solving-count-to-10/actions/runs/48661536448) passed all seven jobs, independently regenerating the six **previously spent** H442 original 300-game sources. It observed, after target stratification, FOUR true multi-cut surplus AUC .71859 and actual feasible champion-win AUC .40781; FIVE corresponding AUC .51098 and .41150; SIX corresponding .52190 and .49572. These are exploratory reanalyses, NOT additional independent confirmatory deals. Their stronger/weaker differences from the fresh sample are reported instead of hiding variance.

[H446 exact conservation identity](H446_PUBLIC_SURPLUS_FILLER_CONSERVATION_THEOREM.md), [separately tested and verified](https://github.com/udeudeude/solving-count-to-10/actions/runs/48661908213): with N original cards physically unplayed, L surviving needed rank values and O unplayed obsolete filler cards, **S + L + O = N**. Conditional on same target and no extinction, higher S necessarily means fewer obsolete fillers. This supplies a plausible counterintuitive mechanism for the negative observed victory associations: greater nominal rank redundancy can starve distributed players of safe filler actions and increase collision difficulty. **The data do not isolate or prove this cause.** In H433/H436 original five- and six-player legal examples, identical public counts can conceal both feasible and impossible privately arranged endings. The new S signal therefore cannot certify anyone's true secret cut or pivotal seat.

## 4. Practical implication, uncertainty and next falsifier

This is **not a new champion**: no live action was altered in H444/H445, no paired new-challenger wins were obtained, and no untouched 3,000-game championship holdouts were consumed. Nor does the predictive correlation imply that choosing to spend surplus cards differently would improve success. Any agent can legally compute S, but cannot legally condition on knowing the postgame oracle feasibility used in some analyses.

The most important next test is an **original-posterior-coherent, public surplus/obsolete-filler-aware earlier-round action protocol** for FOUR and FIVE, independently tested against H384 and H398 on new matched original deals, and SIX separately against H196. Compare actual rescued-versus-regressed victories and policy-signaling opportunity cost, not only secret aftergame difficulty. A rigorous ablation should vary only the public signal while holding candidate action charts constant. Earlier H434 forced reservation failed badly, so blindly hoarding obsolete cards is *not* a serious replacement. Require two positive predeclared independent developmental cohorts and the corrected exact paired advancement gate before consuming new confirmation holdouts.

Seven-day Dec2–8 historical pilot evaluation unchanged. THREE two-distinct-card variant was not optimized. Original FOUR seven-round/two-unused-card geometry is preserved. All current focused source jobs are green; this does not repair obsolete ghost-eighth-round expectations in the older repository-wide suite.
