# H233 FROZEN BEFORE RESULTS: three-round vs two-round physical repair boundary

**7 December 2026. Prospective observational research protocol, registered before any H233 experiment jobs ran.** The confirmed live-policy champions remain FOUR H220, FIVE H216, SIX H196. All experiment samples below are previously unused physical-deal seeds. No THREE two-distinct-card computation.

## Question

H224 and H226 reveal large FIVE/SIX physically recoverable losses at the final-two-round cut and near-saturated FOUR ending. But how much *additional* lost potential is caused by decisions ONE ROUND EARLIER? Does a group need one, or several, seats to change actions at that earlier instant? The answer determines whether a more elaborate terminal optimizer is enough, or whether research must begin earlier.

## Exact offline method

Play each frozen champion to completion on one unchanged original shuffled 30-card deck, one card per active player, with privately independent policy calls and publicly attributable simultaneous plays. Audit with the independent physical replay and verify hand sizes: FOUR initial 8/8/7/7, FIVE 6x5, SIX 5x6. Save full physical hands for retrospective research **only after the original complete game**. No actor's live decision can see another's hidden hand or the after-the-fact oracle.

Cuts before third-last round are FOUR after 5, FIVE after 3, SIX after 2 completed rounds. Remaining original-physical cards are respectively (3,3,2,2), (3,3,3,3,3), (3,3,3,3,3,3). Enumerate every distinct legal simultaneous first action at that cut and evaluate whether ANY exact subsequent two-round joint completion reaches target 11. Independently compute the exact two-round oracle after the CHAMPION's actual third-last simultaneous choice, and record actual completed victory. No assumption about independently executable choices, common knowledge of hidden hands, or post-deal communication enters the live simulation.

For each player count report three nested totals: actual completed wins <= original-physical omniscient two-round wins with frozen third-last move <= original-physical omniscient three-round wins with all three final rounds centrally optimized. Report the added THREE-over-TWO headroom, TWO-over-actual gap, first joint action-option count, viable first-action count, smallest number of DIFFERENT seats whose third-last moves must change, representative seed witnesses, and independent block agreement. Include sharp synthetic adversarial test where exactly three sequential necessary ranks are held by one seat and discarding one makes final two rounds hopeless, plus independent full three-round decision-tree enumeration on generated FOUR/FIVE/SIX residuals.

**No result of this diagnostic is a playable strategy or a victory improvement.** In particular, any larger three-round ceiling assumes the offline oracle sees private hands and must never be called from a live policy. A mathematical proof is the exhaustive finite-tree identity; rates from seeded physical deals are empirical only.

## Frozen cohorts

Two disjoint blocks per count, Python Random(seed+k) original 30-card deals, each original game independently replayed:

| Count | First block start | Second block start | Games/block |
|---|---:|---:|---:|
| FOUR | 1651400000 | 1652400000 | 250 |
| FIVE | 1651500000 | 1652500000 | 250 |
| SIX | 1651600000 | 1652600000 | 120 |

Thus 1,240 actual complete physical games, all primary STANDARD variants (100% research, zero THREE). One combined observational hypothesis per count: H233-A, the extra three-over-two oracle headroom is substantially larger for FIVE/SIX than FOUR, and H233-B, many early-repair witnesses require changing multiple seats. It is acceptable for either to fail. Descriptive intervals / block differences matter more than arbitrary p-values for these within-deal nested oracle limits. Never pretend these data establish achievable wins.

This is a headroom atlas, not a strategy comparison or champion-promotion trial. Do not modify observed seeds, cut definitions, or thresholds after examining results. Follow-up *live* policy experiments must pre-register NEW seed blocks, evaluate actual victories against the frozen champion in paired original games, pass skeptical tests and fresh independent holdouts before any champion promotion.

## Unorthodox cross-disciplinary hypothesis

An analogue of a **critical-path scheduling bottleneck** may determine many physically lost games: different required future ranks may be concentrated in one player's remaining cards, forcing them into different rounds. Protecting cards by raw scarcity alone (H229-H231) can fail because the correct resource is *seat-round scheduling capacity*, not merely card survival. After H233, classify non-extinct but impossible three-round positions by private-rank scheduling congestion and test whether an entirely public, private-hand-only timetable protocol can address it.

Reproduce with "python -m unittest -v test_standard_four_five_six test_h233_three_round_repair_atlas", and "python -u h233_three_round_repair_atlas.py PLAYERS START COUNT". The separate GitHub Actions workflow runs all six frozen cohorts only after skepticism passes. Record full negative results and quantitative handoff in RESEARCH_LOG.md.
