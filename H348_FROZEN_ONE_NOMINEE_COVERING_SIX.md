# H348 frozen prospectively: the rank-one collision/covering-design paradox in SIX

**Registered on 9 December 2026 before new H348 game outcomes.** [Real-game source](h348_single_nominee_safe_chart_six.py) · [original exact posterior implementation](exact_public_team_six.py) · [independent skeptical tests](test_h348_single_nominee_safe_chart_six.py) · [H346 complete 30,000 openings](H346_COMPLETED_ALL_COUNT_RESULTS.md).

## New exact combinatorial obstruction

In SIX STANDARD each initial hand contains FIVE physical cards. Consider a restricted but strong **distributed safety certificate**: for a protected rank `v`, a player may safely spend `v` only with at least TWO private copies, or as a preappointed seat in a public singleton-nomination list `N_v`. Each protected rank has **at most two** nominated singleton seats. This guarantees that no three copies of any protected rank can be simultaneously played: the three physical copies belong to at most three singleton owners, at most two of whom are nominated; a double-holder plus one singleton contributes at most two plays.

We want one rank-one singleton nominee to avoid the [H345/H347](H347_EXACT_FIRST_RANK_PARETO_FRONTIER.md) SIX two-nominee collision blowup, yet guarantee EVERY possible original five-card private hand has an allowed move without losing the protected-rank guarantee.

**Theorem (safety chart covering obstruction):** If ranks 1 through 6 are ALL protected, `|N_1|=1` and `|N_v|<=2` for `v=2,...,6`, there are at most **1+5×2=11** total protected-rank nominee permissions across six seats. Some seat therefore belongs to at most one nominee list. That seat is **forbidden** from playing at least five distinct protected singleton ranks. It can be originally dealt exactly those five distinct cards (each rank has three physical copies), forming a valid five-card hand with NO authorized rank among its cards. No duplicates exist to provide a private certificate. Therefore this restricted charter **cannot** simultaneously guarantee legal play and protection of all six ranks under a sole rank-one nominee. This is a covering-design/pigeonhole proof, not a simulation, and does not prohibit more complex rules using other own-hand context.

**Constructive escape:** Protect only ranks **1..5**, with nomination chart
`N_1=(0,), N_2=(1,4), N_3=(2,5), N_4=(3,0), N_5=(4,1)`.
Every seat has at least one protected-rank permission, so at most FOUR protected ranks can be forbidden in any seat. Every possible five-card private hand either (i) contains an unprotected rank 6..10; (ii) has a duplicate (safe own-copy certificate); or (iii) contains five distinct ranks 1..5 and therefore contains an authorized singleton. Thus a nonempty certified move **always** exists, and ranks 1..5 can never have three simultaneous plays. Rank6 is explicitly unprotected and may be exhausted. This tradeoff is a testable risk transfer, not a guarantee of winning.

Under the original 4,060 equiprobable physical rank1 placements, one rank1 nominee plus all private 2/3-copy claimants counts 1 on **2,560/4,060** and double-plays 1 on **250/4,060**. TWO nominees tie the same 2,560 immediate successes but double-play on **1,000/4,060**. This FOURFOLD collision difference is exact, though final game impact is unknown. H346 independently observed 6,312/10,000 one-nominee unique counts and 641 double collisions; two nominees counted 6,311 with 2,463 double collisions.

## Two complete-game, genuinely different coherent SIX challengers

Both H348 variants use preagreed private rank multiplicities and public seat names ONLY.

1. **`conserve`:** Use the five-rank certificate and sole rank1 nominee. Among certified non1 fillers retain H317's duplicate-cyclic, resource-aware chosen card when allowed; otherwise choose a private duplicate or a rank selected by a fixed seat anchor. This changes fewer filler decisions than an entirely new unguarded charter.
2. **`promote2`:** The same safe one-nominee chart, but when not playing 1 and rank 2 is certified safe to play, spend rank 2 immediately. This is a counterintuitive gamble that the first round may count 1 AND 2, or accelerate rank2 exposure, potentially sacrificing rank2's future. The whole-game test determines whether that gamble helps.

For both: rounds TWO and THREE use the same reference as H196; after three public attributable one-card rounds, a NEW `h348_conserve` or `h348_promote2` **original 30-card, policy-conditioned, physical-multiplicity-weighted posterior** selects contingent fourth-round private-pair actions. The new posterior explicitly replays all three prior rounds for each hypothetical initial private hand. On caps/irreversible losses it falls back to its own reference, never H196's different posterior. A matched `conserve_weak` arm has the same exact early opening without fourth-round coherent optimization. All six players play one card per round for up to FIVE rounds; no hand revelation, postdeal discussion, or actual hidden-opponent-card input.

## Frozen new original physical game experiment

Two separate original shuffled **300-game** development blocks, new seeds **13841000000** and **13842000000**. Same original physical deal, random stream and initial capacity `(5,5,5,5,5,5)` for EACH paired strategy: qualified H196, historical H317 duplicate/cyclic, both H348 modes, and conserve's weak same-opening control. Independently replay EVERY physical game; record completed wins, paired rescues/regressions and exact two-sided discordance probability, first-row unique rank1, rank1 double/triple collisions, rank2 unique, progress through2, future-rank triple extinction, changed opener frequency, posterior support/cap and first failure/rescue seeds. Report each block separately. Do not analyze the first block to tune the second.

**Promotion gate:** Only nominate a H348 mode for new independent, untouched legal championship confirmation if (a) its true full-game improvement over H196 is positive in BOTH independent development blocks, and (b) pooled exact paired two-sided p **<0.0025**, conservatively allowing for two modes. H317 comparison describes what was gained or lost relative to the prior protected chart; it is not another promotion path. Never use the historic H314/H317 cohort as an independent same-seed control or reuse any historical virgin championship holdout.

No three-player optimization, no unapproved postdeal communication. All H348 game outcomes are **UNKNOWN at registration**. The first-rank, future-rank, and posterior diagnostics must not be mistaken for final-team wins. Current champions FOUR H262, FIVE H216, SIX H196 remain unchanged.

## Seven-day pilot lens

The Dec 2–8 retrospective concerns genuine solution quality rather than number of commits. H348 and H346 are **postpilot**. The decisive thing to learn here is whether trading one sacrificed early-rank guarantee for a fourfold reduction in rank1 collisions produces more legal SIX victories once original-deal Bayesian inference is rederived. Even a negative result is useful if it separates the mechanisms rather than merely rerunning a previously inferior filler.
