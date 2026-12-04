# First-round sacrifice of 10 to rescue 1

## A counterintuitive, completely playable SIX-only rule

The BookSix opening assigns the initial target 1 to player 0. Before
dealing, all six players agree: **only** player 0, **only** on the
first round, if holding exactly one 1 and at least one 10, plays a 10
rather than their ordinary BookSix 1. Every other player and every
later round still follows BookSix. This does not require seeing
another hand, speaking after dealing, or choosing two cards. FOUR and
FIVE runs are included strictly as negative-transfer controls.

**The sacrifice is real:** At most six distinct values can be counted
in one six-player round because each active player reveals precisely
one card. Counting 10 from target 1 would require ten consecutive
singleton reveals. Hence this first-round 10 is *guaranteed not to
count*. It is a deliberately sacrificed future card.

## Exact local collision identity

Let K be the number of other players who reveal 1 in the simultaneous
opening. Holding their fixed actions constant, the appointed owner
normally adds their own 1, so the number 1 is unique exactly when
**K=0**. If they instead reveal 10, then 1 is unique exactly when
**K=1**. There is no possible direct contribution by the 10 to
counting the initial target. Thus the effect on the very first
target is determined by the sign of
`Pr(K=1 | own hand) - Pr(K=0 | own hand)`.
This is a theorem about first-round target-1 completion, **not** a
whole-game success theorem. Later counting and the consumption of a
potentially needed 10 can reverse the advantage.

## Discovery, selection and frozen tests

This rule was extracted from a numerical private counterfactual:
SIX seed 145600002 has player 0's private hand (5,10,5,2,1).
BookSix would reveal 1; a model-based best response reveals 10.
On 12,000 additional hypothetical worlds, sampled independently of
the actual deal but **conditioned on exactly that own hand**, forcing
1 won 1,331 games; forcing 10 won 2,189. That is an estimated
+7.15 +/-0.85 percentage point conditional advantage, not an exact
enumeration nor a whole-population estimate. In an independent 50,000
hypothetical-hand sample for the same private hand, K=0 occurred
16,931 times and K=1 occurred 25,446 times.

Then 38 predeclared simple variants were screened on **6,000
paired development deals** (SIX 152600000..152605999), including
gates on one versus two private copies of 1 and various sacrificial
future values. Multiple extreme-value choices tied at 772 wins,
versus BookSix at 724. We froze the **simplest exact-card rule**
(singleton 1 and held 10): 124 rescues/76 regressions,
+0.800 +/-0.462 percentage points (approximate paired 95% half-width).
This is selected exploratory evidence, not independent proof.

A deliberately **unchanged** four/five transfer diagnostic using
the SAME rule was negative: FIVE 1,672 versus baseline 1,753 on
6,000 paired development deals (-1.350 +/-0.632 points), and FOUR
359 versus baseline PluralityRescue 412 on 600 paired development
deals (-8.833 +/-2.622 points). Do not generalize the result to
all player counts; the different target ownership conventions matter.

Before looking at any validation results, the following completely
untouched repository-engine cohorts were frozen: SIX
155600000..155629999 and 156600000..156629999 (30,000
each); separate FOUR transfer diagnostic 155400000..155407999
(8,000); FIVE 155500000..155509999 (10,000). The [GitHub
verification](.github/workflows/target-yield-six.yml) independently
audits one-card-attribution, physical replay, unequal 4-player
hand sizes, exact first-round specialization, preserved rescue/loss
seeds, and paired counts with approximate uncertainty.

**Interpretation rule:** promote only with independently replicated
paired evidence. Even a confirmed six-player gain over the BookSix
simple opening is NOT a new computational champion unless it defeats
the already independently confirmed BestValueFourthSix (20.783%)
on directly paired hands. Attaching that Bayesian endgame to a
changed first round without revising its prior-action posterior is
mathematically invalid.
