# H222 completed SIX original-game developmental results

7 December 2026. Frozen protocol: [H222_SIX_COHERENT_GUARD_PROTOCOL.md](H222_SIX_COHERENT_GUARD_PROTOCOL.md). Original 30-card, simultaneous one-card, six-seat, independently replayed **actual full-game wins**, NOT merely physically feasible endings.

[GitHub Actions: all 3 jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47789330848). Two independent seed ranges (250 deals each) from the pre-outcome protocol:

| original physical block | H196 frozen | guarded obsolete_only | guarded resource_reroute |
|---|---:|---:|---:|
| 1512600000–1512600249 | 55 | 58 | 54 |
| 1513600000–1513600249 | 51 | 56 | 57 |
| **Pooled / 500** | **106 (21.2%)** | **114 (22.8%)** | **111 (22.2%)** |

Matched outcome changes vs H196:
- `obsolete_only`: block A 7 rescues/4 regressions, block B 8/3; pooled **15/7**, +8/500 **+1.6 percentage points**, exploratory two-sided exact matched p=**0.13380051**.
- `resource_reroute`: block A 19/20, block B 17/11; pooled **36/31**, +5/500 **+1.0 percentage point**, exploratory two-sided exact matched p=**0.62540683**.
- For the 500 deals, guarding changed the opening prefix in **58** obsolete-only games (30+28) and **319** resource-reroute games (154+165); complete-game rescues and regressions occur under both guards.
- The coherent optimizer found an eligible terminal table in **176** obsolete-only evaluations (85+91) and **217** resource-reroute evaluations (114+103). It recorded **318** / **280** `cap_or_extinct` cases respectively; this combined counter cannot distinguish an exhausted-rank world from a posterior exceeding 10,000 candidate worlds. Remaining games finished before the terminal.
- Example actual-win rescues: seed 1512600000 for both guards; 1513600011 for both. Regressions: obsolete-only 1512600009, 1513600114; reroute 1512600009, 1513600003.

Interpretation: the conservative SIX guard has **positive signs in both separate exploratory blocks**, but 500 deals and 15-versus-7 paired discordances are **insufficient** for a new champion. Neither challenger meets the preregistered exploratory p<0.01 gate; **do not promote**, and do not invest in automatic 2×3,000 confirmation merely because the pooled win count is higher. The counterintuitive `resource_reroute` variant saves more potential winning resources yet delivers a **smaller** actual-game gain in this sample. This is preliminary, not a proved superiority of the gentle guard.

No opponents' unplayed cards enter live actions. The posterior is conditioned on the changed original-deal policy, as required. The THREE two-card variant was not evaluated. SIX champion remains H196; FOUR H220, FIVE H216 unchanged.

**Research handoff:** The bottleneck worth investigating is why >50% of guarded games have `cap_or_extinct` rather than usable exact terminal planning. Split that counter into distinguishable causes before increasing cap or expensive new trials. Hypotheses H222-A/B receive directional but inconclusive support; H222-C remains unresolved by conflated counter, H222-D is an exact necessary-condition certificate.
