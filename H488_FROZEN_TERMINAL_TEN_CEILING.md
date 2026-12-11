# H488 frozen original terminal-ten opportunity ceiling and public-only proxy cut

December 11, 2026. Frozen prospectively before inspecting new original H488 source-game results. PRIMARY 4/5/6 STANDARD, no 3-player optimization. This is a development experiment, not championship confirmation.

## Questions

1. **Exact fixed-prefix ceiling.** At the champion's final selectable stage, when the public target is 10, how many champion losses can be rescued if an after-game omniscient actor can prescribe every seat's legal card? FOUR has one final 2/2/1/1 row; FIVE/SIX have one 2-card-per-seat choice row followed by a forced final row. The oracle sees residual secret hands OFFLINE after the play and is never a playable team policy.
2. **Public-only proxy versus static balanced cut.** On FIVE/SIX, use the actual common public attributable prefix to downweight seats that previously played 10 (weight 1/(1+2k) for k public tens) and feed products of those weights for pair/triple owner sets to the existing exact H487 solver. The resulting cut is calculated identically by all players from public history. A seat conditionally plays its OWN ten if in the eager cut, otherwise its own minimum. This is a heuristic surrogate posterior, **not** calibrated to the champion's likelihood. Compare with fixed H484 balanced cut and qualified champion without changing the earlier opening.
3. **Rare-branch ceiling.** A statistically useful result is possible even if the proxy is null: the per-variant exact number of champion losses reachable only by changing decisions in the target-ten stage quantifies the maximum value of perfect communication/inference *at that single stage*. Do not generalize this to other endgame targets or early policy changes.

## Physical and statistical protocol

True original 30-card physical deal: three ranks each 1..10. One simultaneous publicly attributed choice per active seat, no post-deal talk or private reveal. FOUR 8/8/7/7 seven full rows and two unused cards; FIVE six full rows, SIX five. Every played game must be independently physically replayed via existing H476 scorer, and all underlaying cards removed exactly once. At FOUR's last row the oracle enumerates legal 2*2*1*1 choices; at FIVE/SIX penultimate row it enumerates at most 2^n choices, physically removes cards, and tests compulsory last row. The oracle is computed strictly AFTER the actual champion game and cannot influence any policy. FIVE/SIX proxy sees only public target, immutable attributable play history, own cards, own seat. Its hidden-state use is restricted to its own held-ten membership; the group selection never receives other hands.

Frozen new source development starts, disjoint from previous H484:
- FOUR 20408940000 and 20408941000, 300 games each
- FIVE 20408950000 and 20408951000, 300 games each
- SIX 20408960000 and 20408961000, 300 games each

Compare paired complete-game winner bits independently at each count. Record literal winner and terminal10-opportunity flags, actual champion's missed-conditional-oracle opportunities, public history's prior tens, differing coalition incidence, rescues/regressions, representative cases, and exact paired binomial significance. Pool only after both blocks individually report. Require BOTH independent development blocks with strictly more candidate than champion victories and pooled two-sided paired p < 0.0025 before any consideration of independently frozen untouched championship holdouts; this is a necessary, not sufficient, gate. Do not consume any championship holdout unless the gate passes and a distinct holdout is prospectively frozen.

## Competing hypotheses and falsifiers

Hypothesis A: History-specific ten-owner weighting changes the balanced cut often enough to produce reproducible additional victories. Falsify if cut seldom differs, if changes do not rescue, or if the champion outperforms on paired blocks. Hypothesis B (counterintuitive): the exact **maximum improvement available by solving this tiny endgame inference problem may be negligible** because the target-ten branch is rare. Its exact falsifier is a meaningful frequency of champion losses that a full-hindsight response can actually repair while prefix is fixed. Distinguish this oracle upper bound from an achievable legal decentralized decision. Keep failed hypotheses.

[H487 exact conditional hypercut](H487_EXACT_PUBLIC_HYPERCUT_THEOREM.md), [H484 previous original negative source](H484_COMPLETED_ORIGINAL_RESULTS.md), [source](h488_terminal_ten_ceiling.py), [skeptical tests](test_h488_terminal_ten_ceiling.py), [workflow](.github/workflows/h488-terminal-ten-ceiling.yml).
