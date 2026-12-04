# A deliberately wasted 10 becomes a perfect public certificate

## Scope

Six-player STANDARD (one simultaneous card per active player, five cards
per player), with the *fixed* RebalancedSix ownership table and the *fixed*
initial conditional 1-to-10 yield gate from `YieldWithOpening`. This theorem
is not transferable to a different opening table without a fresh proof.
All card values have three physical copies. Public plays are attributable.

## Theorem 1: player 0 revealing 10 on turn one proves it still has exactly one 1

In the first RebalancedSix ownership row, player 0 is assigned **only 1**.
The unmodified `CandidateBook` opener first selects a certificate in
1..3, if present, then the lowest owned useful card, and only afterward
the lowest other useful card. It can never choose a 10 for player 0:

* If player 0 has any 1, it chooses either a certified value 1..3 or 1.
* If it has no 1, its five-card initial hand cannot consist solely of 10s
  because the deck has only three 10s. It therefore contains some value
  below 10, and its chosen card is below 10.

Consequently the only way the combined `YieldWithOpening(RebalancedSix())`
can reveal `(player 0, value 10)` on turn one is its explicitly defined
exception: the base choice was 1, player 0 has *exactly one* 1, and it has
at least one 10. After revealing its 10 it retains exactly one 1.
The converse also holds *with the gate's base-choice condition*.

This is a **deterministic, publicly decodable private-card certificate**.
It is stronger than the previously hypothesized merely probabilistic
interpretation of an opening 10, which is incorrect for this exact table.

Independent exhaustive enumeration of **all C(30,5) = 142,506 physical
five-card initial hands** found zero ordinary seat-0 10 plays,
20,754 gate-produced 10 plays, and zero violations of the implication.
The enumeration confirms the theorem; it does not substitute for the proof.

## Theorem 2: a public-beacon response guarantees progress beyond 1 in round two

Preagree on the following continuation `BeaconYieldSix`:

If and only if (i) the public first-round action of player 0 was 10,
(ii) we are playing round two, and (iii) the public target is still 1:

* Player 0 reveals its known retained 1, even if an unrelated private
  numerical certificate would otherwise outrank it.
* Every other player avoids revealing 1. If its ordinary action would
  be 1, it instead computes its normal priority on the same private
  hand with all 1s temporarily omitted from *the choice*, not the hand.
* All other actions, and all subsequent turns, follow the unchanged
  RebalancedSix+yield convention.

Each other player has four cards after round one, so none can have only
1s: at most three physical 1s exist in the entire deck. Therefore every
other player has a legal alternative. Exactly one 1 is revealed in round
two, and the target advances to at least 2. This is a **dealwise guarantee
on that public branch**, not a dealwise whole-game guarantee. The
nonchosen 1s remain in their owners' private hands and no player
discloses a hand.

A fundamental caveat: the new protocol changes the distribution of
later public histories. The preexisting Bayesian endgame planners for
the RebalancedSix-only and RebalancedSix+yield-only openings would use
**incorrect posterior likelihoods** if attached unchanged to this
protocol. Until an exact beacon-conditioned posterior is implemented,
compare only the simple complete-game policies.

## Independent game-level investigation

A small exploratory 6,000-deal comparison on seed range
183600000..183605999 suggested a +0.1667 percentage-point improvement.
The rule was frozen, then independently tested in two nonoverlapping
100,000-deal paired cohorts by a standalone Python implementation of the
physical one-card engine and the published RebalancedSix book.

| Cohort | Base wins | Beacon wins | Rescues | Regressions | Gain (percentage points) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 184600000..184699999 | 14,082 | 14,271 | 255 | 66 | +0.1890 +/- 0.0351 |
| 185600000..185699999 | 14,108 | 14,278 | 236 | 66 | +0.1700 +/- 0.0341 |
| **Combined 200,000** | **28,190** | **28,549** | **491** | **132** | **+0.1795 +/- 0.0244** |

Approximate paired 95% normal half-widths are shown. This is a small
but well-resolved improvement against **RebalancedSix+yield SIMPLE**:
14.0950% versus 14.2745%. The numerical results are from a
separate implementation; independent execution against the *canonical
repository engine* is preregistered in
`.github/workflows/beacon-yield-six.yml` at new seed ranges
186600000 and 187600000, 40,000 each. All three independent
[GitHub workflow jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/47334351486),
including 12 skeptical tests, the complete physical-hand proof
enumeration, four-/five-/six-player one-card replay, and both
canonical-engine paired holdouts:

| Canonical-engine holdout | Base wins | Beacon wins | Rescues | Regressions | Gain (percentage points) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 186600000..186639999 | 5,657 | 5,731 | 99 | 25 | +0.1850 +/- 0.0545 |
| 187600000..187639999 | 5,551 | 5,615 | 86 | 22 | +0.1600 +/- 0.0509 |
| **Combined 80,000** | **11,208 (14.0100%)** | **11,346 (14.1825%)** | **185** | **47** | **+0.1725 +/- 0.0373** |

This *independently confirms* the narrow simple six-player
improvement with the repository's canonical game engine. BeaconYieldSix
supersedes RebalancedSix+yield as the best confirmed **simple** variant
in this lineage; it is **not** a victory against the established
advanced Bayesian champion (20.783%). The simple policy's 14.1825%
reported rate is cohort-specific, not an exact population success rate.

A separate exploratory 30,000-deal mechanism audit (188600000 onward)
observed 4,401 beacon openings. In the 2,147 of those where the first
round stalled at target 1, the old strategy advanced beyond 1 on turn
two in 1,293 cases (60.22%); the beacon strategy did so in all
2,147 (100%, as proved). On those same conditional deals the old
strategy won 136 complete games and the beacon strategy won 205,
including 88 rescues and 19 regressions. This audit is descriptive
and deliberately disjoint from both full-game cohorts.

An actual-game regression exists: seed 188600003; the beacon clears 1
on turn two but ultimately loses, while the predecessor eventually
wins. Seed 188600099 is a corresponding rescue. These counterexamples
show why faster progress does not establish a universal win guarantee.

## New unorthodox hypothesis to investigate

Publicly *wasting* a future card can create a **zero-error signaling
channel** when the baseline policy makes that action impossible.
This is closer to constrained coding or a distributed exclusive lock
than to ordinary card-shedding. The next serious step is to redesign
opening actions as an intentional code, with a formally bounded cost
of transmitting private information, rather than treating sacrifices
as isolated tactical overrides. For stronger endgames, build a
new posterior that explicitly conditions on the beacon's second-turn
exclusion rule. Do not pretend that an existing posterior is reusable.
