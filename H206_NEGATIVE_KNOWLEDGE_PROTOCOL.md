# H206 preregistered negative-knowledge test: which person certainly lacks rank one?

**2026-12-06 preregistered before observing H206 results.** Priority: FIVE/SIX STANDARD (one simultaneous public attributable card per active player), plus FOUR unequal-hand source-engine negative control. No THREE experiments.

## Identifiability versus success of *any* holder

After a zero-rank-one-claim H186 opening, exactly THREE of FOUR noncharter players each hold a one. The absent holder is uniformly one of those FOUR, by permutation symmetry of the original physical deal (FIVE noncharter equal capacities 6, SIX noncharter equal capacities 5). Its entropy is exactly **2 bits**. H203's 93% accuracy for selecting **any rank-one holder** is *not* 93% accuracy identifying the sole absent holder. The false inference was identified and documented in [the information-bound note](H205_COLLATERAL_INFORMATION_BOUND.md). H206 corrects this by directly predicting the missing seat, never treating holder hit rate as four-class decoding accuracy.

## Frozen policy and independent seeds

Use the frozen H203 pretrained public likelihood-ratio table, trained only on H203's historical disjoint seed ranges. For each zero-claim H186 first-round public record, compare THREE public-only missing-seat decoders:

1. Fixed lowest outside seat (random baseline in expectation): 25% accuracy.
2. Public lowest discarded numerical rank, tie by lowest seat: simple human-computable heuristic.
3. Lowest pretrained seat/rank log-likelihood ratio (the reverse of H203's successful *holder* selector): a natural Bayesian four-class plug-in decoder.

Negative control: the **highest** pretrained score is predicted as missing, which instead usually predicts a HOLDER. Freeze also the per-seat confusion matrix, overall eligible counts, paired rescues/losses, exact binomial discordance probability, and one-sided Wilson confidence upper bound on conditional decoding error. From genuine four-class error e, Fano gives lower bound **I(M;Y) >= 2-h2(e)-e log2(3)**; use a Bonferroni-adjusted 97.5% one-sided upper error bound for simultaneous claims over FIVE and SIX. Label this a statistical confidence statement under pseudorandom physical-deal sampling, not a formal deterministic theorem about all 30-card deals.

FOUR control: H186's first-round zero-claim state has three outside charter seats, all holding one, so there is NO missing-seat decoding problem; verify that in the original source engine with 8/8/7/7 distribution.

Two NEW independent n40,000 source-engine deal blocks for each: FIVE 1211500000 and 1212500000; SIX 1211600000 and 1212600000. No overlap with H203 training/validation, H204 or H205. Report every block, use no post hoc threshold or hidden labels during live policy. No new full-game champion from this information-only experiment.

## Wild hypotheses and skeptical checks

- **H206-A:** H203's high holder accuracy could coexist with poor missing-seat identification. Real missing-seat decoding is separately measurable.
- **H206-B:** the deliberately lowest public discarded rank might be a better predictor of missing seats than the trained *highest* holder-score candidate.
- **H206-C:** learning who **cannot** help, rather than who can, may provide a much stronger reusable certificate for larger-team protocols.
- **H206-D:** four-class information lower bounds could still fail to predict actual victories, because the public first-round actions consume scarce resources.

No hidden-hand labels are sent to any acting player. FANO statistical bits do NOT imply full-game win probability. Champions FOUR H189, FIVE H188, SIX H196 unchanged at preregistration.
