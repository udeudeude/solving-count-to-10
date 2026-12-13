# H625 frozen exact first-divergence coverage theorem: how much can an H623-only obsolete-card wrapper ever rescue?

December 13, 2026. Only original STANDARD FOUR, FIVE, SIX. This is a mathematical consequence and independently checked reanalysis of H623's **already captured** 900 games. No new evaluation seeds, no new legal policy wins, no championship holdout use.

## Precise restricted strategy class

Fix one of the qualified champions P and a deterministic privately executable wrapper Q. Both start with the same original physical hand distribution, seat order, public rules and fixed random source. Until their **first different public action**, Q must play P's exact choice unless all H623 conditions hold for its OWN seat: the incumbent's chosen card is already obsolete (value less than current target), its own residual hand contains at least two distinct obsolete values, current target >=3, and round index < CAP[n]-2 (FOUR7/FIVE6/SIX5). Q may choose a different obsolete value when permitted; after the first deviation, allow Q any legal strategy at all, even an optimally informed future rule. A narrower **target-certified** class additionally requires that Q's first changed actor privately hold the currently needed rank.

This is a generous formalization of first-divergence, original-champion-preserving obsolete-alphabet overlays, not ALL possible legal strategies. A wrapper may use prior public history and its own hand, but not another player's private hand; no discussion or cards revealed after dealing. For this upper bound we need only that Q cannot deviate outside qualifying original-path sites before it has deviated once.

## Exact theorem

If the P trajectory on a fixed physical deal contains zero eligible H623 sites, every Q from this restricted class has exactly the same full public trace and success outcome on that deal. PROOF by induction on simultaneous rounds: if trajectories match up to the current public history, each seat has the same residual hand, the same P prescription, and (by absence of sites) no permitted first deviation. Hence all simultaneous rows match, and so does the next target. Base case is the initial deal. For a target-certified wrapper the same proof uses zero sites whose private actor holds target.

Consequently, for each frozen set of H623 deals, the exact **retrospective portfolio-agnostic maximal number of extra wins** for such a Q is at most the number of champion-losing deals with at least one relevant site. This upper bound does NOT guarantee those defeats are recoverable, and permits an unrealistically perfect continuation after divergence. It is a finite *sample-specific intervention-class coverage ceiling*, NOT a universal game-winning ceiling, population performance limit, or legal solver.

## Reproducible falsifier

Read all six literal individual winner/site/target-site flags from [H623 source-verified archive](H623_CAPTURED_VERIFIED_OBSOLETE_ALPHABET.json) and independently reconstruct the 300-deal counts, total rescues allowed, best-case win fractions and first exact seed that fails the trigger. Synthetic tests must establish mask bitwise induction logic (in a small policy-swap simulator), zero-site trace invariance and impossibility of exceeding frozen site counts. Distinguish three categories: all obsolete-wrapper sites, target-certified sites and arbitrary early new policies for which this theorem is irrelevant. Do not mistakenly count multiple player-round sites as multiple winnable games.

**Registered question:** Does the apparently inexpensive H623 signaling resource cover even half of the current champion's failures? Expect it MAY not for SIX; discover exact original sample outcome rather than conjecturing. Evaluate success by mathematical scoping and independent audits, not by promoting nonexistent strategies. A stronger fully legal private/public codebook must eventually be prospectively tested using fresh paired development deals and policy-conditioned beliefs.
