# H614 frozen before source outcomes: pooling public ownership graphs versus preserving obsolete-only substitutions

**December 13, 2026.** FOUR/FIVE/SIX STANDARD research only, 3-player two-card secondary. No results are claimed by this document. The physically original thirty-card deck has exactly three copies of ranks 1..10. Simultaneous one-own-card plays by all active seats, publicly attributable rows, no postdeal communication, original FOUR seven full rounds and two unplayed cards, FIVE six, SIX five.

## Competing hypotheses

1. H611 source-conditioned weighted maximum-cut authorization uses only 27/39/47 split-holder observations on FOUR/FIVE/SIX training distributions, divided among 4/5/6 public-source seats. Separate graph optimization may overfit. Pooling all training split-holder observations into one graph may improve out-of-sample game results.
2. Even an accurate near-term authorization cut can destroy later needed ranks. A constrained **obsolete-only** target withholding strategy that refuses to substitute any future rank when the champion originally chose the target may improve complete-game success while decreasing instantaneous target uniqueness.
3. Both strategies may fail. More flexible signaling is not automatically useful when the effective information channel has very few informative training events.

## Preregistered samples, strategies and decisions

Reuse **only previously frozen H611 TRAINING** original seeds, not H611's already revealed test outcomes: FOUR 20611140000-20611140199; FIVE 20611150000-20611150199; SIX 20611160000-20611160199. New, disjoint untouched development blocks of 200 original physical deals each are FOUR 20614040000-20614040199 and 20614140000-20614140199; FIVE 20614050000-20614050199 and 20614150000-20614150199; SIX 20614060000-20614060199 and 20614160000-20614160199. They are development, **not virgin championship holdouts**. TWO independently registered blocks per count, never tune on either block.

All counts: preserve original champion plays, independent 30-card replays and inspect offline physical split-holder states only at the previously specified penultimate observation point. Compare expected one-row target uniqueness of parity, source-conditioned and pooled training cut, distinctly labeled as **surrogate** outcomes.

FIVE and SIX: full actual paired games for champion H398/H196, H609 parity, H611 source-conditioned learned cut, pooled single global cut, and global cut with strictly obsolete-only replacement. Preagreed public masks trained once on the fixed H611 train block. Before own play, each player sees only its own hand, target, history of public attributed rows and fixed agreed policy. Never inspect opponents' hidden hands. All modifications occur in the penultimate row and leave champion's entire earlier public history exactly unchanged.

**Obsolete-only definition:** Authorize private monopoly of both unseen current-target copies from own hand; otherwise use pooled public permission mask. If the champion itself wanted to play target but the seat is not permitted, withhold only by substituting an actually held card below target. If no obsolete card exists, keep champion's target. If permitted and owning one target, play target; all other cases retain champion. Independently replay every physical card and counting outcome, compare exact paired rescues/regressions and report uncertainty separately per count and block.

FOUR stays *observational only* since changing H384's penultimate row without rebuilding its exact final-round policy-dependent Bayesian posterior would invalidate strategy inference. Do not silently transplant its original final posterior.

## Promotion gate and scientific caveats

Require BOTH new development blocks positive, multiplicity-conscious strict adjusted paired p < 0.005 for the nominated strategy, and then an independent untouched qualification holdout before promotion. Log failures and per-seed flags as well as any successes. No generalized inference from first-row uniqueness alone.

A distribution-free union/Hoeffding bound for a K-cut fixed-class learner trained on N independent eligible observations from one source is deviation at most sqrt(log(2K/0.05)/(2N)) with confidence 95%, assuming identically distributed independent observations. It becomes nearly vacuous at N around eight and is a caution, not a proven impossibility of source learning. History-conditioned posteriors can be informative beyond H613's artificial uniform random-exposure model. H611, H609, H613 and H446 prior work acknowledged. Unorthodox hypothesis: *simplifying a coordination codebook may increase legal win probability because it frees sample information and future cards*. Historical seven-day pilot Dec2-8 must not be retroactively scored on this experiment.
