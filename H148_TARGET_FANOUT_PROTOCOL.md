# H148 registered experiment: decentralized target sponsors (2026-12-06)

## Question

H137's exact offline counterfactual shows that SIX often loses a required rank when all three copies are played together. H138/H143 show that protecting future ranks also sacrifices counting speed. We test the opposite: reduce **duplicate plays of the current target** by preassigning a *rotating small committee* of eligible seats to play it; noncommittee seats attempt to relay the next distinct useful rank.

A public rule, fixed before dealing, designates 2 or 3 consecutive seats starting with `(target - 1 + public_round) mod player_count`. If an unsponsored player's unchanged frozen opening would have selected the current target, that player instead selects an alternate own-hand rank. No deferral is made when only one physical copy of the target can remain, since duplicates are impossible. An unused alternative is preferred over the target if it is obsolete, otherwise the closest publicly not-yet-last future rank. The guarded variant refuses to discard the publicly last copy of any future rank.

Three **prespecified** policies: `pair_relay`, `triple_relay`, `pair_guarded`. A target owner may not physically have the target. This creates a coverage-versus-collision tradeoff, **not** a theorem of improved winning probability. An attempted relay can burn an indispensable future rank and lose a formerly winning game.

## Original-source evaluation

Use the actual one-card `game.play` and original physical `deal`, including FOUR's unequal hands 8/8/7/7 and public attributable simultaneous plays. Policies receive only own hand, public history, current target, and seat. All final-round cooperation for new policies uses the **anonymous** H139 model, *never* a stale Bayesian planner conditioned on different opening actions. Compare each challenger both against the actual independent champion (FOUR H129, FIVE H141, SIX H126), and the same unchanged opening with an identical anonymous terminal (control for posterior advantage).

Two independent developmental cohorts per primary count, each **1,000 paired physical deals**, fixed before results: 4: 914400000 and 915400000, 5: 914500000 and 915500000, 6: 914600000 and 915600000. Six source replay and skeptic jobs are included in [the workflow](.github/workflows/h148-target-fanout-standard.yml). Count completed victories and matched rescues/regressions, public first fatal rank exhaustion, first altered opening and actual physical witnesses. Note this is a multi-candidate DEVELOPMENT search: a favorable exploratory sample does not earn promotion. Later freeze *one* protocol and run untouched independent holdouts before any championship change.

## Wild hypothesis ledger

1. H148a **Few target speakers beat everyone trying to count** by reducing destructive same-round collisions, even though some targets may go uncovered (untested).
2. H148b **Three target speakers beat two** because coverage dominates collision risk (untested).
3. H148c **A target deferral creates longer singleton chains** when another player supplies the target and the detour supplies its successor (untested).
4. H148d **A good opening can look bad with an anonymous terminal**, requiring correctly recomputed changed-policy physical posterior before judging it definitively (known issue, H141 established transfer, current H148 results unknown).
5. H148e A **limited guard** against spending known final future copies may improve the tradeoff despite blocking apparently useful detours (untested).

All three new arms are predeal, own-hand-only, deterministic, and legal. None has mathematical or empirical promotional status as of registration. Three-player two-card play remains secondary and was not sampled.

## Status at registration

Implementations and independent source tests committed. GitHub Actions [H148 development and source verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/47613051914) was queued/in progress when this document was written. **Do not report passing tests or measured victory comparisons until their completed logs are inspected.**

Latest confirmed champions FOUR H129, FIVE H141, SIX H126, nine previously independently confirmed increments.