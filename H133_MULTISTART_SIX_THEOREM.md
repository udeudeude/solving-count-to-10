# H133: Public multi-start codebooks for SIX STANDARD

## Status and precommitment (2026-12-05)

**Exploratory, not a new champion.** Frozen before the new physical
development cohorts are inspected: SIX original one-card physical deal seeds
847600000..847600179 and 848600000..848600179, paired unchanged first
three simultaneous rounds. Both jobs independently test 180 deals. The
registered 4/5/6 source-rule checks and original replay remain prerequisites.

[Workflow](.github/workflows/h133-multistart-six.yml),
[source](h133_multistart_six.py),
[skeptical tests](test_h133_multistart_six.py).

## Counterintuitive hypothesis

The previous exact solver uses public hypothetical hands and coordinate
ascent over each seat's private-pair-to-rank lookup table, starting from
the old H116 protected shield. Extra sweeps and imaginary optimization
seat order found small mathematical improvements in H132 but not actual
victories. A *different initialization* could discover a distinct basin of
a discrete potential game.

H133 considers five publicly agreed initial codebooks:

1. Historical baseline H116 table.
2. Always play the smaller of the final two distinct private ranks.
3. Always play the larger.
4. Flip every historical distinct-pair prescription.
5. A cyclic rank/seat/public-target parity prescription.

Each start independently receives two forward coordinate-ascent sweeps
under the **same exact original 30-card physical deal posterior** used
by H126. Every local change must strictly improve weighted team victory
mass in complete physically compatible hypothetical worlds. The entire
team selects the maximizer by a fixed order, ties preferring the historical
baseline. No true opponent hand, after-deal discussion, hand reveal, or
sequential action is required.

## Proven conditional dominance, carefully qualified

On a public three-round history with a complete support of at most
10,000 consistent rank-worlds, the H126 original two-pass plan is
literally the first H133 candidate. Every other candidate is scored
against the identical enumerated feasible physical worlds with
the same original-deal multiplicities. Choosing the maximum therefore
**cannot have smaller exact conditional winning mass** than H126.
Outside eligible histories, H133 follows the unchanged H116 opening and
fallback. By conditioning over all public histories, H133 therefore
weakly improves population expected victory probability in the modeled
game. This is not pointwise dominance: an individual H126 victory may
become an H133 loss. A strict theoretical gain requires a history of
positive probability where a rival codebook has strictly larger mass.

This theorem depends on the correctness/completeness of the posterior
and the original engine's winning evaluator. Independent source replay,
holdout estimates and skeptical tests guard against implementation
errors; they are not replaced by this reasoning.

## Independent falsification criteria

The DEVELOPMENT cohorts record actual wins, paired rescues/regressions,
original source replay of all changed traces, changed public tables,
the distribution of exact expected advantages and failure witnesses.
A promising replicated improvement can justify a new frozen untouched
independent holdout. A nonpositive or tiny physical result means no
champion promotion, regardless of theoretical noninferiority.

## Unorthodox ledger

- H133A: the largest win-rate gains may come from deliberately *bad*
  starting strategies, since poor starts can settle into better local
  equilibria than a sophisticated incumbent.
- H133B: a mathematically superior publicly selected policy can
  nevertheless lose the majority of a small paired cohort.
- H133C: the dominant SIX bottleneck may be the first three rounds'
  irreversible public card depletion. If late multistart gives only
  small improvements, next optimize public opening protocol rather than
  escalating endgame search.

FOUR H129 and FIVE H127 are unaffected. The secondary 3-player
two-distinct-card variant receives no new optimization this cycle.
