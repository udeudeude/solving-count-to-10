# H332 complete independent original-deck 60,000-opening study (9 December 2026)

[Full reproducible all-count source](h332_quorum_geometry.py) · [exact mathematical theorem and UNIFORM null](H332_PHASE_ZERO_QUORUM_THEOREM.md) · [all original source verification PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48324624947) · [literal source-output cohorts](H332_RAW_COHORTS.json).

The source-pinned GitHub Actions job independently repeated the exact zero-error verification: every seat nomination and every physical 3-slot placement for FOUR (7,7,6,6), FIVE (5×5), SIX (6×4), **all 4^n monotone private-ownership threshold policies**, every 3-copy seat occupancy multiset. Formula and brute methods agree. It then ran **two distinct 10,000-deal blocks separately for each of FOUR, FIVE and SIX, 60,000 newly shuffled original physical 30-card deals total**. FOUR and FIVE use qualified champion's actual first-round one-card play; SIX uses H317 duplicate/cyclic's first round to match H331's actual first-round environment. These are **FIRST-ROUND ownership censuses** conditioning on the actual public current target after the first turn, and are **not completed full-game win rates**.

## Actual phase-zero ownership probabilities, on new original shuffled decks

After a first round, when the current uncounted target had never been played (phase 0), compare two collision-free prospective claimant rules: (A) public nominated seat (target-1+round_index)%players if holding ≥1 or ANY other player holding all three, (B) any player privately owning ≥2 of the three copies. Both have at most ONE claimant for every deal.

| STANDARD count | Phase-zero sample | Nominee + monopoly gets a claimant | All-seat majority gets a claimant | Paired advantage to nomination |
|---|---:|---:|---:|---:|
| FOUR H262 first round | **16327/20,000** | **12158/16327 = 74.47%** | 9792/16327 = 59.97% | +14.49 points |
| FIVE H216 first round | **15875/20,000** | **10258/15875 = 64.62%** | 6049/15875 = 38.10% | +26.51 points |
| SIX H317 first round | **14079/20,000** | **8183/14079 = 58.12%** | 3164/14079 = 22.47% | +35.65 points |

These policy-conditioned original-deal differences are much sharper than the uniform-slot null. In particular, SIX's first-round policy leaves the unspent target concentrated in one player's *two-or-three-copy majority* only 22.47% of the time, versus the uniform-slot unconditional 36.76%; a fixed public nominee plus monopoly succeeds 58.12% of the time versus uniform 44.66%. This is a real **opening-conditioned selection effect**, not a causal demonstration about what makes players win games.

Paired among the same qualifying phase-zero deals, **majority-only / nominee-only** claims: FOUR 3581/5947; FIVE 2979/7188; SIX 1825/6844. Exact paired two-sided probability that either is better under a symmetric null: FOUR ~5.04e-131; FIVE ~10^-391.5; SIX ~10^-673.6. These are **strong evidence about immediately eligible rank claims**, not complete-game efficacy. Each of the two independent 10,000-deal blocks reproduces the direction for each count. In all counts, zero-phase candidates differed on thousands of actual deals, so this is not a degenerate identical-policy comparison. Individual source witness seeds are preserved in the cohort JSON.

First-turn exposure phase counts (0/2/3): FOUR 16327/3665/8; FIVE 15875/4057/68; SIX 14079/5921/0. These independently reconfirm H330's theorem that phase one (exactly one current-target copy spent) is impossible.

## Interpretation and research direction

An all-seat private majority charter offers a rigorous *negative information certificate*: when no player claims a target, the target is distributed 1+1+1 over three distinct players. That is valuable information, but its price is stark in SIX: **77.53% of eligible phase-zero target rounds would intentionally fail to claim the needed rank**, before accounting for unrelated ranks spent as filler. Repeating majority alone is logically inert until card ownership changes. This sharply weakens a naive permanent-majority strategy while leaving a **single-round information-seeking hybrid** open as an untested conjecture.

More promising: improve **public seat nomination** using only the publicly attributable first-row rank vector. It can be trained OFFLINE against known private deals, then frozen to use public history alone at play time; the live claim remains own-card-only. Independently split training and original-deal holdouts, compare separately against fixed rotating nominee by count and exact paired opening improvement before considering complete games. Also isolate H331 phase2-only and phase0-only effects with correct distinct original-deck posteriors and fresh full-game trials.

**No champion promotion or untouched confirmation-holdout consumption.** Qualified FOUR H262, FIVE H216, SIX H196 unchanged; no three-player computation. Source evidence and proof are exact where described; all success percentages above are EMPIRICAL opening-only observations.
