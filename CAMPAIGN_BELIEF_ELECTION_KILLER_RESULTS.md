# December 13: nonlinear physical-belief election rejected by complete games

**Outcome-gated verdict: KILL this architecture. Zero new champion improvements.** This is an explicitly failed, legal decentralized FOUR/FIVE/SIX STANDARD protocol, not a new theorem or a championship candidate. The fixed December 20 expiry and untouched championship qualification cohorts are unchanged.

## Distinct hypothesis and prior art

A nonlinear policy computed the exact first-row **physical-card hypergeometric marginal** for how rank copies might be distributed among teammates, then estimated the benefit of playing a rank from the probability that no other nominated or private-double claimant would play it. Roles and thresholds were fixed before dealing. A small centralized offline grid selected complete-game parameters; each deployed seat used only its own cards, the public target, attributed past plays and its predeal seat. This differs from the previously killed linear 14-feature actor, but is *not* an exact teammate **action** posterior. After the first row the count marginals explicitly ignore the policy-dependent evidence of previous actions.

Prior art includes H340's learned public nominee chart, H196/H384/H398's correctly conditioned endgame planners, H364/H365's coordinated-codebook barriers, and H438's failed paired terminal improvements. No invention of nomination, offline codebook learning or hypergeometric conditioning is claimed.

**Development-only training:** Eight frozen settings per count (phases 0/1, spans 2/4, thresholds 0/.3, high filler); 60 FOUR or 150 FIVE/SIX original 30-card exploratory complete games per setting, seed starts 20700110000/20700120000/20700130000. Selected phase0, span4, threshold0 for FOUR and threshold .3 for FIVE/SIX. Development/validation seeds were never used for selecting these settings.

## Independent two-cohort original complete-game development (600 per variant)

Two separately frozen 300-deal cohorts per count, never reused to choose parameters. Every actual round independently reconstructed from physical hands, seat attribution, exact count progression and legal **FOUR7/FIVE6/SIX5** horizons. Physical deck is the original three copies each of ranks1..10, FOUR8/8/7/7 with two never played. The single legal model is used for both strategies.

| Count | Belief election | Lowest-card control | Paired rescues / regressions | Exact two-sided p |
|---|---:|---:|---:|---:|
| FOUR | **143/600** | 67/600 | 125 / 49 | 7.59e-9 |
| FIVE | **31/600** | 12/600 | 31 / 12 | 0.00540 |
| SIX | **10/600** | 8/600 | 10 / 8 | 0.81453 |

These positive FOUR/FIVE comparisons against a weak **lowest-card** control do *not* indicate champion improvement.

## Prospectively frozen, genuinely paired champion killer

Two **new**, disjoint cohorts of 30 original physical deals for EACH count, 60 complete same-deal comparisons to the actual independently qualified H384/H398/H196. This is deliberately a cheap killer, **not** a championship qualification study. Same-rank public plays and all residual cards are independently checked by \`independent_replay\` in addition to the policy-independent original-game audit. A fresh H398 stateful policy is constructed for each deal. All three remote jobs passed.

| Count | Belief election | Qualified champion | Rescues / regressions | Exact paired two-sided p |
|---|---:|---:|---:|---:|
| FOUR | **11/60** | H384 **51/60** | 0 / 40 | 1.82e-12 |
| FIVE | **4/60** | H398 **31/60** | 2 / 29 | 4.63e-7 |
| SIX | **2/60** | H196 **15/60** | 1 / 14 | 0.00097656 |

Block results: FOUR (6 vs26; 5 vs25), FIVE (1 vs21; 3 vs10), SIX (2 vs6; 0 vs9). This is decisive evidence to reject the tested charter, **not** an impossibility result about stronger nonlinear or Bayesian team learning.

## Epistemic finding

A mathematically exact **rank-occupancy** marginal is not an accurate teammate-action model. Across the frozen two 300-deal original blocks, mean predicted probability that a particular seat had **no other rank-one nominee/duplicate claimant** versus the actual probability no other seat played rank1 in the first row was: FOUR **0.2891 predicted / 0.3025 observed**, FIVE **0.3531 / 0.3297**, SIX **0.4129 / 0.3717**. The first quantity is an election-chart hypothetical, not a truly self-consistent prediction of the actual adaptive policy. These descriptive diagnostics are correlated within each deal and **cannot alone causally explain** the large win gap. The complete-game paired champion results are the actual rejection criterion.

**Decision:** close this entire first-order occupancy-to-rank-election family; do not tune its spans, phases, weights or filler rules. A worthwhile different attempt must model **the full known teammate policy and original-card public-history likelihood**, jointly optimize complete-game actions and retain legal private inference, preferably extending a strong incumbent rather than restarting with a poor charter. Do not repeat the already settled H586 open-hand existence proof. Require champion-proximate legal paired evidence by the December 16 checkpoint; otherwise recommend early pause.

## Reproduction and verification

- [Policy](campaign_belief_election.py) · [two-cohort original source/audit](campaign_belief_election_development.py) · [physical skeptical tests](test_campaign_belief_election.py)
- [All four development/skeptic GitHub jobs SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/49142434727)
- [Small 2x30 all-count paired champion source](campaign_belief_election_champion_killer.py) · [all three original-physical champion jobs SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/49142510360)

All original-deal winner bytes are printed by the source jobs as reproducible per-cohort hexadecimal flags. Neither the original Dec2-8 seven-day pilot nor untouched championship qualification was rescored or consumed.
