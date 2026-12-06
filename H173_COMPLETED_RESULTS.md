# H173 verified: matched SIX physical opportunity vs decentralized conversion

Date 2026-12-06. **All 3 skeptical and exact original-deal physical audit jobs PASSED**, https://github.com/udeudeude/solving-count-to-10/actions/runs/47661901540

## Purpose and chronology

H172 was already frozen, tested on 2x600 actual complete-game SIX STANDARD deals, and found no victory improvement. We subsequently preregistered this H173 diagnostic to measure the *same* deals' offline omniscient last-two-round physical opportunities for H126 versus the two altered first-round opening rules. Reusing H172's physical seeds makes this a legitimate paired attribution of those specific losses, NOT a fresh, untouched holdout or a new candidate-selection exercise.

Four rule invariants verified: 30 physical rank cards, 3 copies each number 1..10; SIX initially five cards each; all six players choose exactly one card simultaneously on every active round; every public move attributable to the actor and each actor sees only their own hand and prior public history. No postdeal discussion or card revelation. H134 oracle sees all remaining cards only in the OFFLINE experiment, not in the live policy.

## Directly matched opening feasibility

| SIX, original physical cohorts | H126 opening physically feasible | Learned opening physically feasible | Far opening physically feasible |
|---|---:|---:|---:|
| A: 975600000..599 | 222/600 | 224/600 | 218/600 |
| B: 976600000..599 | 242/600 | 226/600 | 249/600 |
| **Combined 1,200** | **464 (38.67%)** | **450 (37.50%)** | **467 (38.92%)** |

Learned vs H126: 101 newly feasible, 115 destroyed feasible, **-1.167 percentage points**, paired approximate 95% range -3.57 to +1.23, exact paired p=0.3764. Far vs H126: 89 rescued, 86 lost, **+0.25 points**, approximate interval -1.91 to +2.41, exact paired p=0.8799. No evidence that either altered opening increases feasibility on H172's **new** actual-game cohorts. H171's earlier separate two-cohort +1.70-point SIX learned benefit was not consistently replicated in these fresh H172 deal blocks.

H126 public exhausted future ranks: 373+352 = 725/1200. Learned: 369+368=737; far 380+345=725. Examples of physically feasible opportunity rescue and destruction (not actual win claims): learned A rescue 975600005 / regression 975600010, B rescue 976600018 / regression 976600000; far A rescue 975600013 / regression 975600001, B rescue 976600026 / regression 976600038.

## Exact mathematical decomposition of actual losses

From H172's already source-verified actual physical games on exactly these same deals:
- H126 actual victories: **252/1,200**
- Learned altered opening with true original-deal-conditioned exact public endgame: **226/1,200**
- Far altered opening with true original-deal-conditioned exact public endgame: **228/1,200**

Because every real victory necessarily lies within the offline feasible-opening set, define for each precommitted strategy its **feasible-but-not-won** count as *physically feasible openings minus actual victories*. The following is an exact finite-sample accounting identity, not an identified causal mechanism:

| Across 1,200 identical deals | H126 | Learned exact | Far exact |
|---|---:|---:|---:|
| Physically feasible after opening | 464 | 450 | 467 |
| Actual victories | 252 | 226 | 228 |
| **Physically feasible but not won** | **212** | **224** | **239** |
| Actual victories / own feasible openings | 54.31% | 50.22% | 48.82% |

- Learned: **-26 actual victories = -14 fewer feasible openings -12 additional feasible-but-unwon**.
- Far: **-24 actual victories = +3 more feasible openings -27 additional feasible-but-unwon**.

These integer identities independently isolate what opening feasibility alone misses. The opportunity conversion ratio differences are *descriptive, not causal*, because the policy changes which deals enter its feasible subset. Nevertheless, the new strategies suffer more unconverted physically possible outcomes. Fixing a coherent posterior is necessary but not sufficient.

## Why this matters

**Falsified naive extrapolation:** "Conserving more possible winning openings should improve actual decentralized wins." Not in these independent H172 actual-deal cohorts: far's opening potential is nearly identical to H126's, but its actual conversion is worse. The H171 learner also has an opening-feasibility generalization problem across batches.

**Supported diagnosis:** The real frontier is a joint objective for early legal signaling, card preservation and the actual decentralized terminal payoff, not an offline omniscient terminal-success oracle alone. Try multiple seat-local cooperative first-round decisions or optimize private opening codebooks against *achievable* terminal coordination, with self-consistent public priors. Do not test only a bigger cap or single-seat physical oracle proxy.

**Statistics:** Both ceiling differences include zero in independent paired intervals; H172's actual victory deficits likewise include zero. The count decomposition is exact for these 1,200 real deals, but there is no proof that a different predeal strategy cannot improve population victories. All H173 results are posthoc explanatory reuse; no new independent champion holdout, no promotion.

Current confirmed champions remain FOUR H154, FIVE H156, SIX H126. Eleven historically independently replicated incremental improvements.

## Reproduce

[H173 source](h173_six_conversion_gap.py), [tests](test_h173_six_conversion_gap.py), [prespecified diagnosis](H173_SIX_CONVERSION_PROTOCOL.md), [all passing jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47661901540), [H172 true victory table](H172_COMPLETED_RESULTS.md).

    python -m unittest -v test_standard_four_five_six test_h173_six_conversion_gap
    python h173_six_conversion_gap.py 975600000 600 --audit 6
    python h173_six_conversion_gap.py 976600000 600 --audit 6
