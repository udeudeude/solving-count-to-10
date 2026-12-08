# H279 frozen: retrospective full-information feasibility certificates

Pre-outcome preregistration, 8 December 2026. Distinct from H278's public posterior-covariance project.

## Question

When the best independently confirmed 4/5/6-player STANDARD champion fails, is that original physical 30-card deal actually unwinnable, or only unwinnable by the team's private-information strategy? A full-information retrospective schedule that wins is an incontrovertible constructive feasibility certificate, not a playable policy. An unsuccessful heuristic search is NOT a proof of impossibility. This provides a sound lower bound on physically solvable losses and locates the coordination/information gap.

## Exact frozen method

1. Draw actual game.deal(players, Random(seed)), play verified current champion with game.play(..., cards_per_turn=1). Verify source one-card original-deck physical replay.
2. For any champion LOSS, only **afterward** allow an offline centralized oracle to inspect all previously hidden hands. Form a complete assignment/permutation of every original hand to its seat's successive rounds; FOUR automatically has 8/8/7/7 cards and short seats naturally become inactive, FIVE 6 each, SIX 5 each.
3. Use deterministic multistart simulated annealing, 6 independent restarts x 2,400 within-hand proposed swaps, seeded seed+279000000, emphasizing the current blocking rank as well as random exploratory swaps. Entire scheduling candidate is always a permutation of each player's own original hand. Keep the best exact game target-progress score, never an optimistic post-game label.
4. Whenever target exceeds 10, independently verify the full concrete card schedule with existing physical game.play AND final_round_reservation.independent_replay, without any postdeal discussion or illegal extra cards. Archive at least one exact winning witness per count and seed. This witness is an omniscient AUDITOR schedule, emphatically NOT a legal live decentralized strategy. For other losses, report only 'not found within frozen search budget'.
5. Freeze two disjoint blocks of **80 original full-deck games per count**: FOUR 1981400000,1982400000; FIVE 1981500000,1982500000; SIX 1981600000,1982600000, each with seeds +0..79. Source and oracle search are separate from all earlier developmental trials. Run independent sceptical tests. Report champion losses, certified feasible rescues, search failures, and examples for each count separately. All target counts are STANDARD. No three-player work.

## Interpretation and decision

This is a constructive lower bound, not a strategy improvement, upper bound, or comprehensive oracle optimum. If many defeated games are physically salvageable, prioritize learning public information structure, perhaps signaling from attributable previous plays or predeal correlated protocols, over optimizing an isolated local collision rate. If none are found, examine search weakness before concluding irreducibility. This historical census does NOT establish statistical gains for any playable strategy, and its seeds cannot become a new holdout for an adaptive strategy tuned on it.
