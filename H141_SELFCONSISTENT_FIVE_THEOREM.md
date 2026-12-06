# H141: an exact, altered-opening physical posterior for FIVE STANDARD

**Prospective study registered 2026-12-06 UTC.** H139 showed that a private, precommitted future-last-copy detour improved full-game FIVE victories when both detour and untouched controls used the *same weak anonymous terminal*; it still lost badly to the current H127 champion. That difference confounds early decisions with the champions' stronger Bayesian terminal. This study repairs the posterior instead of reusing the incorrect historical likelihood.

## Legal support and true prior

Use one-card FIVE original 30-card deals, six physical cards per seat, four rounds of publicly attributable five-card simultaneous moves, and two cards per seat afterward. A deterministic public opening `P(mode)` is fixed before dealing. Allowed modes are untouched and last-copy deferral; the remaining choices may change based only on the seat's own hand, round target, seat index and attributed earlier public cards, never contemporary opponents' selections.

Given just the four-round public prefix, enumerate possible residual private two-card *types* per seat and reconstruct the original six-card rank multiset for that seat by adding its four already revealed actions. A residual pair is admissible only if replaying `P(mode)` on that reconstructed original private multiset exactly reproduces the seat's entire observed action sequence. Only combinations of five admissible private pair types that partition the ten publicly unspent physical cards are globally possible.

Every such full rank allocation has positive integer original physical-deal weight

`W(world) = 6**10 / product(factorial(initial_count[seat][rank]))`

over all five seats and ten ranks, where `6**10=(3!)**10` is the labeled-copy numerator. These weights, not the fictional uniform redeal of ten residual cards, are the correct posterior selection weights conditional on the public prefix and the actual `P(mode)`. The real private physical pair is in the support if the game played according to `P(mode)`, which is independently checked on real source-engine deals.

## Exact common-team optimization theorem

For a publicly reconstructible finite set of worlds, initialize five pair-to-card tables with the legal H139 anonymous terminal policy. Apply two public deterministic seat sweeps. For each proposed pair flip, compute its exact change in total original-deal weighted winning mass given the other seats' current tables, and accept only positive changes. Every accepted flip strictly improves the expected victory mass over *these same physically compatible worlds* and thus the final public common table is conditionally no worse in expectation than the initialized H139 terminal when a plan exists.

At most `cap=5000` distinct rank allocation worlds are enumerated; when more exist, or a public rank already has an irreversible exhaustion certificate, the team consistently falls back to the original posterior-free H139 terminal. This cap and fallback are publicly reproducible, not derived from actual opponent hands. All seats compute identical tables from public history, and each real player selects its action from its own **private pair only**.

This is an expected-value theorem about the **specific altered opening**, not pointwise protection for individual wins, and not a claim that the resulting strategy beats original-opening H127.

## Reproducible studies and independent checks

[Implementation](h141_selfconsistent_five.py) · [original-source skeptical tests](test_h141_selfconsistent_five.py) · [prespecified workflow](.github/workflows/h141-selfconsistent-five.yml).

Fresh paired DEVELOPMENT deal seeds: 899500000 to 899500199 and 900500000 to 900500199; 200 in each cohort. Each physical game is replayed with current H127, untouched H139 anonymous, altered-last H139 anonymous, untouched H141 true posterior, and altered-last H141 true posterior. The same physical hands and attribution, plus original-source replay, are checked. Report before and after exact expected mass, number of skipped large supports, rescues/regressions and observed wins. No untouched independent championship seeds have been inspected or used for selection. **No champion promotion without independent confirmation.**

## Unorthodox hypothesis ledger

**H141a (information and conservation can be complements):** A once-hidden early last-copy deferral can increase attainable total success *provided the late team correctly interprets the information implicit in the deferral*. H139's full-game control showed a possible opening benefit versus the same weak late solver. H141 tests whether the changed opening's own history-conditioned optimal team plan can recover the remaining gap toward H127. A negative answer would suggest that early counting delays or the cap/fallback, not simply the old posterior, are decisive.

Four-player H140 likewise supports its **own** modified opening, and six-player reuse of old opening likelihoods is prohibited. Three-player two-distinct-card variant remains secondary.

**Champions remain** FOUR H129, FIVE H127, SIX H126 until new true untouched independent holdout evidence.
