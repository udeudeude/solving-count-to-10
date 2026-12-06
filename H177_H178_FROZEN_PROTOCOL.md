# H177 / H178: silent posterior audit and prospective SIX confirmation

Frozen 2026-12-06, before either new study returned an outcome. Original
30-card one-card STANDARD. This follow-up focuses on SIX, where H176 offers a
small positive developmental signal; FOUR and FIVE remain separately confirmed
H154/H156 champions. Three-player special rules are not evaluated.

## H176 development first, not confirmation

Completed H176 verified Action https://github.com/udeudeude/solving-count-to-10/actions/runs/47667456367 .
Two 600-deal independent ORIGINAL physical cohorts:

- 981600000: H126 144 wins, selective opening with no new terminal planner
  119, selective + *correct complete conditional posterior* 145; opening
  feasibility H126 254, selective 255; exact vs champion 9 rescues, 8 losses.
  First-seat hand eligible 65, actual changed first move 62.
- 982600000: H126 134, selective alone 131, selective + correct posterior 141;
  feasibility H126 260, selective 267; exact vs champion 12 rescues, 5 losses.
  Eligible 65, actual changed first move 61.
- Pooled H126 **278/1200**, selective opening only **250/1200**, selective +
  correct posterior **286/1200**. Exact 21 rescues vs 13 regressions,
  **+8 actual victories = +8 additional physically possible openings +
  ZERO net difference in feasible-but-lost games**. Exact paired p about
  0.2295, unadjusted two-sided, so **NO H176 champion claim**.
  The unoptimized selective-only intervention is **-28** victories,
  30 rescues vs 58 regressions, paired p about 0.00375.
- This exact *accounting identity* suggests the opening's scarce gain could
  be a physical-card effect while posterior-corrected terminal choices merely
  prevent a large conversion regression. It does not prove a causal mechanism.

## H177 audit: surprising counterfactual informational effect

A policy is public knowledge before the deal. Even when seat zero does not
take the exceptional first action on the ACTUAL deal, the counterfactual map
from unseen hands to publicly observable histories differs from H116. Thus the
posterior can change on an apparently identical opening history.

Freeze two independent NEW 300-deal diagnostic cohorts, seeds
**985700000..985700299** and **986700000..986700299**.
Split by whether the actual first-seat first choice changes, as determined
solely by that player's hand. Compare same physical deals under H126 versus
H176 exact. Within the unchanged-first-choice stratum require the first
three attributable public rounds to be identical, then count (a) different
fourth-round actual actions, (b) different exact public codebooks, (c)
different finite original-deal posterior mass on jointly under-cap prefixes,
(d) wins, physical feasibility, and conversion. Any changed prior mass or
codebook with an identical actual opening is a legal *silent
counterfactual-policy effect*, not a hidden-hand disclosure. No promotion
regardless of findings.

## H178 independent championship holdout

H176's own prospective protocol preregistered the untouched cohorts
**983600000..983603999** and **984600000..984603999**, independent
from all listed development and diagnostics. Freeze H176 exact strategy,
H126 comparator, original physical dealing, independent replay samples,
and paired two-sided exact McNemar/binomial test **BEFORE** reading them.
Do not inspect, tune or partially select either block during progress.
Prospective promotion demands BOTH blocks positive, pooled paired exact
two-sided p < 0.01, skeptical and original-engine jobs all green, and
reproducible winner and loser witnesses. Report physical-feasibility and
conversion decomposition separately. If inconclusive, preserve H126.

Hypothesis ledger:
1. Public predeal agreement changes the meaning of silence: a conditional
   action NOT triggered can still alter what another player's observation
   implies about possible hands. Test rather than assuming.
2. H176 may improve only physical feasibility in its developmental sample.
   A different result on new deals would falsify that generalization.
3. A strong numerical feasibility certificate can fail if the group uses
   the wrong likelihood model; compare H176's exact and opening-only arms.
4. Reject H176 if it fails its independent paired holdout, regardless of
   its appealing private subgroup and two positive developmental blocks.

Reproduce H177:
```bash
python -m unittest -v test_standard_four_five_six test_h176_selective_six test_h177_silent_posterior_six
python -u h177_silent_posterior_six.py 985700000 300
python -u h177_silent_posterior_six.py 986700000 300
```
