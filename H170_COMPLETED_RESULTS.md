# H170 completed: exact retrospective opening repair radius for FOUR/FIVE/SIX STANDARD

Date: 2026-12-06. Status: **all seven skeptical and experimental jobs PASSED**, on 2026-12-06:
https://github.com/udeudeude/solving-count-to-10/actions/runs/47655190610

## Research question and definitions

After a confirmed champion's fixed first 6 FOUR, 4 FIVE or 3 SIX rounds, an exhaustive two-final-round **omniscient** feasibility oracle identifies physically lost openings. Among those losses, how often does changing **one physical card choice at one opening information set** reverse physical infeasibility, if all later opening actions use the same fixed public champion policy responding to the new public history? If no such one-action deviation exists anywhere in the entire opening, can **two first-round seats** changing their cards suffice?

This is a retrospectively *clairvoyant* counterfactual diagnosis, **not a game-play policy, learned decision rule, win-rate gain, legal oracle available to players, or proof that the game can be solved by a one-card choice**. The auditor uses the actual whole original deal to select which one- or two-seat alternative to test. The *continuation* policy sees each actor's own hand and the newly attributable public history only. Changing one action may change many later actions by cascading through public behavior.

The baseline champion models and original dealing were held unchanged: FOUR H154 (8/8/7/7), FIVE H156 (6 each), SIX H126 (5 each). All play one simultaneous attributable card per still-active player; no postdeal discussion, no card reassignment, no leaks in decisions.

## Independently seeded developmental cohorts

Each cohort contains 350 untouched-for-H170 original shuffled physical deals, but **these are developmental diagnostics, not promotional holdouts**. Exact conditional counters are printed in the original action-job logs. The table's last column is a post-hoc existence audit, not a victory statistic.

| STANDARD | Seeds | Physically feasible baseline | Physically impossible baseline | Impossible rescued by one change | Remaining impossible rescued by two first-round changes |
|---|---|---:|---:|---:|---:|
| FOUR A | 970400000..970400349 | 266 | 84 | 84 | 0 |
| FOUR B | 971400000..971400349 | 265 | 85 | 85 | 0 |
| FIVE A | 970500000..970500349 | 208 | 142 | 141 | 1 |
| FIVE B | 971500000..971500349 | 199 | 151 | 150 | 1 |
| SIX A | 970600000..970600349 | 147 | 203 | 189 | 14 |
| SIX B | 971600000..971600349 | 120 | 230 | 218 | 12 |
| **Total** | **2,100 deals** | **1,205** | **895** | **867** | **28** |

Combined, the fraction of physically impossible original openings that a **single** offline counterfactual choice can rescue under fixed downstream champion responses is:
- FOUR **169/169 = 100.00%**, 95% Wilson interval ~97.78–100.00%.
- FIVE **291/293 = 99.32%**, 95% Wilson interval ~97.55–99.81%.
- SIX **407/433 = 94.00%**, 95% Wilson interval ~91.35–95.87%.

All **28** residual failures (FIVE 2, SIX 26) were rescued by a pair of first-round seat changes. Thus **895/895** impossible sampled openings had radius at most two **in this specific retrospective intervention family**. Neither the sample nor the mathematical search establishes an all-deals theorem.

**Early intervention dominance:** 849 of the 867 single-rescued cases were already rescued by an alternative action in round one (FOUR 167/169; FIVE 287/291; SIX 395/407). The search checks rounds in increasing order, so this earliest-success statistic is exact within the searched family, but cannot be interpreted as optimal action or as independent player knowledge.

**Fatal public exhaustion among impossible openings:** FOUR 143/169, FIVE 246/293, SIX 427/433. Some failures are not explained by publicly exhausted ranks even though the exact physical oracle rules out success. The high SIX public-fatal rate (~98.6%) reinforces focus on early rank conservation; yet retrospective rescue flexibility reveals extensive protocol-design headroom.

## Concrete causality and complementarity witnesses

These are exact **seed, (round-index, seat, old card, alternative card)** one-action witnesses:
- FOUR seed 970400002: (0,2,3,1). FOUR second cohort 971400002: (0,1,2,5).
- FIVE seed 970500002: (0,0,6,4). Second cohort 971500001: (0,0,1,4).
- SIX seed 970600000: (0,1,1,4). Second cohort 971600000: (0,0,1,3).

