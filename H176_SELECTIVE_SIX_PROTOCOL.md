# H176 frozen selective SIX policy: public posterior conditioned on conditional opening

2026-12-06. All work original one-card STANDARD. FOUR/FIVE remain equal priority
research accounts of the broader pilot; this specific experiment targets SIX's
larger-group decentralized-conversion bottleneck. No THREE.

## Posthoc exploratory source and rule

H174 separately played legal H126, H172-learned-exact and H172-far-exact
full original physical games on two disjoint 500-deal SIX cohorts. Its
own-hand feature **('high', 0, 1)** (baseline first choice above rank 3,
the first seat has zero rank-1 cards and has at least one future duplicate)
was associated with the largest consistent descriptive learned-exact
advantage: 20 learned actual victory rescues versus 7 regressions among
110 subgroup deals, cohort nets +5 and +8, pooled 33 wins vs H126 20.
Across ALL 1,000 H174 deals, however, learned's gain was +24 and the older
H172 independent developmental 1,200 deals favored H126 by 26. Thus
the subgroup is DISCOVERY DATA, not confirmation of general improvement.

Freeze this ONE simple rule: when seat zero's initial own hand and its
H116 baseline first action satisfy ('high',0,1), play its highest
**singleton** instead; otherwise play the unchanged H116 first move.
All other seats and the second and third rounds use H116's frozen
own-hand-and-public-history policy. The first three rounds are announced
as ONE deterministic conditional policy in advance. Nobody may consult
another player's cards or communicate once hands are dealt.

At the fourth round, **every seat independently reconstructs** the same
finite original-30-card-labeled-deal posterior given the new whole
conditional policy and three public attributed rounds. Two passes of
exact weighted public contingent-codebook optimization (cap 10,000
hypothetical rank allocations) are used; if capped, revert to the
same new policy's legal original two-card reference, NOT the old
H126 posterior and not an oracle. This is a genuinely playable strategy
with information available to every player from their own two remaining
cards plus public history.

## New and untouched evaluation

Skeptical original-game, 4/5/6 foundational, legality and posterior
checks must pass first. Then two independent n600 exploratory original
SIX deal cohorts: **981600000..981600599** and
**982600000..982600599**, never used to choose H176.
Three playable arms: H126 confirmed champion; new selective opening
with ordinary compatible fallback; and the same new selective opening
with correct public original-deal posterior optimization. Score full
ACTUAL legal source game wins, opening exact physical feasibility
(outside agents only), paired rescues/regressions, 95% approximate paired
uncertainty, exact posterior coverage and seed witnesses. All three
policies replay the SAME original physical hands.

No H176 promotion on these developmental data. Reserve untouched
**983600000..983603999 and 984600000..984603999** for a prospective
independent confirmation if the developmental effect is genuinely
promising. Do not select from these holdouts during exploration.

## Unorthodox hypotheses ledger

1. A globally unsuccessful opening intervention can be desirable only
   when certified by predeal *PRIVATE* hand features. It is not enough
   to evaluate a counterfactual using opponents' real hidden cards.
2. Conditioning on a privately selected opening changes the meaning
   of the public attributable history for ALL hypothetical hands, even
   on deals where no alternative action was made. Accordingly the H172
   learned posterior must NOT be reused in H176; a new exact posterior
   is mandatory.
3. A public conditional policy may cause *new posterior cap failures*
   or globally counterproductive changes on the unchanged subgroup.
   Training gains on H174 do not bound H176's resulting win rate.
4. If H176 fails despite this explicit actual-win subgroup selection,
   prioritize a multi-seat public team-belief coordinator that jointly
   optimizes early and late contingent policies, rather than more
   first-seat card-sacrifice variants.

Reproduce after dedicated jobs:
```bash
python -m unittest -v test_standard_four_five_six test_h176_selective_six test_h122_physical_posterior_six
python h176_selective_six.py 981600000 600 --audit 5
python h176_selective_six.py 982600000 600 --audit 5
```
