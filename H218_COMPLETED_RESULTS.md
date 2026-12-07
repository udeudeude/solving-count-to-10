# H218 COMPLETED: independently confirmed FIVE H216 champion
7 December 2026. Frozen prospective protocol: [H218_FIVE_FROZEN_CONFIRMATION.md](H218_FIVE_FROZEN_CONFIRMATION.md). [Independent original-rule H218 experiment: all 3/3 jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47771680051). No alteration to the H188 or H216 policy, start seeds, posterior, or search portfolio occurred after the prospective protocol was frozen.

## Real complete-game results on 8,000 untouched physically shuffled 30-card deals

| Block, 4,000 independent FIVE STANDARD deals | Frozen H188 wins | Frozen H216 wins | Matched H216 rescues / regressions | Delta | Exact paired two-sided p |
| --- | ---: | ---: | ---: | ---: | ---: |
| A 1361500000..1361503999 | 1948 | **2054** | 250 / 144 | +2.650 percentage points | 1.03303e-7 |
| B 1362500000..1362503999 | 1949 | **2054** | 258 / 153 | +2.625 percentage points | 2.51067e-7 |
| **Pooled 8,000** | **3897 (48.7125%)** | **4108 (51.35%)** | **508 / 297** | **+2.6375 percentage points** | **9.78422848659003e-14** |

Pooled 95% approximate matched normal interval for the paired advantage is **+1.945 to +3.330 percentage points**. Exact p independently recomputed by a separate big-integer binomial tail: twice the lower tail of Binomial(805,1/2) at 297 discordant games; no resampling assumptions. Each independent 4,000-game sign is positive. Full independent physical-deal replay was enforced for each arm and each game; one attributed card per active seat, all five players initially six cards, unchanged first FOUR simultaneous public rounds for BOTH strategies. Source skeptical job ran 12 tests, passed. The 8,000 holdout games were never used to tune either frozen strategy.

**Prospective promotion gate fulfilled:** both cohorts positive, pooled exact paired p < 0.01, all three jobs successful and replay/correct-original-engine checks passed. H216 is now the confirmed FIVE champion (fifteenth historically confirmed actual-win improvement); FOUR H189 and SIX H196 unchanged. The old H188 remains available via `pre_h218_five()`, and historic H217 FIVE opening headroom retains frozen H188, so past evidence does not shift under promotion.

## Representative counterexamples
- A: new strategy rescues initial deal **1361500002** but regresses on **1361500006**.
- B: new strategy rescues **1362500002** but regresses on **1362500056**.
- Complete histories differed for 886/4000 in A and 926/4000 in B. H216 does not universally dominate per deal: it increases averaged winning probability across the hidden original-deal posterior, without consulting opponents' actual unplayed cards.

## Falsifiable unexpected hypotheses ledger
- **H218-A (different terminal starting codebooks escape local coordination traps): supported on actual untouched victories**, not just conditional objective. This is a result for the whole portfolio, NOT proof which particular start contributed most.
- **H218-B (apparently strong development benefit reverses in a second holdout as H207 did): refuted in these two independent cohorts**; effects +2.65 and +2.625pp.
- **H218-C (5000-world fallback eliminates gains): empirically refuted**; overall positive despite fallback. No claim that fallback worlds cannot be improved.
- **H218-D (FIVE late-stage optimization matters far more than FOUR): observationally reinforced by separate H217 oracle diagnostic**, not an exact across-count causal comparison.

## Next technically valuable experiments
Preserve immutable H216 control for future FIVE competitors. For FOUR and SIX prioritize original-deal opening survival of required future rank copies, as measured in [H217_COMPLETED_RESULTS.md](H217_COMPLETED_RESULTS.md); for FIVE, additionally isolate portfolio-start contributions and optimize the remaining ~12 percentage-point post-opening gap. Use disjoint paired-seed blocks and explicit holdout gates; never claim perfect information oracle is available to players.
