# H245 COMPLETE: predeadline one-action obsolete capacity and false-bit observations

**7 December 2026.** All seven jobs passed in [the independently seeded original-deck 2,000-game run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47952869069), including skeptical original-rule checks and SIX's two separately completed cohorts. Six complete JSON outputs and earliest witness seeds are preserved in [H245_RAW_COHORTS.json](H245_RAW_COHORTS.json); protocol was [frozen before outcomes](H245_FROZEN_ONE_ROUND_CHANNEL_PROTOCOL.md). **These are incumbent H220/H216/H196 trajectories, NOT a new winning strategy** and no champion promotion follows.

## Distinguish three increasingly restrictive phenomena

1. **Private opportunity:** before third-last decision, at least one participant held two distinct obsolete ranks. This permits physically choosing one of two junk rank identities NOW.
2. **Non-disruptive actual-play substitution:** incumbent itself played an obsolete rank and the actor could instead use a different obsolete rank. An independent actual-deal full-trace replay replaces the alternative's subsequent first play by the original obsolete rank if needed, holding others' recorded actions fixed. Every such audited counterfactual preserves legality and counting targets, but NOT necessarily the choices other seats make when they see different public plays.
3. **Publicly decodable, strategically valuable information:** neither of the preceding phenomena alone proves a message can be recognized without knowing eligibility or improves game victories. This needs the explicitly erasure-aware H246 codebook and an actual coherent strategy such as the prospectively frozen H247 test.

| Observational measure | FOUR H220 (600) | FIVE H216 (600) | SIX H196 (800) |
|---|---:|---:|---:|
| Incumbent actual victories | 492 (82.0%) | 300 (50.0%) | 174 (21.75%) |
| Any pre-third-last obsolete pair | 551 (91.83%) | 313 (52.17%) | 140 (17.50%) |
| Actual obsolete play with safe alternative | 522 (87.0%) | 267 (44.50%) | 118 (14.75%) |
| Defeats with that safe alternative | 74/108 (68.52%) | 76/300 (25.33%) | 64/626 (10.22%) |
| Round-one pair {1,2} available before decision deadline (any seat) | 176 (29.33%) | 143 (23.83%) | 81 (10.13%) |
| Defeats with round-one pair {1,2} | 15/108 (13.89%) | 46/300 (15.33%) | 48/626 (7.67%) |
| Predeadline safe choice with sender also holding 10 | 355 (59.17%) | 135 (22.50%) | 41 (5.13%) |
| Private monopoly and safe choice | 178 (29.67%) | 29 (4.83%) | **2 (0.25%)** |
| Independently replayed local substitutions | 2,807 | 727 | 228 |

All figures are games unless indicated as numbers of locally replayed substitutions. The third-last indexed decisions are FOUR round 5, FIVE round 3, SIX round 2. At SIX's round 0 the target is 1 so no obsolete card exists: all 118 safe alternatives are round 1. **SIX's apparent theoretical timely signaling channel occurs in only 64 of 626 incumbent defeats**, with only 48 losses having a residual {1,2} pair at any seat. A predesignated sender may have far fewer opportunities.

Both pre-registered blocks reproduced the narrow SIX result: early safe alternatives **60/400 and 58/400**, versus FOUR **261/300 and 261/300** and FIVE **129/300 and 138/300**. No selection after looking at wins.

## Unauthenticated 1/2 plays are not reliably a bit

In actual incumbent rounds whose current target was exactly 3, an apparently low-valued 1-or-2 public play came from a seat lacking **both** eligible ranks in:

| Players | Ineligible low-rank actions / all observed low-rank actions |
|---|---:|
| FOUR | **34/59 (57.6%)** |
| FIVE | **84/114 (73.7%)** |
| SIX | **82/106 (77.4%)** |

This is **not** the error rate of a correctly implemented signal protocol, since H220/H216/H196 did not promise to signal. It disproves the dangerous assumption that simply listening to their spontaneous low-rank plays would yield authenticated bits. H246 instead forces every ineligible sender to play at least rank 3 and declares **public erasure**. This changes the game and could sacrifice strategically useful cards.

## Exact independent policy-blind physical reference

Conditioning only on an already fixed first-round counting row containing one counted 1 and one counted 2, with all residual physical assignments equally likely **BEFORE any policy likelihood filtering**, the probability that *some* seat has both low ranks is:
- FOUR 57,204/89,700 = 63.77%;
- FIVE 40,150/75,900 = 52.90%;
- SIX 28,116/63,756 = 44.10%.

These are **NOT** probabilities under the champions' rank-dependent public actions and cannot be directly compared as posterior strategy improvements. For a designated SIX sender the same policy-blind conditional calculation gives **7.91%**. Observed original policy on-time windows are appreciably scarcer, especially among defeated SIX games. The subsequent H246 theorem rigorously proves that a one-round *bit-or-erasure* channel arrives in time, but its meaningful use in actual wins remains unproven.

## Reproducibility and limitations

[Original source](h245_one_round_channel.py), [skeptical tests](test_h245_one_round_channel.py), [frozen seed protocol](H245_FROZEN_ONE_ROUND_CHANNEL_PROTOCOL.md), [raw complete cohorts](H245_RAW_COHORTS.json). Exact starts: FOUR 1745400000 /1746400000 each n300; FIVE 1745500000/1746500000 n300; SIX 1745600000/1746600000 each n400. Independent original 30-card, one-card, attributable, unequal-hand and whole-trace replay checks passed. No postdeal communication or live hidden-hand leakage. No THREE computations.

**Conclusion:** for SIX, an on-time zero-error _with erasure_ message is mathematically possible but intrinsically limited by an early decision deadline, private signal availability, erasures and public likelihoods. An observational opportunity is not a recovered game. Keep FOUR H220, FIVE H216, SIX H196.

**Next:** finish [H247](H247_FROZEN_COHERENT_SIX_ERASURE_PROTOCOL.md), which changes a genuine SIX early public policy and reconstructs its own correct original-deal posterior, then test real paired wins. Extend erasure-aware FIFTH/FOURTH round policies to FIVE/FOUR only if a recipient is demonstrated capable of using the bit.