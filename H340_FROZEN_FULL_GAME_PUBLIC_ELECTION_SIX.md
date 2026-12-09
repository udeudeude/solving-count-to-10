# H340: turn H335 public first-card election into an actual legal SIX full-game strategy

**Prospective registration 9 December 2026, before any full-game candidate data.**

H335 demonstrated on **60,000 independent SIX original shuffled deals** that a prelearned nominee based on the rank of each seat's publicly revealed first card obtains a unique potential target claimant **26,899 / 41,715** eligible openings, compared with **24,203 / 41,715** from the simpler target-seat-only prior (paired net +2,696, p=1.49×10⁻⁹⁷). This is a local **potential** claimant metric, not a count to 10 completed-game victory. Earlier H331 used a cyclic nominee and won 146/600 vs H196's 133/600, not statistically different (p=.375). H340 must test whether a better public elector actually translates into more wins despite downstream resource damage.

## Frozen rule and original 30-card inference

[H340Opening](h340_learned_public_nominee_six.py) uses:
1. SIX 5-card hands of original 30 cards; first one-card simultaneous round exactly H317's duplicate/cyclic rank firewall, preserving H335's training distribution.
2. Round TWO: from attributable first public row and target, if exactly TWO target copies are already spent, their sole surviving owner privately claims it without collision. If ZERO target copies spent, nominate the precommitted H333/H335 **public-first-card score** seat (trained only on 20,000 independent original predeal hands, not the test deals); any single seat owning all three copies also privately claims. All other target holders abstain, playing a reproducible alternative when the baseline intends target. All six hands still have ≥4 cards, so no forced collision. If all THREE target copies spent, no private target claim can be made.
3. Round THREE and fallback behavior from H323 certificate (same as H331).
4. Exact FOURTH-round distributed two-card decision codebook uses [original physical Bayesian terminal solver](exact_public_team_six.py) with newly registered **`h340_public_card` reference** that replays the entire changed opening action for EVERY compatible hypothetical original shuffled deal. The old H196/H331 posterior is NEVER silently recycled. FIFTH is forced. All live players see only own hand and already public attributed moves; offline training hidden labels are fully disjoint and fixed before prospective evaluation. No postdeal discussion, hidden-hand leak, or cardinality mismatch.

## Frozen evaluation and gates

Two independent **300 original SIX deals** starting **9341000000** and **9342000000**, new and disjoint from all H333/H335 training/validation and prior development. All policies share each block's identical physical 30-card decks and random seeds. Compare entire legal game:
- H340 coherent with exact changed-original-deck posterior;
- H331 coherent with old fixed nominee and properly matched posterior;
- reigning qualified SIX H196;
- H340 weak same first-three-round opening but without coherent terminal optimizer (ablation).

Require independent physical replay of ALL games, legal one-card simultaneous all-six moves, changed second-round nominee frequency, zero target collisions in phase-zero and phase-two, exact source posterior membership of actual own private hand, complete real win rescue/regression and failure seeds. Two-sided paired exact results separately. Strict two-positive/p<0.005 versus H196 before considering untouched 3000+3000 qualification. The local H335 gain does not justify any champion claim absent positive complete-game wins.

**Adversarial hypothesis:** a more accurate public election for the immediate target might *reduce* whole-game wins by destroying a rank needed two rounds later. Conversely its effect may rescue otherwise doomed games if it preserves better filler cards. The H338 explicit FOUR regression shows why source-conditioned posterior changes can occur even with an identical visible prefix. Distinguish actual win changes from local claim percentage.
