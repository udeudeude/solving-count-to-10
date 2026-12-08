# H289 FIVE original-deal 800-game portfolio test: no proven victory improvement

**2026-12-08.** [Frozen pre-outcome charter](H289_FROZEN_FIVE_CODEBOOK.md) · [implementation](h289_five_codebook.py) · [independent skeptical tests](test_h289_five_codebook.py) · [all THREE corrected original-game workflow jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48141625923).

The actual-live H289 FIVE candidate leaves the H216/H188 preagreed opening and original-deck Bayesian likelihood unchanged and expands the exact terminal optimization initializations/orders from 6x2 to 9x4, preserving every H216 search run as a subset. It includes unusual private rank-phase and seat-gap response codebooks. The live policy sees only the attributable public first four rounds and its own remaining two cards, never any actual opponent's hidden hand. The [initial workflow run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48141533939) failed a **diagnostics-only** three-value return unpack in `cohort` after encountering a first eligible prefix. Commit [a1b9996](https://github.com/udeudeude/solving-count-to-10/commit/a1b9996178069c1a269e6d9db4c905d21c9c93ff) corrected that unpack only, with no policy or frozen source seeds changed. The identical cohorts then completed and passed physical replay.

| Frozen original seed | Games | H216 wins | H289 wins | Rescues / regressions | Changed traces | Eligible final public prefixes | Strict original-posterior gains |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2035891100 | 400 | **214** | 212 | 1 / 3 | 32 | 376 | 27 |
| 2035991100 | 400 | 219 | **220** | 4 / 3 | 30 | 371 | 28 |
| **Pooled** | **800** | **433** | **432** | **5 / 6** | **62** | **747** | **55** |

Exact paired two-sided p=**1.0** (eleven discordant complete games). Development blocks have signed changes -2, +1; both-positive and p<.01 registration gates FAIL. No independent virgin holdout, no H289 champion promotion.

Counterexamples suitable for replay, with physical original-deal initial seeds:
- Block A first H289 regression **2035891106**, first rescue **2035891441**.
- Block B first H289 regression **2035991263**, first rescue **2035991236**.

Substantive distinction: an exact conditional scoring model found strictly higher population posterior score on 55/747 eligible first-four-round public histories, with sum **2.5389544754737567 expected extra wins per 800** conditional on their sampled prefixes (a 0.317 percentage-point expected improvement if correctly weighted) although the finite actual sample produced one fewer success. This is NOT statistically confirmed improvement, nor evidence that a sound expected-value calculation necessarily harms population success: the discrepancies are sample fluctuation unless the original posterior and physical payoff assumptions are wrong. Independent skeptics (3/3 PASS) audited 30 further eligible original-deck prefixes (3 strict gains), no actual opponent-hand leaks, all one-card public identities and opening equality.

SIX H196 and FOUR H262 unchanged. No THREE computation.
