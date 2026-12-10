# H381 completed: six-player posterior fallback was usually physical extinction, not computation

**10 December 2026.** This is retrospective scientific diagnosis on the EXACT two previously used 250-original-deal H222 development blocks, not a new playable strategy or new championship evidence.

## Source and checks

[Both original-deal jobs plus the skeptical job PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48498743354) at source commit 8e02e2acd118922234ae8a25686e112d66ee121b. The [complete original stdout records, all 500 paired binary flags, independently pooled calculations and physical-status transition matrix](H381_VERIFIED_ORIGINAL_RECORDS.json) preserve reproducibility. Independent [archive verifier](h381_independent_archive_audit.py) and [tamper-detection tests](test_h381_independent_archive_audit.py) are separately executable with [their dedicated workflow](.github/workflows/h381-independent-archive-audit.yml). The independent archive verifier, including the extended physical-transition reconstruction and tampered-archive rejection test, **PASSED** [dedicated source run 48504989929](https://github.com/udeudeude/solving-count-to-10/actions/runs/48504989929). An intermediate run failed only because the physical-transition matrix had just been added to the archive before the verifier was amended; the corrected source succeeded.

Each source job replays all 250 six-player full games for each mode using 30 exact physical cards, one simultaneous publicly attributable private action per seat each round, and all five full rounds unless won earlier. FOUR and FIVE champions are unaffected and THREE is not optimized. The actual playing policies cannot see opponent hidden cards. The omniscient two-round physical oracle is evaluated offline after the game for diagnosis only.

## Exact empirical partition of H222 posterior non-plans

At the beginning of SIX's fourth round, each mode's ORIGINAL-deck-conditioned terminal planner either already has won, faces missing necessary rank copies, exceeds its 10,000-world computational limit, or yields a valid posterior instruction table. Results over identical 500 physical original deals:

| Condition after three rounds | H222 obsolete-only opening | H222 resource-reroute opening |
| --- | ---: | ---: |
| Already won by cutoff | 6 | 3 |
| Necessary still-needed rank extinct | **271** | **227** |
| Not extinct, but >10,000 exact posterior worlds (capped) | 47 | 53 |
| Complete valid posterior table (eligible) | 176 | 217 |
| Physical win still possible with *omniscient* final two rounds | 224 | 234 |
| Actual legal full-game wins | **114** | **111** |

The old unexplained H222 no-table totals 318 and 280 decompose EXACTLY to 271+47 and 227+53. Therefore **85.22%** of obsolete-only failures and **81.07%** of resource-reroute failures to build a posterior are *already provably impossible to rescue*, not computations hitting a cap.

Among the 47 and 53 capped states, respectively 46 and 48 remain physically winnable, and the existing fallback actually wins 16 and 15. An all-knowing improvement restricted to only previously lost capped states therefore has at most **30** or **33** new possible successes, respectively, on these same unchanged prefixes. Raising the cap alone does not guarantee any such wins, and cannot repair extinct prefixes.

## Important new paired causal observation

Changing the early opening from obsolete-only to resource-reroute reduced extinction by **44 of 500 games (8.8 percentage points)**, with 59 per-deal prevented extinctions and 15 newly caused extinctions; the exact two-sided matched probability is **2.5534 × 10^-7** (approximate matched 95% difference interval **-12.08 to -5.52 percentage points**).

Yet it raised omniscient physical feasibility by only **10/500** (41 rescues, 31 regressions, matched p=.289; approximate 95% difference interval **-1.32 to +5.32 points**), and actual legal victories fell **114 to 111** (29 rescues, 32 regressions, matched p=.798; approximate 95% interval **-3.66 to +2.46 points**). This is not proof that rerouting is harmful; it is decisive evidence that eliminating rank death alone is an inadequate surrogate objective.

The complete paired transition matrix, with the same physical original deals, is:

| Obsolete-only condition → reroute condition | Extinct | All ranks present, but physically impossible | Physically possible |
| --- | ---: | ---: | ---: |
| Extinct | 212 | **19** | **40** |
| All ranks present, but physically impossible | 0 | 4 | 1 |
| Physically possible | **15** | **16** | 193 |

Thus **19** original extinct states were converted directly into *still-impossible scheduling/collision traps*, rather than genuine recoverability (first witness original seed **1512600032**). Conversely **16** formerly feasible states became nonextinct but unschedulable, first witness **1512600011**, and 15 acquired a newly extinct rank, first witness **1512600046**. These are physical feasibility classifications established by exhaustively searching legal two-round card allocations after the first three rounds. They do NOT rely on any Bayesian modeling assumption. Resource-reroute increases the total alive-but-physically-impossible positions from **5** to **39** (eligible impossible 4→34, capped impossible 1→5).

An apparently safer opening can trade an obvious missing-rank defeat for a subtler finite-horizon scheduling defeat. In SIX, time-slot/color compatibility is an independent resource, distinct from card survival and posterior computation. The existing FIVE H371 exact example illustrates a related mechanism, but no claim that their prevalence is the same across player counts follows.

## Historical wins and promotion

Both independent source blocks match H222 exactly: H196 control 55+51=**106/500**, obsolete-only 58+56=**114/500**, resource-reroute 54+57=**111/500**. Against H196, obsolete-only 15 rescues/7 regressions, exact p=.1338; resource-reroute 36 rescues/31 regressions, p=.6254. Neither qualifies as a new winner. Champions remain FOUR H262 (7 legal full rounds, 2 cards unused), FIVE H216 (6), SIX H196 (5). Untouched championship holdouts remain reserved.

## Mechanism, limits, follow-up

**Proven:** An already extinct still-needed rank cannot reappear, and an original complete physical game has only five six-player rows. Original three-copy inventory and attributed public cards certify this independently of any posterior.

**Empirically established only for these H222 blocks:** 271/227 early extinctions, 47/53 computationally capped positions, and the exact transition matrix. No general population theorem is claimed from 500 games.

**Rejected working hypothesis:** Merely increasing the 10,000-world calculation cap is the main solution to SIX. It can address at most a small subset of the observed fallback states. Moreover, reducing extinctions without preserving enough independent seat-round placement capacity does not guarantee improved wins.

**Next prospective test:** Move from private rank-preservation certificates toward **private scheduling-capacity certificates** and precommitted rank/seat/turn assignment, preserving a distinct viable allocation slot for each target number. Test separate count-specific policies against H262/H216/H196, with correctly conditioned original-deck posteriors, new paired 300+300 original physical deals for each count, exact discordant counts and uncertainty, negative examples, and strict untouched holdout promotion gates. Do not deploy an omniscient schedule selector in a live policy. A particularly aggressive, falsifiable variant is to sacrifice a last copy of one still-needed rank only when its expendable *time slot* is proven unusable, not on a simple numerical survival metric; that needs a public/own-hand-only certificate to be legal.

**Seven-day December 2–8 pilot:** Its previously scored historical results remain unchanged by this postpilot diagnostic.
