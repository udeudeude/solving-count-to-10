# H208 complete: public rank-resource fusion did not improve SIX actual victories

**Completed 2026-12-06** on the frozen, previously committed protocol [H208_FUSED_RESOURCE_PROTOCOL.md](H208_FUSED_RESOURCE_PROTOCOL.md). All three original-game GitHub jobs passed [verified action](https://github.com/udeudeude/solving-count-to-10/actions/runs/47741829335), including all eight dedicated original FOUR/FIVE/SIX skeptical tests. Original complete-game physical deals, one public attributable card per seat each round; TWO fresh, separately seeded n400 SIX cohorts. No opponents' unplayed cards enter live play. A different original-deal Bayesian posterior is used for each altered opening.

| SIX actual wins, paired same physical deals | Cohort A (400) | Cohort B (400) | Pooled (800) |
| --- | ---: | ---: | ---: |
| H196 confirmed champion | 92 | 84 | **176 (22.00%)** |
| H205 public trained with coherent ending | 107 | 95 | **202 (25.25%)** |
| H208 trained +0.35 × (discarded rank-6), favor high | 109 | 92 | **201 (25.125%)** |
| H208 trained -0.35 × (discarded rank-6), favor low | 106 | 94 | **200 (25.00%)** |

**Independent two-sided exact paired checks** (sum of discordances from both jobs; verified with independent integer binomial test):

| Contrast | Rescued / regressed | Gain in actual wins per 800 | Exact paired p |
| --- | --- | ---: | ---: |
| H208 high vs H196 | 102 / 77 | +25 (+3.125pp) | 0.07254 |
| H208 low vs H196 | 101 / 77 | +24 (+3.000pp) | 0.08443 |
| H208 high vs unchanged H205 trained | 3 / 4 | -1 (-0.125pp) | 1.0000 |
| H208 low vs unchanged H205 trained | 2 / 4 | -2 (-0.250pp) | 0.6875 |

The apparently large raw gain over H196 is largely shared with the preexisting H205 learned challenger. Neither H208 modification improves that frozen parent. The H208 high signal changed the first-three-round public opening relative to its trained parent in just **10/400** and **14/400** deals; low changed it in **7/400** and **11/400**. A stronger numerical slope could change more positions, but that is an untested different policy and cannot be relabeled as H208 success.

**Negative result:** two additional model perturbations failed to improve the parent in either direction; their small observed effects make tuning an arbitrary numerical weight a poor use of future computing. Neither qualifies for champion promotion. Confirmed champions FOUR H189, FIVE H188, SIX H196 remain, with fourteen historical independent true-win promotions. The pooled H205 advantage over champion here is developmental and NOT an independent confirmation of H207's rejected candidate, because H208 was not preregistered as a H205 promotion holdout and H207's conflicting blocks remain valid.

### Concrete saved witnesses

- Favor-high and favor-low rescue vs H196: physical seed **1248600004**, and a loss vs H196: **1248600029** in cohort A.
- In B, both favor-high and favor-low rescue vs H196 at seed **1249600007**, and loss at **1249600008**.
- Genuine altered-vs-trained opening counts are small; a change to early public history requires using H208's own correctly conditioned posterior, which the source implements and tests.

### Hypothesis ledger outcomes

- H208-A favor low helps preservation: **not observed on actual wins** relative to learned parent.
- H208-B favor high helps: **not observed** relative to parent.
- H208-C changed histories can lead to different policies: **verified by policy construction; empirical opening changes rare**, no benefit established.
- H208-D neither beats independently confirmed champion with adequate evidence: **not rejected** (both nominal gains are inconclusive).
- H208-E cohort heterogeneity persists: **open**; H208's 400-size blocks do not settle H207's cross-cohort variation.

### Next: active signaling, not passive score polishing

[H209 preregistration](H209_ACTIVE_PARITY_SIGNAL_PROTOCOL.md) tests changing the first-round *public collateral message itself* to express a private rank-one possession bit, then assesses resource destruction across FOUR/FIVE/SIX. Unlike H208 this is a qualitatively different information channel. It must not be confused with a logical certificate when preferred parity cards are absent. Only a new coherent Bayesian terminal plus independent actual-win confirmation could qualify for champion status.
