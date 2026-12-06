# H199 preregistration: does the third hypothetical SIX optimization sweep matter?

Registered 2026-12-06 **before** seeing H199 seed results. FOUR/FIVE/SIX original one-card engine invariants are independently rechecked, but only SIX is subjected to strategy optimization. No THREE computation. H198 independent 12,000-game holdout is completely disjoint and frozen; H199 must never be used to retrospectively select an H198 candidate.

## Question and legal strategy

H196 combines five distinct public starting tables and two opposing seat-optimization orders with exactly **two** coordinate-ascent sweeps per start at the fourth round. H199 repeats the SAME deterministic ten initializations, but performs **three** sweeps. Its opening and fallback are the frozen H126 strategy. Its posterior remains the original 30-card labeled-deal measure conditioned on three rounds of simultaneous, attributable observed plays. Every seat's real action is a function of only its own remaining two cards and the shared public history. No actual opponent hand, after-deal conversation, or sequential play.

**Mathematical prediction (restricted):** because every accepted coordinate flip has strictly positive expected team gain, a third sweep must not reduce conditional exact expected victory mass at a fixed public history. That is *not* a proof that an individual original deal is won, or that a finite paired sample will be favorable. It is possible the extra sweep never changes a table.

## Frozen developmental experiment

Run seeds **1070600000..1070600399** and **1071600000..1071600399** as independent 400-deal blocks. On each physical SIX hand distribution, compare H126 frozen baseline, H196 two sweeps, H199 three sweeps, and audit independent replay. Measure (a) actual full-game victories and paired rescue/regression, (b) number of public positions with strictly improved conditional expected mass, (c) average exact conditional objective gain, (d) counterexamples where physical outcome worsens. No champion promotion based on these developmental blocks, irrespective of results. Require new untouched prospective holdouts if improvement appears credible. The complete mainline test suite must be checked independently of dedicated tests.

## Wild hypotheses ledger

- **H199-A:** The extra hypothetical round of planning could escape a coordination bottleneck even though actual card play is still simultaneous. Test by exact score, not by rhetoric.
- **H199-B:** Greater exact expected payoff might improve almost no actual games because the first three rounds have already irreversibly exhausted important ranks.
- **H199-C (deliberately uncomfortable):** More computing can yield *worse realized paired results* on development seeds despite a nondecreasing correct Bayesian objective. This is a sampling-vs-conditional-expectation distinction; record every regression rather than deleting it.

SIX H126 remains confirmed until the preregistered H198 12,000-deal promotion gate is evaluated. FOUR H189, FIVE H188 confirmed. These counts and the 13 historical promotions were established before H199.
