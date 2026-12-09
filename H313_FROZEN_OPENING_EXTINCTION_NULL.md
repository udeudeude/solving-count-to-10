# H313 prospective exact extinction null and ALL STANDARD champion opening census (2026-12-09)

## The strange hypothesis

A larger simultaneous group amplifies three-copy rank annihilation faster than linearly, **even with a perfectly uncoordinated random discard policy**. First prove the exact null, then quantify how much each actual champion changes its catastrophic first-round behavior in exchange for immediate progress. H304's retrospective fatal-rank outcomes suggest early exhaustion is crucial for FIVE/SIX, but we must not confuse local proxy success with complete-game victory.

One frozen ORIGINAL 30-card STANDARD physical-deal cohort of **10,000 entirely new development seeds per count**: FOUR starts `2613130400`, FIVE starts `2613130500`, SIX starts `2613130600`, consecutive seeds. This is a **first-round diagnostic, not a whole-game championship challenge**. Per deal compare actual incumbent H262/H216/H196 privately executable first decisions with uniformly random (one own physical card per active seat), on the same original physical deal. Random control uses seed+20,000,000; champion seed+10,000,000. Observe rank1 unique, rank1 collision, three-copy loss of any future rank2..10, rank1 plus future protection, any triple loss, and paired discordances. Independent original-game replay verifies twelve complete game traces per count and every simulation checks original one-card attribution. Full counterfactual original hands are used solely to AUDIT, never passed into any player policy. FOUR retains 8/8/7/7 unequal hand lengths and last-round inactive seats; FIVE/SIX have equal hands.

## Exact theorem, before looking at empirical outcomes

For `n` equal to FOUR/FIVE/SIX, independent uniformly random one-card selections conditional on a uniformly shuffled original deck yield an unconditionally uniform `n`-subset of the 30 *labeled physical card identities*, **even in FOUR where hands have unequal sizes**. Positions are constrained to one selected position per seat and are **not** a uniform subset of the thirty position indices. Conditional on ANY permitted positions chosen independently of card labels, uniformly shuffled card identities occupy them exchangeably, proving the uniform rank-sample law. *(Post-outcome editorial precision correction on 2026-12-09; the pre-outcome seeds, tests, theorem formula, decision rules, and outcome gates were unchanged.)* Hence the exact chance some not-yet-counted future rank2..10 is totally lost in the opening is:

```
sum_{j=1}^{floor(n/3)} (-1)^(j+1) C(9,j) C(30-3j,n-3j) / C(30,n).
```

The first term, 9*C(n,3)/C(30,3), is the expected NUMBER of wholly lost future ranks, not the probability if n=6; a six-player opening can exhaust TWO ranks simultaneously. For SIX subtract `C(9,2)/C(30,6)`. Conditional rare-event frequencies in a 10,000-deal random cohort have sampling uncertainty; the exact values are proved combinatorially and independently checked using **rank generating polynomial coefficients**. We also preregister exact `Pr(rank1 uniquely counted)`, `Pr(any rank triple)`, and `Pr(rank1 unique AND no future triple)`. Evaluate the empirical random control against exact probabilities, with a generous seven-standard-deviation bug sentinel.

## Interpretation gates

No policy change, no later-round posterior recalibration and **NO complete-game victory claims** follow from this experiment. A champion's higher first-round future extinction rate can be a rational price of much higher early progress, not automatically an engineering defect. New challenger protocol would have to jointly optimize *both*, faithfully recompute the changed-original-opening public-history posterior, and pass fresh paired WHOLE-GAME tests. Any future research on three-player two-card variant remains secondary.

[Source](h313_opening_extinction_null.py) | [independent skepticism](test_h313_opening_extinction_null.py) | [original source workflow](.github/workflows/h313-opening-extinction-null.yml).
