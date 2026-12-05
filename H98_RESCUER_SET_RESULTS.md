# H98: unbiased rescuer sets at the STANDARD last opening

**Recorded:** 2026-12-05. **Status:** two independently seeded 400-deal
development cohorts completed per player count; every skeptic and cohort
job passed. [Complete seven-job run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47529892435).
This is an **offline full-information diagnostic**. It does not define a
playable strategy or change any champion. Source game decisions are always
one own-hand/public-history card per active player; the omniscient audit
operates only *after* each physically legal game is replayed.

## Primary finding: "one seat suffices" usually does not mean "one seat exists"

| STANDARD | Deals | Champion wins | Defeats with some one-seat repair | Repairable defeats with multiple eligible seats |
|---|---:|---:|---:|---:|
| FOUR (current H97 champion) | 800 | 594 | 47 | **38 (80.85%)** |
| FIVE (PublicTeamFive) | 800 | 285 | 142 | **98 (69.01%)** |
| SIX (protected shield) | 800 | 171 | 174 | **135 (77.59%)** |

Each player-count result uses TWO disjoint 400-deal development cohorts,
not four different holdouts. The fresh seeds are FOUR 661400000 and
662400000, FIVE 661500000 and 662500000, SIX 661600000 and 662600000.
Cohort A/B multi-rescuer fractions were FOUR 24/27 and 14/20,
FIVE 49/72 and 49/70, SIX 70/84 and 65/90. The majority phenomenon
therefore replicated **within each count**, not merely in the pooled sums.
This is an empirical statement about these seed cohorts and frozen policies,
not a universal probability theorem.

## Exact distribution of number of possible rescuing seats

| Count | One rescuer | Two | Three | Four |
|---|---:|---:|---:|---:|
| FOUR | 9 | 32 | 6 | 0 |
| FIVE | 44 | 71 | 26 | 1 |
| SIX | 39 | 117 | 17 | 1 |

No FIVE/SIX sampled case had five or six individual rescuers. Each
`rescuing seat` means some alternative one-card action at the last
opening, leaving every OTHER opening action fixed, after which an
omniscient (unplayable) terminal continuation wins. A deal with two
rescuers need not admit both deviations **simultaneously**.

## Why the earlier seat-index evidence was misleading

The old H96 report stored only the first seat found by an ascending-index
search. The new H98 exhaustive set census reports **first witness** versus
**all seats with a successful single-seat alternative**:

| STANDARD | Seat | First-witness count | All-rescuer eligibility |
|---|---:|---:|---:|
| FOUR | 0 | 15 | 15 |
| FOUR | 1 | 4 | 11 |
| FOUR | 2 | 26 | 30 |
| FOUR | 3 | **2** | **35** |
| FIVE | 0 | 52 | 52 |
| FIVE | 1 | 41 | 55 |
| FIVE | 2 | 31 | 56 |
| FIVE | 3 | 12 | 54 |
| FIVE | 4 | **6** | **51** |
| SIX | 0 | 57 | 57 |
| SIX | 1 | 49 | 65 |
| SIX | 2 | 30 | 60 |
| SIX | 3 | 21 | 61 |
| SIX | 4 | 11 | 43 |
| SIX | 5 | **6** | **42** |

These counts are **not exclusive**: a multi-rescuer deal appears once
for each eligible seat. Unbiased equal fractional credit per deal,
allocated as 1/number of eligible seats, gives:
FOUR seats 0..3 = 8.667, 5.000, 15.667, 17.667, summing to 47;
FIVE 0..4 = 30.417, 32.000, 27.583, 26.750, 25.250, summing to 142;
SIX 0..5 = 29.417, 33.917, 32.333, 32.750, 23.000, 22.583,
summing to 174. The new script stores these as exact integer sixtieths,
not rounded floating-point summations.

The apparent dominance of the first seat in the former H96 output
was therefore substantially an enumeration artifact. FIVE's all-seat
eligibilities are nearly even (52,55,56,54,51), despite its sharply
descending first-witness counts. SIX's corrected opportunities retain
some actual seat dependence under the established opening, but nothing
like the original one-sided first-witness gradient.

## Failure-class completeness

Across each 800-deal cohort pair, observed champion failures divide as:

| Count | Defeats | Terminal already omnisciently salvageable after fixed opening | One-seat opening rescue | No one-seat opening rescue |
|---|---:|---:|---:|---:|
| FOUR | 206 | 8 | 47 | 151 |
| FIVE | 515 | 89 | 142 | 284 |
| SIX | 629 | 154 | 174 | 301 |

The last column includes two-seat-only opportunities and irreparable
depletion. The prior H96 two-seat atlas, not H98, distinguishes these.

The number of distinct successful (seat, replacement value)
substitutions was FOUR 96, FIVE 357, SIX 458. Real, valid source-game
multiple-rescuer examples from the fresh cohorts:
FOUR seed 661400003, target 10, seats 2 and 3 can each rescue by
playing 10 **individually**; FIVE seed 661500005, target 7, seats
2 and 3 have alternatives; SIX seed 661600000, target 4, seats 2
and 3 each have a rescuing 4. These are auditor counterfactuals,
not additional public knowledge in play. Witness tests and source
replay all passed.

## New exact implication, with a crucial limitation

Conditioned on a fixed rescue set of size k among n active seats,
a uniformly and independently sampled seat nomination hits an eligible
seat with probability exactly k/n. Thus the empirical mean *oracle
opportunity hit fraction*, NOT an achievable win probability, is
FOUR 91/(4*47)=48.40%; FIVE 268/(5*142)=37.75%;
SIX 328/(6*174)=31.42%. This accounts only for choosing one potentially
helpful seat. It presumes the right card and subsequent terminal moves
are chosen with full information, which players do not have.

**H100, wild untested extension:** Treat simultaneous possible rescue
attempts as a slotted random-access contention problem. Under the
oversimplified model that k contenders independently transmit with
probability q and success requires exactly one, success probability is
k*q*(1-q)^(k-1), maximized at q=1/k (for k >= 2). Translate this to a
preagreed public-hash contention convention, with each player still
compulsorily playing a fallback card when it abstains from intervention.
The game's real collisions, conditional private hands, and future
information make this merely a **testable cross-disciplinary hypothesis**,
NOT a proof of improved play. Compare actual paired victories on distinct
development seeds before freezing any untouched holdouts.

## Scientific judgment

This cycle completed the earlier H96 independent SIX replication
([seven-job passing run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47525829979))
and corrected a genuine methodological trap in interpreting its output.
H98 changes how decentralized coordination should be studied:
**find a robust way to select any suitable intervention among multiple
possibilities, not a uniquely correct player assumed from the first
reported witness**. It supplies no independently verified strategy
win-rate improvement. Champions remain FOUR FrontierRiskTax gap1 obsolete,
FIVE PublicTeamFive best3/shield, SIX protected shield.

Implementations:
[H98 auditor](rescuer_set_geometry_standard.py) ·
[dedicated skeptical tests](test_rescuer_set_geometry_standard.py) ·
[rescue-set theorem](RESCUER_SET_GEOMETRY_STANDARD_THEOREM.md) ·
[reproducible workflow](.github/workflows/rescuer-set-geometry-standard.yml).
