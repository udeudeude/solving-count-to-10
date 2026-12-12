# H558: privately executable seat-priority search and fresh 10,000-deal validation per player count

**December 11, 2026, Eastern.** Original one-card STANDARD, four/five/six players only; no three-player optimization. This is a genuinely implementable *first-row* codebook, unlike H557's aftergame oracle. Original complete-game champions remain H384 FOUR, H398 FIVE, H196 SIX. All 10,000-deal samples below are newly drawn **development validation** deals, not untouched championship holdouts. No whole-game victory claims.

## Experimental result: invert the apparent local rank order

A small private rule change tested on 10,000 exact shuffled 30-card physical deals for each count, with identical paired seeds and no communication after dealing:

| Variant | H543 risk chart through rank4 | H558 privately executable chart through rank4 | Paired rescues / regressions | Exact paired two-sided p | Blocks (risk -> new) |
|---|---:|---:|---:|---:|---|
| FOUR | 1,414 / 10,000 | **2,141 / 10,000** | 1,124 / 397 | **1.6883e-80** | 695 -> 1,069; 719 -> 1,072 |
| FIVE | 1,072 / 10,000 | **1,227 / 10,000** | 346 / 191 | **2.2092e-11** | 505 -> 585; 567 -> 642 |
| SIX | 1,002 / 10,000 | 1,002 / 10,000 | 0 / 0 | 1 | 513 -> 513; 489 -> 489 |

FOUR improves **7.27 percentage points** on first-row counting through4; approximate paired 95% interval +6.52 to +8.02 points. FIVE improves **1.55 points**; approximate paired interval +1.10 to +2.00. These are first-row effects, not improved complete-game winning rates or a qualified new champion. Both independent 5,000-deal development blocks have positive first-four gains.

The concrete private priority lists (seat order) are:

- FOUR previous H543 mask5: `(1,4);(2,3);(4);(2,3)`. Candidate: **`(1,4);(3,2);(4,1);(2,3)`**.
- FIVE previous H543 mask3: `(1,4);(1,4);(2);(3);(2,3)`. Candidate: **`(4,1);(1,4);(2);(3);(2,3)`**.
- SIX H543 mask7 unchanged under conservative risk-penalized discovery: `(1,4);(1,4);(2,4);(2);(3);(3)`.

Every seat privately plays the first available rank in its own public-preagreed priority list; if none is present it chooses the greatest duplicated rank >=5, or greatest available rank >=5, otherwise its lowest held rank. No opponent's cards are inspected by the policy. The player seat and own cards alone determine the first-row action.

## Important countervailing measurements

| Variant | Through rank3, risk -> candidate | Publicly fatal future rank exhaustion, risk -> candidate |
|---|---|---|
| FOUR | 2,383 -> **2,787** / 10,000 (p=3.44e-16) | 0 -> 0 |
| FIVE | **1,971** -> 1,847 / 10,000 (p=1.61e-5, adverse) | 25 -> 25 |
| SIX | 1,885 -> 1,885 / 10,000 | 310 -> 310 |

FIVE's four-rank improvement **comes at a cost in counting at least three**, despite identical first-row fatal rates on these deals. It would be premature to call it a better game strategy. FOUR improves both through3 and through4 without increasing fatal first-row exhaustion in this large sample, making it a much stronger candidate for coherent complete-game evaluation.

## Selection and validation provenance

Exploratory coordinate search tested ordered subsets of first-four-rank priorities for each seat, including unconventional priority 3-before-2 and 4-before-1. The search objective was revised during preliminary exploration to penalize publicly fatal rank loss heavily; candidate lists were chosen from separate approximately 3,000 original-deal **training** groups and subsequent exploratory checks. The 10,000 original-deal validation blocks here, seeds FOUR **20413100000–20413109999**, FIVE **20413200000–20413209999**, SIX **20413300000–20413309999**, were not examined until the above priority lists were fixed. This should not be misrepresented as a single untouched *championship* confirmation. No multiplicity-adjusted promotion was attempted.

A correction caught before publication: the exploratory FOUR baseline list had accidentally omitted seat0's rank4 fallback, while the final [H558 reproducer](h558_private_priority_validation.py) uses the authoritative original [H543 role_pick](h543_four_rank_mask_trial.py). The omission did not change through3/through4 on the explored sample because seat0 was its sole designated rank1 claimant, but it could change fatal metrics; the final 10,000-deal original baseline was re-evaluated with the correct rule. The entire source validation is reproducible.

[Source with every original paired binary flag emitted](h558_private_priority_validation.py) · [Skeptical legal-engine tests](test_h558_private_priority_validation.py) · [Four-job independent GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h558-private-priority-validation.yml). **Local independent physical computations completed; the separate GitHub audit was queued at last inspection.**

## Full-game response already implemented and prospectively frozen

[H559 coherent FOUR continuation](h559_coherent_priority_four.py) replaces ONLY H384's first-row policy with H558's strong private priority chart, preserves H384's subsequent original private sixth-round saturation certificate, and independently rebuilds its exact public Bayesian final-round likelihood under the *changed* first row. It does NOT borrow impossible H384 original-opening posterior support. It compares H384, H559 with a weak same-opening suffix, and H559 with the fully corrected posterior on **two NEW 300-game original physical matched cohorts** (seeds 20413800000 and 20413900000). [Skeptical test suite](test_h559_coherent_priority_four.py); [three-job experiment workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h559-coherent-priority-four.yml). At this handoff BOTH source and experiment CI were queued: **no H559 complete-game winners are asserted**.

Freeze advancement gate before outcomes: both distinct 300-deal blocks must improve whole-game wins over H384 and pooled exact paired two-sided p less than 0.005, with no unsupported own-hand likelihood in any game. Even then an independently untouched confirmation is required, not promotion from these development deals.

### Cross-disciplinary interpretation

The counterintuitive priority inversions are a distributed contention-resolution mechanism: individually pursuing the *smallest* desirable card can create redundant simultaneous claims, while deliberately letting one seat prefer 3 before2 or 4 before1 frees another seat to cover an earlier target. The single simultaneous row is a coordinated joint matching operation, not a collection of individually greedy minimizations. Whether this insight survives rounds two to seven remains unanswered; H559 is the direct falsifiable full-game test.

Historical December 2–8 pilot scoring unchanged. No postdeal talk or hand reveal, no hidden-hand leak in live policies, unequal hand sizes respected, no virgin holdouts consumed.
