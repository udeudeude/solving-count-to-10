# First decisive outcome: a shallow jointly trained policy is nowhere near the STANDARD champions

**December 13, 2026. Fresh development cohorts, full legal original physical games, not a champion qualification.** [Training/physical replay source](campaign_joint_actor_killer.py) · [independent original card/hidden-hand skeptical tests](test_campaign_joint_actor_killer.py) · [all 1,800 paired original deals (3,600 win/loss flags)](CAMPAIGN_JOINT_ACTOR_CAPTURED_ORIGINAL.json) · [all four GitHub jobs successful](https://github.com/udeudeude/solving-count-to-10/actions/runs/49129858833).

## Predeclared experiment

A decentralized player scores only cards in its own hand using public target, public attributed play history, predeal seat and a shared 14-parameter charter. A centralized **OFFLINE** evolutionary search chooses the entire team's parameter charter, optimizing only complete-game victories on 100 fixed original physical training deals per candidate and four rounds of fitness selection. Trained charter is then frozen and tested on **two completely different, previously unseen 300-deal cohorts per count**. Training can see whole-team win/loss outcomes; live players cannot see opponents' unplayed cards or communicate. Every actual play and public count was independently physically replayed. The script contains no exact omniscient oracles or incompatible policy-conditioned posterior.

| STANDARD | Untrained charter | Jointly trained charter | Paired rescues / regressions | Exact paired p |
| --- | ---: | ---: | ---: | ---: |
| FOUR, seven legal rounds | 18/600 (3.0%) | **141/600 (23.5%)** | 138 / 15 | 4.35e-26 |
| FIVE, six rounds | 14/600 (2.3%) | **29/600 (4.8%)** | 27 / 12 | 0.02370 |
| SIX, five rounds | 3/600 (0.5%) | **6/600 (1.0%)** | 5 / 2 | 0.45313 |

Separate development block wins, trained vs untrained: FOUR 81/300 vs11 then 60/300 vs7; FIVE 15 vs8 then14 vs6; SIX 3 vs2 then3 vs1. FOUR shows a substantial and independently reproduced **within-family learning effect**. This is a real gain in legally playable complete-game victories over an intentionally weak family baseline, *not* an improvement over qualified H384. FIVE and SIX remain too weak to support the idea that this shallow actor family can compete.

Compare those results with independently qualified incumbents **FOUR H384, FIVE H398, SIX H196**. They were NOT run on these new deals, so this experiment does not supply an exact paired challenger-versus-champion test or statistical estimates of the difference. Historical incumbents consistently win vastly more often than these shallow learners; no rational championship gate is triggered by a 23.5%, 4.8%, or 1.0% standalone victory rate. We preserve untouched champion qualification sets.

## Research judgment

**STOP extending this 14-feature linear score family.** Pure complete-game reward is not enough when the action architecture cannot model teammates' private uncertainty and coordinated high-rank resource reservations. This result does NOT refute centralized training plus decentralized execution in general. Any next learning experiment must add a genuinely new representation, preferably opponent-policy-conditioned public belief states and teammate-sensitive action-value estimation; merely running more generations or increasing the evolutionary population is low value.

All 1,800 original deal outcomes and 12 paired 300-byte source vectors are permanently archived with their original action run and training weights. All four jobs passed, including a separately run skeptical legality test. This is a **Priority C methodological falsifier**, not Priority A champion progress. Historical Dec 2-8 pilot unaffected.