These are exact first-round **two-change-only** witnesses, recorded as (seat A, former, alternative; seat B, former, alternative):
- FIVE seed **970500018**: (0,6,3; 3,4,2), no single action in any baseline opening round rescues.
- FIVE seed **971500302**: (0,6,2; 1,2,1), no single repair.
- SIX seed **970600015**: (0,2,6; 4,5,1), no single repair.
- SIX seed **971600034**: (0,2,6; 1,3,5), no single repair.

All printed witnesses are reproduced using the **original game.py** engine and independent transcript replay. The skeptical suite also verifies original deal partitioning, FOUR hand inequality, attribution, physical overrides, duplicates rejected, and exact equivalence between untouched champion prefix and the independent opening simulator. After counterfactual prefixes, an anonymous **legal** terminal is used solely for original-engine replay: passing a changed opening to an original-opening-conditioned champion posterior would be an invalid mathematical operation. Endgame feasibility is assessed separately by the omniscient **offline** oracle.

## Independent check and statistical cautions

The two disjoint seed blocks per count independently reproduce the qualitative pattern. Radius-one repair is **exhaustive** over all available alternative card values in every actually executed baseline opening round; stopping occurs only at the first viable rescue. For games without a single rescue, the first-round two-seat combinations were exhaustively searched until a rescue. The preregistered cap of 24 such games per cohort never bound: at most 14 were eligible in any cohort. The label 'pair-only' is therefore exact for the full enumerated one-change and two-first-round-change counterfactual families for each observed witness, NOT proof that real players can coordinate these moves.

The counts are not paired *strategy win rates*: selecting the favorable modification requires knowledge of the exact hands. The significance of a hypothetical legal improvement is unquantified. The first observed successful alternative is systematically search-order biased; observed action-type frequencies are **not** estimates of a best playable intervention. Preliminary development cohorts cannot serve as untouched confirmatory holdouts for future chosen policies.

## Unorthodox hypothesis ledger and next handoff

**Supported empirically in this sample:** the apparently irreversible early rank-loss process is often structurally reparable by a single counterfactual decision, and even the toughest measured SIX failures admit two-seat first-round counterfactual rescues. **Falsified strong idea:** later sophisticated contingent endgame planning is the only way to gain appreciably; a substantial ex-post opening-headroom exists independently of terminal coordination. The finding does **not** show that the early headroom is discoverable from legally available information; that is precisely the unsolved problem.

Next research should test the generalization gap between **omniscient ex-post repair** and **precommitted decentralized repair**. Train or evolve *shared fixed seat/hand-only first-round rules* on distinct development deals, and evaluate those exact fixed rules on separate held-out original physical deals using BOTH opening feasibility and actual complete-game victories with a self-consistent public original-deal posterior. Avoid leaking the auditor's counterfactual target label to the live policy. For a completely new opening, **never reuse** H154/H156/H126's terminal posterior with incompatible histories. Consider cross-seat correlated actions via a publicly fixed hash rather than clairvoyant independent changes. THREE two-card variants receive zero new computation here.

**Champion registry unchanged:** FOUR H154, FIVE H156, SIX H126. Eleven independently confirmed historical incremental improvements, zero new promotion in H170.

## Reproduce

```sh
python -m unittest -v test_standard_four_five_six test_h170_opening_repair_radius
python h170_opening_repair_radius.py 4 970400000 350 --audit 4 --pair-cap 24
python h170_opening_repair_radius.py 4 971400000 350 --audit 4 --pair-cap 24
python h170_opening_repair_radius.py 5 970500000 350 --audit 4 --pair-cap 24
python h170_opening_repair_radius.py 5 971500000 350 --audit 4 --pair-cap 24
python h170_opening_repair_radius.py 6 970600000 350 --audit 4 --pair-cap 24
python h170_opening_repair_radius.py 6 971600000 350 --audit 4 --pair-cap 24
```

Sources: [fixed preregistration](H170_OPENING_REPAIR_PROTOCOL.md), [research code](h170_opening_repair_radius.py), [skeptical tests](test_h170_opening_repair_radius.py), [passing seven-job action](https://github.com/udeudeude/solving-count-to-10/actions/runs/47655190610).
