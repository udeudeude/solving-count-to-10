# H206 completed: identify the SINGLE rank-one nonholder, not merely ANY holder

**2026-12-06. All THREE independent GitHub Actions jobs passed**, including original-game skeptical tests and two disjoint 40,000-deal validation blocks for FIVE and SIX, plus FOUR unequal-hand control. [Fully successful run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47735941924). [Prospectively frozen question and seeds](H206_NEGATIVE_KNOWLEDGE_PROTOCOL.md), [source](h206_negative_knowledge_standard.py), [7 passing skeptic tests](test_h206_negative_knowledge_standard.py).

## Crucial distinction exposed

A first-round zero claim under H186 means exactly THREE of FOUR outside-charter players have one. A guess of **any holder** is correct by chance 75% of the time. But actually identifying the sole **missing** holder is a FOUR-class problem with a 25% chance baseline. The earlier 88–93% trained *holder* success rate is NOT 88–93% missing-seat identification. Treating it that way leads to a false information-theoretic claim.

H206 used H203's UNCHANGED model trained on entirely separate physical seeds; it did not fit to the new evaluation labels. Only the first round's publicly attributable card ranks were supplied to the decoder. The missing-seat truth was used in this **offline auditor only**, not an acting player's decision.

## 160,000 NEW independent physical deals

| STANDARD, zero-claim cases | Fixed absent-seat guess | Lowest visible collateral rank | Trained smallest holder score (missing-seat guess) | Intentionally wrong largest holder score |
| --- | ---: | ---: | ---: | ---: |
| FIVE, **17,135** cases / 80,000 deals | 4,183 (**24.41%**) | 5,568 (**32.49%**) | **6,335 (36.97%)** | 2,090 (12.20%) |
| SIX, **9,801** cases / 80,000 deals | 2,497 (**25.48%**) | 4,272 (**43.59%**) | **4,530 (46.22%)** | 709 (7.23%) |

**Matched original-deal inference**: FIVE trained minus fixed **+12.56 percentage points**, with 5,213 rescues / 3,061 losses, numerically evaluated exact discordant-binomial p≈4.93e-125. SIX **+20.74 points**, with 3,710 / 1,677, p≈6.76e-173. Both independently frozen 40,000-deal blocks for each count favored trained decoding. Trained also beat simple lowest-rank decoding in both: FIVE 3,683/2,916 discordances (p≈3.73e-21); SIX 1,535/1,277 (p≈1.24e-6). Conversely, using the *best-holder* score as a missing-seat guess performed far below 25%, exactly as the direction-of-evidence test predicted.

**Independent four-player control:** FOUR has three outside-charter seats and zero first-round claims means **all three hold a one**; there is no unique missing seat. Original 8/8/7/7 simulator passes; in a 1,500-deal source audit there were 136 such zero-claim worlds, all satisfying the deterministic implication. No THREE-player variant involved.

## Information-theory result, with correct scope

The mathematical starting point is **exact**: under zero H186 claims in FIVE/SIX, the missing seat is symmetric among FOUR outside-charter equal-capacity seats, so H(M)=2 bits. For a TRUE four-class absent-seat decoder of conditional error probability e, Fano's inequality gives

    I(M; public first-round plays) >= 2 - h2(e) - e log2(3).

The newly *observed* trained missing-seat error rates imply plug-in information lower bounds FIVE **0.05057 bits** and SIX **0.15173 bits**. Using a two-count Bonferroni-adjusted, one-sided 97.5% Wilson upper limit on error in each pooled sample produces **conservative illustrative statistical lower bounds** FIVE **0.04486 bits**, SIX **0.13855 bits** under independent random physical-deal sampling. These are lower bounds, NOT estimates of total information and NOT deterministic confidence statements about pseudorandom seeds. A separate sound anti-label inequality from chosen-holder error gives another lower bound, as documented in [H205 information note](H205_COLLATERAL_INFORMATION_BOUND.md). Never apply a four-class Fano formula to *any-holder* accuracy.

Witnesses of correct trained-versus-fixed rescue and error: FIVE seed **1211500000** rescue versus **1211500052** regression; SIX seed **1211600024** rescue versus **1211600007** regression. Explicit negative-control wrong-way regression at SIX 1211600001.

## What we now know and don't

- **Proved:** four equiprobable missing-seat possibilities conditionally on the H186 zero claim; no such FOUR-player ambiguity.
- **Strongly replicated empirical result:** public collateral ranks reliably improve missing-seat identification, and pretrained scores are better than a simple lowest-discard rule.
- **Surprising limit:** even the learned model identifies the missing player in only 37% of FIVE and 46% of SIX zero-claim cases. Its 88–93% accuracy at selecting *any holder* is a misleading proxy for precise negative knowledge.
- **Unproven:** whether a joint Bayesian missing-seat decoder, intentional public signaling, or avoiding the nonholder leads to more ACTUAL complete-game victories. Exact missing-seat decoding is information research, not strategy promotion.

Next unorthodox test: deliberately encode the *identity of the sole nonholder* into expendable collateral choices using a predeal distributed zero-error source code, and quantify resource destruction before any full-game promotion. Another path is a joint four-class decoder using cross-seat physical deck constraints rather than independent per-seat likelihood ratios.

**Champions unchanged FOUR H189, FIVE H188, SIX H196**, fourteen historically confirmed actual-game improvements. No new guarantee or actual-win champion.
