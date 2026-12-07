# H232 completed: two-seat cooperative local-optimum escape is mathematically real, but practically rare

7 December 2026. [Frozen BEFORE outcome inspection](H232_FROZEN_PAIR_SYNERGY_FIVE_PROTOCOL.md), [H232 algorithm](h232_pair_synergy_five.py), [skeptical tests](test_h232_pair_synergy_five.py), [all three independently completed GitHub jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47866712963). The experiment follows the H231 negative results and does NOT recycle H231 seeds. FOUR/FIVE/SIX original source one-card rules are tested; experimental policy comparison is FIVE (primary research variant), not THREE.

## The genuine mathematical improvement

There exist decision-codebook states where **neither changing player A's choice nor changing player B's choice alone improves the team's exact conditional winning objective, but changing both does**. One independent synthetic example gives 0 improvement from either single flip and a weighted improvement of exactly 7 from the joint flip. Forty-eight deterministic synthetic distributions, independently rescored for every candidate two-type deviation, verified the exact identity:

\`gain(i,j) = gain(i) + gain(j) + interaction(i,j)\`

where \`interaction(i,j)\` includes the signed difference of both-flip/single-flip/no-flip outcomes **only in hypothetical worlds containing both local information types**. Importantly each unary term still includes worlds in which only its own type occurs. Accept only strictly positive exact **original 30-card** posterior weighted gain, maximum two accepted pairs; independently recompute the full exact weighted objective after each accepted move. H216 opening, original initial-deal posterior and fallback unchanged; real opponent hands never used live.

## Independently paired complete-game FIVE victories

| cohort | H216 confirmed champion | H232 joint pair strategy | rescues | regressions | exact paired p |
|---|---:|---:|---:|---:|---:|
| A, original seeds 1641500000–1641500399 | 207/400 | 207/400 | 1 | 1 | 1 |
| B, original seeds 1642500000–1642500399 | 211/400 | 210/400 | 0 | 1 | 1 |
| **Pooled, n800** | **418/800 = 52.250%** | **417/800 = 52.125%** | **1** | **2** | **1.0** |

The frozen requirement of **strict positive actual-game improvement in BOTH development cohorts** fails. The pooled exact matched significance also fails p<.01. **No new champion and no confirmatory holdout.** These 800 games use disjoint original-shuffled 30-card seeds, equal paired hands, independent source replay for both policies, and attributable one-card turns. H232 made no first-four-round changes.

| diagnostic over n800 | count |
|---|---:|
| Eligible fourth-round exact original posterior prefixes | 513 |
| Over-cap/zero-world H216 fallbacks | 240 |
| Cases ending before a fourth-round calculation | 47 |
| Positive strict exact posterior score improvement | 22 |
| Accepted two-type pair changes (total across cases) | 28 |
| Actual full-game histories changed | **6** |
| Actual victories newly rescued / destroyed | **1 / 2** |

Skeptical unit suite **11/11 passed**, including the independent algebraic identity and physical posterior equality with frozen H216. The number of changed real histories is decisive for triage: even if every one of those six changes had rescued a game instead of occasionally hurting it, an intervention restricted to those six observed deals could have added at most 0.75 percentage points on this sample. This is a *sample-specific arithmetic limit*, not a universal statistical upper bound.

Recorded actual seed witnesses: rescue **1641500224**; regressions **1641500238** and **1642500061**. Full per-cohort logs and exact model statistics are archived in the green [GitHub run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47866712963).

## Interpretation, not overclaim

The synergistic joint-flip theorem is valid as a mathematical identity, and exact positive joint-score improvements really occur. However the distributed original physical game almost never followed one of those changed contingent responses, producing *no win improvement*. This **falsifies the preregistered H232 practical improvement hypothesis in the tested implementation**, NOT the existence of global cooperative optima or a no-improvement theorem for all coordinated policies.

**Champions unchanged:** FOUR H220 / FIVE H216 / SIX H196. Sixteen historically independent confirmed actual-win promotions retained. H231 distance protection is also [completed negative](H231_COMPLETED_RESULTS.md). The next FIVE idea must change something that affects many more games than optimizing a late public response type that rarely occurs. Possible targets: fourth-round information- and resource-aware actions, earlier public coordination, and exact global (not merely two-variable) contingent optimization **after measuring tractable support**. SIX's 10,000-world cap is a separate high-headroom target. Do not reuse H232 development seeds for later promotion. The seven-day pilot is assessed by independent actual-win gains and falsifications, not activity or green jobs.
