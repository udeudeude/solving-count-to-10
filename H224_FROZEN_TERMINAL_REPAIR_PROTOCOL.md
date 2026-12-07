# H224: freeze exact coordinated-repair diagnostic before reviewing outcomes

7 December 2026.

## Research question

H223's mathematically nonregressing veto changed **30 FOUR + 74 FIVE + 97 SIX** original full-game traces across six independent 500-deal blocks, yet rescued **zero actual games**. Why? There are two distinct explanations: (A) the opening has already made victory physically impossible, or (B) winning would require other players to simultaneously change their intended final-two-round cards. Test these directly rather than pretending the intervention was ineffective because no action changed.

## Offline evaluation

Use the original source 30-card shuffled decks, the frozen H220/H216/H196 champions and H223 terminal-veto wrapper. For every game reaching the final-two-round decision, reconstruct actual private residual hands **only after executing both legal decentralized policies**. Independently enumerate all final-two-round penultimate joint rank actions: at most 4 for FOUR (2/2/1/1), 32 for FIVE (2 each), 64 for SIX (2 each). Each chosen card is removed; the final round has one forced surviving card per seat. Count a target only if exactly one participant plays it in the simultaneous round. The exhaustive oracle is an OFFLINE upper bound, NEVER a player policy, and must not change an opening, train the current champion, or reveal hands to a live player.

For each original baseline loss, calculate whether any terminal joint plan could win and the minimum number of seats whose penultimate action must change. For each H223 affected loss, split into already physically doomed versus still winnable under coordinated interventions. Do not infer that a theoretically winnable plan is executable under private information.

## Registered exact cohorts

Reanalyze precisely the H223 original cohorts, **NOT fresh independent confirmations**:

| Players | start A | start B | per block |
|---|---:|---:|---:|
| FOUR | 1531400000 | 1532400000 | 500 |
| FIVE | 1531500000 | 1532500000 | 500 |
| SIX | 1531600000 | 1532600000 | 500 |

Six independent source jobs in .github/workflows/h224-terminal-repair-atlas.yml; skeptical tests and source replay. Check H223's 803/501/238 complete-game counts, 30/74/97 changed traces, zero rescues or regressions. If incompatible, diagnose before reporting.

## Falsifiable unorthodox hypotheses

1. **H224-A, multi-agent repair barrier:** Some changed H223 losses remain physically winnable, but require two or more seats to alter their simultaneous choices. Evidence: `changed_and_oracle_possible>0`, `changed_salvage_requires_2_changes>0`.
2. **H224-B, extinction-before-veto:** The changed H223 games are all already physically unwinnable by the terminal round. Evidence: `changed_and_oracle_possible=0`.
3. **H224-C, asymmetry by count:** FOUR late failures are nearly saturated, while FIVE/SIX have appreciable *physically salvageable* failed endings. Measure on the new champions, not old H189/H188 controls.
4. **H224-D, action-level counterfactual versus strategy-level impossibility:** Replacing a single doomed action may fail when one or more *other* proposed actions also block the required sequential chain. Explicitly compare minimum coordinated correction distance.

No strategy promotion or win-rate improvement follows from this post-hoc physical oracle. Its value is a rigorous explanation of where the next legal distributed protocol should focus. 100% effort directed toward FOUR/FIVE/SIX STANDARD; THREE not evaluated.
