# H271: exact collision-free private-certificate ceiling in FOUR/FIVE/SIX STANDARD

8 December 2026. [Runnable enumerator](h271_certificate_ceiling.py), [independent exhaustive tests](test_h271_certificate_ceiling.py). The local arithmetic and all three tests passed in an independent offline Python execution before registration. This is **mathematical geometry**, not a measured probability of winning games.

## Defined local information model

Exactly two copies of rank t remain before the third-last round. Condition only on residual hand capacities. Sample all unordered pairs of residual *card slots* uniformly, a deliberately **policy-blind** reference measure, NOT the original-deal posterior conditional on public actions. The publicly appointed sole owner plays t if holding any copy, and a nonowner may override only if holding BOTH copies (the H269 private monopoly certificate). Every active nonowner has a non-t alternative to a singleton target play.

With N slots, owner capacity c and other capacities c_s, enumerate all C(N,2) pairs into disjoint cases:

1. Owner holds at least one t: C(N,2) - C(N-c,2).
2. Owner absent and both t cards in the same nonowner hand: sum(s != owner) C(c_s,2). The H269 certificate rescues this subset.
3. Owner absent and t split over two different nonowners: C(N-c,2) - sum(s != owner) C(c_s,2). The defined owner-plus-double rule cannot count t.

| Players; residual capacities | Owner holds t | Private certificate adds | Combined coverage | Uncovered owner-absent split | Vacancies rescued |
|---|---:|---:|---:|---:|---:|
| FOUR; (3,3,2,2), owner short seat 3 | 17/45 (37.8%) | 7/45 (15.6%) | 24/45 (53.3%) | **21/45 (46.7%)** | 1/4 (25%) |
| FIVE; five seats of three | 13/35 (37.1%) | 4/35 (11.4%) | 17/35 (48.6%) | **18/35 (51.4%)** | 2/11 (18.2%) |
| SIX; six seats of three | 16/51 (31.4%) | 5/51 (9.8%) | 21/51 (41.2%) | **30/51 (58.8%)** | 1/7 (14.3%) |

For every owner and every slot-pair allocation in FOUR/FIVE/SIX, the checker independently verifies **at most one target claim** and exact classification.

## Local maximality, carefully qualified

Any nonowner holding a *single* t cannot unconditionally override while the public owner retains the right to play t. Construct two residual allocations with an identical claimant holding one t: in world A the owner holds the other copy and claims it, so the nonowner would collide; in world B another nonowner holds the copy, so the owner is vacant. The three legitimate residual capacity profiles admit both constructions for every nonowner. The chooser must act identically from its own local target-card observation in the two worlds.

This proves an impossibility **only in the stated local information model**, without a stronger public attribution certificate. A particular complete-game public transcript may eliminate world A, in which case a safe publicly authorized singleton fallback could exist. The theorem neither bounds all game strategies nor estimates actual game win probability.

**Cross-disciplinary research hypothesis:** distributed leader-election *safety* and *liveness* conflict here. Public monopoly prevents simultaneous target collision but vacant owners stall counting. Next investigate public-history zero-support evidence that the owner lacks t, then a playable designated backup; alternatively accept a small, explicitly budgeted collision risk to rescue split vacancies. These are untested proposals requiring changed-policy exact Bayesian reconstruction, new paired original-deal trials and strictly untouched holdouts. No three-player calculations.
