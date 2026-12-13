# H604 closed: TWO strict majority-trap witnesses in genuine SIX games

**2026-12-12/13, independently verified original physical 30-card results.** [All FOUR jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/49045318121). All 57 original fixed-prefix selected positions were independently re-enumerated from complete original deals, and per-seat successful-row recombination probabilities were computed with exact rational arithmetic. [Literal every-case captured source](H604_CAPTURED_VERIFIED_RECOMBINATION.json).

| Variant | selected cases | Non-Cartesian winning sets | Cases with *some* modal losing combination | Cases with **every** modal combination losing (strict unique majority) | Weighted mean synthetic recombination win |
|---|---:|---:|---:|---:|---:|
| FOUR | 12 | 10 | 4 | 0 | 53.18% |
| FIVE | 15 | 7 | 5 | 0 | 50.82% |
| SIX | 30 | 27 | 23 | **2** | 29.55% |
| **Total** | **57** | **44** | **32** | **2** | *do not pool without specifying weights* |

**New physical strict-majority paradox:** SIX original seeds `20589360036` and `20589360095` each have seven exact successful penultimate joint rows, but the **unique** coordinatewise most frequent winning choice at every seat assembles into a LOSING team. Their unique modal rows respectively are `(9,10,10,5,10,9)` and `(3,10,8,7,10,10)`. The exact per-seat independent elite imitation successes are **4316/16807** and **4572/16807** (roughly 25.68% and 27.20%). Not even an individually unambiguous majority vote among exclusively successful teams preserves victory.

**Worst source recombination case:** SIX seed `20589360093`: exactly four winning penultimate joint rows of 64; independent per-seat successful-row marginals yield precisely **1/16 success**, **15/16 failure**. Modal choices are tied, so it is not a strict-majority trap.

**Proof vs observation:** The product-support if-and-only-if theorem in [H604 proof](H604_ELITE_RECOMBINATION_PROOF_AND_ORIGINAL_EXAMPLES.md) is general mathematics. 44 non-Cartesian cases, two strict modal traps, and per-seed fractions are **exact exhaustive observations conditional on retrospectively selected champion failures**. No user-facing original-deal win probability, Bayesian posterior claim, or champion improvement is implied. These offline marginal distributions require other players' concealed cards, and must never be used as a live player decision rule. FOUR: 7 rows, 2 unused; FIVE: 6; SIX: 5. All source assertions against H597 radius counts passed.

**Follow-on [H605 registered design](H605_FROZEN_RECTANGLE_COVER.md):** Calculate the exact minimal number of correlated product-support modes needed to reproduce all successful joint rows without recombination failures, and contrast it with merely counting connected winner components. H605 is an *offline communication-complexity diagnostic*, not an assertion that this shared signal can be constructed legally.
