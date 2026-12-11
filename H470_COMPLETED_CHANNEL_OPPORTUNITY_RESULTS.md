# H470 completed: abundant two-obsolete-card permutation channels, but not yet a winning protocol

**December 10 Eastern / December 11 UTC 2026.** This mathematical and empirical development experiment was [frozen before outcomes](H470_FROZEN_OBSOLETE_ORDER_CHANNEL.md). It exclusively studies original one-card STANDARD FOUR, FIVE, SIX, correct 30-card three-copy physical deck, full attributable simultaneous rounds. No three-player optimization, no untouched championship holdout.

## Mathematical proof

If a seat possesses two **distinct** obsolete cards a < b < current target t, the sequences (a,b) and (b,a), spread over two consecutive full rounds, yield the SAME required target after EACH round, **provided all other seats' cards in those two rows are fixed**. Every needed rank is >=t; neither obsolete card can affect its singleton count. The same physical cards are consumed after the two rows. A rank-increasing versus rank-decreasing order potentially encodes one bit across those public attributed plays.

[H471 subsequently proved a stronger decoder theorem](H471_PUBLICLY_VERIFIABLE_OBSOLETE_ORDER_THEOREM.md): the two public plays themselves retrospectively certify eligibility. A public target t and two distinct attributable played ranks both <t establish that the sender possessed two distinct obsolete cards at phase start, because there are no draws. An ineligible player therefore cannot generate that signature. Comparing their order decodes 0/1 without any private hand access. Conditional on a recognized designated phase, committed eligible sender and both full rows occurring, this is a **zero-false-positive one-bit signature** with erasures, NOT evidence of globally cost-free no-talk communication.

## Fresh original 900-game census

[Full 4/5/6 original source workflow ALL FOUR JOBS SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48712921714). Each original source job ran **300 distinct previously untouched DEVELOPMENT deals** and replayed complete champion games under unchanged H384, H398, H196 original policies. Eligibility was recorded from each seat's **own private hand only**. Hypothetical two-round physical swap witnesses were verified offline, with independently physically replayed original public games; the same champion played again uninstrumented and the complete histories matched.

At each actually reached round, an *eligible sender position* means a private hand has >=2 distinct ranks below that round's public target, with at least three complete physical turns remaining. These are counts of available opportunities, not count of delivered messages or independent samples.

| Original STANDARD | Champion wins/300 | Games with >=1 eligible sender | Eligible seat-round positions | Fixed-other-actions examples with a third decision still possible |
|---|---:|---:|---:|---:|
| FOUR (seven rounds) | 231 | **270/300 (90.0%)** | **1,622** | **1,616** |
| FIVE (six rounds) | 167 | **191/300 (63.7%)** | **773** | **749** |
| SIX (five rounds) | 67 | **103/300 (34.3%)** | **271** | **264** |
| **Total** | **465/900** | **564/900** | **2,666** | **2,629** |

Every eligible original position admits a physical two-round ordering comparison which preserves both target updates when all other seats' actions are held fixed. In **2,629** opportunities the constructed fixed-other-action branch also leaves at least one further actionable round. This is an **offline existential count**, not a count of profitable, strategically credible signals.

First original examples: FOUR seed 20407940000 round four seat 0 has obsolete pair (2,3) at target 4; FIVE seed 20407950000 round two seat 1 has (3,4) at target 5; SIX seed 20407960001 round two seat 0 has (1,3) at target 5. The alternative orderings and exact two-round target progress were mechanically checked under legal original remaining hands.

Source files: [h470_obsolete_order_channel.py](h470_obsolete_order_channel.py), [H472 captured source archive](H472_CAPTURED_H470_ORIGINAL_RECORDS.json). The separate [H470 skeptic tests](test_h470_obsolete_order_channel.py) exhaustively check two-round rank neutrality for one other seat over all valid targets/rank choices, then test thousands of actual full original decks across 4/5/6. The [H471 additional seven-test mathematical/physical workflow succeeded](https://github.com/udeudeude/solving-count-to-10/actions/runs/48713137501), including exhaustive checks that ineligible hands cannot fake a valid two-round signature.

## Independent archive verification

[H472 independent source-byte, deliberate-tamper and full 900-original-game mirrored audit](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h472-independent-obsolete-census.yml) reconstructs all seat-round eligibility *from complete frozen champion public traces and original physical hands after play*, **without using H470's live observer or opportunity-count implementation**. The source archival record was preserved before verification; audit status is recorded separately and must not be assumed green until the four jobs finish.

## Interpretation and limits

The H466 adversarial indistinguishable-world result established that a teammate's relevant private information can matter to a winning target/yield decision. H470/H471 now exhibit a physically legal, low-rank-order **potential message medium** that is surprisingly common in FOUR and still observed in FIVE/SIX. The decline 90.0% -> 63.7% -> 34.3% could reflect different player counts, different compulsory round horizons, or different champion strategies; it is not proof of a causal group-size effect.

**Crucial gap to playable strategy:** Publicly verifiable order does not make the *two required obsolete plays* harmless relative to what an unmodified champion would otherwise have chosen. Other players may change their next plays after the first observed card; then the frozen-other-actions counting theorem no longer guarantees neutrality. Two full rounds are needed before the bit can be decoded and exploited. A useful follow-up must choose a preagreed sender/phase, handle erasures, freeze or correctly model teammates' intermediate reactions, and communicate strategically valuable private rank facts. It must then win prospective paired original games separately in 4/5/6, not merely encode bits.

**Unorthodox extension to test next:** With k distinct obsolete cards and k consecutive rounds, all k! permutations are conditionally target-equivalent while the public order can convey up to log2(k!) bits, with a public signature proving k distinct initially obsolete cards. Three obsolete cards give six symbols; four give 24. The actual availability of strategically usable multi-round windows is unmeasured here.

No playable advantage, championship promotion or holdout consumption. Qualified champions remain FOUR H384 / FIVE H398 / SIX H196. The seven-day pilot is unchanged.
