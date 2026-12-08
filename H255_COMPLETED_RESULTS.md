# H255 complete: strict information non-dominance despite more truthful, free signaling

[**Independent original-engine verification passed**](https://github.com/udeudeude/solving-count-to-10/actions/runs/47978004060): all skeptical standard one-card tests and H255 constructive tests, plus the standalone [exact checker](h255_information_nondominance.py). [Formal theorem with limitations](H255_INFORMATION_NONDOMINANCE_THEOREM.md).

For **each** FOUR, FIVE, SIX STANDARD original deck, the source constructs THREE complete legal 30-card physical allocations with the same attributable first-round play, and independently replays to public target 3. At that point the sender uses a single agreed private-only baseline "play 2 when present, else 1, else lowest". The three worlds yield:

| Sender world | Holds 3 | H251 actual rank | H253 actual rank |
|---|---:|---:|---:|
| A | Yes | 2 | 1 |
| B | No | 1 | 1 |
| C | No | 2 | 2 |

With an equal-weight hidden-world prior on A/B, the sender's **fully visible card identity** carried 1 bit under H251 (2 versus 1) but **0 bits under H253** (1 in both). With an equal-weight prior on A/C, H251 carries 0 bits (2 in both), H253 1 bit (1 versus 2). The immediate numeric count and expenditure of future-useful cards are unaffected by either change.

This is an exact **counterexample** to interpreting H253's numerical increase in true messages as universal Blackwell information dominance. It does not claim that full public histories across opponents in the normal game have that same posterior, nor does it claim any actual game victory. H254 empirically measured small positive pooled marginal information in six naturally selected champion cohorts, but pooled marginal information cannot rule out the exact local reversal proved here.

**Practical conclusion:** optimize information VALUE under the receiver's public conditioned posterior, not true-signal quantity, and validate with complete paired 4/5/6 original game wins. No new champion.