# H341 COMPLETE: real FIVE public-card nominee is not yet better than H216

**Fully source-verified, 9 December 2026.** [Frozen before outcomes](H341_FROZEN_FIVE_REAL_PUBLIC_ELECTION.md) · [both original 220-deal jobs and independent skeptical job PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48339166799) · [verbatim two job result objects](H341_RAW_COHORTS.json) · [source](h341_five_public_nominee_full_game.py). 440 distinct physical original 30-card deals (2 × 220), all five players playing one card across at most six full rounds. Independent physical replay on **every** complete game. No true opponent hands supplied to live decisions. Opponent hypothetical rank hands in endgame inference are correctly reconditioned under the H341 changed four-round opening and original hand-multiplicity weights.

## Verified actual complete-game outcomes

| Strategy | 10411000000, n220 | 10412000000, n220 | Pooled 440 real victories |
|---|---:|---:|---:|
| Qualified FIVE H216 | **118** | 101 | **219** (49.77%) |
| H341 learned PUBLIC-card nominee + coherent terminal | 110 | **105** | **215** (48.86%) |
| H341 fixed seat-prior nominee + coherent terminal | 108 | 103 | 211 (47.95%) |
| H341 same public-card opening + weak terminal | 45 | 40 | 85 (19.32%) |

The card-aware claimant policy against H216: first block **20 rescues / 28 regressions**, second block **27 / 23**, pooled **47 rescues / 51 regressions**, exact paired two-sided **p=0.762036**. The preregistered BOTH-blocks-positive criterion failed on the first block, and pooled estimated gain is **-4/440 = -0.91 percentage points**: **H216 remains champion**. Card-aware against seat-only: pooled **34 rescues / 30 regressions**, exact paired **p=0.707981**, not significant. The H335 opening-only additional claimant opportunities do **not** justify promotion on actual five-player wins.

**What does work:** the fully reconditioned coherent terminal policy won **215** versus just **85** using the same initial four rounds and weak fallback. Paired **135 rescues / 5 regressions** (not independent games); the terminal inference remains strategically essential. Eligible exact terminal positions occurred on 287/440 H341-card games; optimizer improved conditional expected score at 267 of them. H341's second round differed from H216's on 259/440 deals.

**Concrete discriminating original deals:** first source block seed **10411000005** was rescued by card-aware policy, but **10411000007** regressed; second block seed **10412000000** rescued and **10412000001** regressed. Those seeds and the frozen original code enable exact replication, not cherry-picked promotion.

**Reporting caveat (preserved, not silently altered):** in the original script a local variable named `count` is accidentally reassigned to a target-claimant count inside the loop, so `H341_COMPLETE.result.games` was output as **1**. Both source result objects contain `counts.games=220`, progress 20..220, and all independently physically replayed 220 outcomes. The outer loops used the original 220 parameter before that rebind, so recorded wins and the paired probabilities are unaffected. The source-job output is retained **verbatim** in [H341_RAW_COHORTS.json](H341_RAW_COHORTS.json); do not relabel it a one-game experiment. This should be corrected if reusing the script for a future separately registered study, not used to retrospectively modify the frozen results.

**Verdict:** clean negative / inconclusive for H341's elective mechanism: no evidence of legal complete-game improvement against H216 despite the opening-only information advantage. Keep H216 champion and unused virgin confirmation holdouts. Next, investigate earlier resource death versus later decisions using a genuinely reference-matched, own-hand/public-only process. No three-player computation.
