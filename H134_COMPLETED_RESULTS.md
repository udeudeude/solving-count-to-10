# H134 completed: the physical upper bounds split FOUR from FIVE/SIX

**2026-12-05, all seven jobs PASSED** in [the source-verified workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47587470026):
21 skeptical/source tests and six independent 4,000-deal original-shuffle
one-card STANDARD cohorts (24,000 different physical deals). The unmodified
source game replay verified frozen champion opening equality, including
unequal 8/8/7/7 FOUR hands. All decisions being tested are actual source
game decisions; the omniscient oracle is **an offline auditor only**.

## New exact upper bounds for the *fixed current champion openings*

After FOUR's six-round, FIVE's four-round, or SIX's three-round opening,
each surviving seat has at most two physical cards. Enumerating every
legal joint penultimate-round selection (at most 64 in SIX) and the
forced final round gives an **exact yes/no feasibility oracle** for
each given physical deal. It is an *upper bound* on any playable
decentralized policy that retains that specific opening.

Each entry is pooled across two independent 4,000-deal cohorts.
The columns partition the 8,000 original deals per count.

| STANDARD | Won before late phase | Doomed even with omniscience | Feasible with omniscience in final two rounds | Fixed-opening upper bound |
| --- | ---: | ---: | ---: | ---: |
| FOUR | 4,337 (54.21%) | 2,122 (26.53%) | 1,541 (19.26%) | **5,878/8,000 = 73.48%** |
| FIVE | 840 (10.50%) | 3,965 (49.56%) | 3,195 (39.94%) | **4,035/8,000 = 50.44%** |
| SIX | 132 (1.65%) | 4,755 (59.44%) | 3,113 (38.91%) | **3,245/8,000 = 40.56%** |

Approximate binomial 95% sampling halfwidth of the ceiling estimate:
FOUR 0.97 percentage points, FIVE 1.10 points, SIX 1.08 points.
These describe uncertainty across *fresh physical deals*, not uncertainty
about the exact omniscient answer **for each observed deal**.

### The counterintuitive discovery

The independently established confirmed champions were FOUR H129
**73.70%** (8,000 different deals), FIVE H127 **40.43%** (6,000 different
deals), SIX H126 **21.63%** (4,000 different deals). Comparing separately
sampled rates suggests:

- **FOUR's present late planner is already very close to the attainable
  ceiling of its present opening.** Do not interpret 73.70% versus the
  separately sampled 73.48% ceiling as violating the bound; the
  independent sampling difference is smaller than its uncertainty.
  Further big FOUR gains require changing early play, not merely
  deeper terminal optimization.
- FIVE retains about **10 percentage points** of late-optimization
  headroom relative to its fixed opening.
- SIX retains about **19 percentage points** of late-optimization
  headroom relative to its fixed opening. Its opening still destroys
  ~59% of physical deals irretrievably, so both early and late
  coordination are meaningful targets.

The latter two gaps are cross-cohort estimates, not paired measurements
on identical seeds. They must not be represented as realized gains
available to a playable team; the oracle violates the private-hand
information restriction and therefore provides only a ceiling.

## Exhausted-rank mechanism

A simpler **public impossibility certificate** holds if any unattained
rank has already had all three physical copies played. Reaching 11
requires each such rank eventually to be a singleton in a future
round, which cannot happen if it is absent from all remaining hands.

| STANDARD | Doomed by public exhausted-rank certificate | Doomed by other, subtler reason |
| --- | ---: | ---: |
| FOUR | 1,880/8,000 (23.50%) | 242/8,000 (3.03%) |
| FIVE | 3,932/8,000 (49.15%) | 33/8,000 (0.41%) |
| SIX | 4,704/8,000 (58.80%) | 51/8,000 (0.64%) |

Thus **98.9% of SIX's omniscient-impossible states** are explained by
nothing more subtle than an already exhausted future rank. The
numerical ratio is 4,704/4,755. For FOUR the corresponding ratio is
1,880/2,122 = 88.6%.

## Replication by independent physical cohort

| Count | A bound (out of 4,000) | B bound (out of 4,000) |
| --- | ---: | ---: |
| FOUR | 2,904 (72.60%) | 2,974 (74.35%) |
| FIVE | 2,015 (50.375%) | 2,020 (50.50%) |
| SIX | 1,662 (41.55%) | 1,583 (39.575%) |

All six cohorts passed with the original engine's first rounds matching
the corresponding frozen champion policies. Examples of nontrivial
physical impossibility **without** a depleted-rank public certificate:
FOUR 850400013 and 851400092, FIVE 850500306 and 851500001,
SIX 850600276 and 851600167.

## Consequences and next falsification

1. Refocus FOUR investment on changing its early public opening,
   preserving same-card-per-active-player and unequal-hand rules.
2. For FIVE and SIX, attack decentralized information and
   coordination gaps at the last two rounds, while independently
   testing early depleted-rank avoidance protocols.
3. Run a *matched-seed* champion-versus-omniscient audit on a
   reasonably sized new cohort, separating source-confirmed champion
   losses into provably impossible and feasible-but-uncoordinated.
4. Do not add the ceiling to champion win rates; no new champion is
   established here, and the omniscient diagnostic is not legal play.

[Reproducible auditor](h134_prefix_ceiling_standard.py) ·
[original-source tests](test_h134_prefix_ceiling_standard.py) ·
[formal design](H134_PREFIX_CEILING_THEOREM.md) ·
[workflow](.github/workflows/h134-prefix-ceiling-standard.yml).
