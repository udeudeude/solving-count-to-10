# December 13: SIX third-row public-belief planner, CLOSED after genuine paired original games

**Decision:** STOP this particular sampled, tabular third-row planner. It did not demonstrate an improved legal cooperative strategy. Do not continue scaling the same architecture or retuning its thresholds. This is an informative *negative/low-intervention result*, **not** proof that all policy-conditioned early planning fails.

## What was tested, before seeing results

The pre-registered [campaign decision register](CAMPAIGN_DECISION_REGISTER.md) froze TWO disjoint 12-game original SIX cohorts, seeds `20817060000..011` and `20817160000..011`. Each real player starts with five cards from the original 30-card deck (three copies of every 1..10), makes one simultaneous move each of five rounds, never knows teammate private cards, and cannot discuss strategy after dealing.

Candidate [source](campaign_third_belief_six.py): after two publicly attributable rounds, recover the full original-deal policy-conditioned common posterior. Draw 96 physically weighted hypothetical residual joint-hand worlds to train a public, per-seat/own-private-triple third-row action table, then 96 further draws for a separate within-posterior guard. Optimize *complete-game wins* against a frozen, weaker surrogate continuation. For changed third rounds, the fourth-round planner must replay the exact new opening on each hypothetical original hand; otherwise keep H196's established reference. The 20,000-state posterior cap, three-in-sample minimum for each private hand type, two training-win gain and two validation-net-win acceptance gates were frozen before original game outcomes. The fourth-stage planner uses at most 10,000 worlds, with exact changed-policy support checks. This is a distinct attempt to change third-round behavior rather than merely optimize H196's fourth turn.

## Verified results

| Disjoint original 12-deal cohort | H196 full-game wins | Challenger full-game wins | Rescues | Regressions | Public plans accepted | Actual third rows changed |
|---|---:|---:|---:|---:|---:|---:|
| 20817060000 | 2 | 2 | 0 | 0 | 2 | 1 |
| 20817160000 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Pooled, 24 complete games** | **2** | **2** | **0** | **0** | **2** | **1** |

Source records: [per-deal flags and paired diagnostic archive](CAMPAIGN_THIRD_BELIEF_SIX_CAPTURED_ORIGINAL.json), copied literally from completed independent GitHub Actions job logs. [Original verification run 49167732678](https://github.com/udeudeude/solving-count-to-10/actions/runs/49167732678) **all three jobs passed**: physical skeptical tests, two original-game cohorts, all 48 arm-games independently replayed, and exact changed-opening hypothetical true-private-hand support checked after the third row on all 24 prefixes. The one real third-row divergence is original seed **20817060007**; it neither rescued nor destroyed victory. Complete flags identical across both arms in every one of the 24 games. There were **no posterior cap hits**.

**Interpretation:** p=1 for 0 discordant pairs is **not** evidence of equivalence. A trial of 24 games cannot reliably detect a two-percentage-point success gain. The operational killer is the extremely sparse *actual intervention* (one altered third row across 24 deals), together with no observed gains. The public planner's surrogate rollout and tiny per-type sampled table are misaligned with actual H196 whole-game outcomes. Public precomputation is possible and legality tests passed, but this architecture provides neither a practical improvement nor a persuasive route toward one.

## Expected-value decision and alternatives

No championship holdouts consumed, no new champion, no new central hidden-information theorem. The earlier H642 and belief-election tests already proved that better proxy metrics do not reliably produce actual-game wins. Simply collecting hundreds more games with a charter that almost never changes an action is poor expected value; **do not enlarge this candidate's cohorts**. To justify another experiment, first establish a materially new, sufficiently intervening policy that trains against champion-consistent *whole-game* outcomes with a shared generalizable representation across private-hand types, not a rare-disjoint-third-type table optimized against the weaker shield. Reject re-running H227's already tested capped posterior sampling or mere scalar adjustment of the failed shallow actor. If no genuinely new plausible challenger exists at the December 16 checkpoint, recommend early PAUSE under [research charter](RESEARCH_VALUE_GATE.md).

Four- and five-player H586 universal *omniscient* theorem remains historical prior art, not this campaign's accomplishment. Qualified playable champions unchanged: FOUR H384, FIVE H398, SIX H196. December 2-8 pilot score and untouched championship qualification deals unchanged. Fixed campaign expiry: **December 20**.
