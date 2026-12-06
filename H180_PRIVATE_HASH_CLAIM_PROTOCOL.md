# H180 frozen: private-hand hashing as a rank-one anti-crowding coin

Frozen 2026-12-06 before observing new H180 results. This is a
cross-disciplinary test of H179's combinatorial Bernoulli volunteer optimum:
use a cryptographic hash of each seat's **OWN** initial hand to obtain a
reproducible, privately determined but publicly precommitted rank-one
volunteer bit. Other players' hidden cards are NEVER accessed; no conversation
or hand reveals after dealing. The salt is hardcoded and public. This is a
completely deterministic source-game strategy, not an externally supplied
global random seed or a private oracle.

**Important:** H179's analytic p-star formula assumes independent per-holder
random coins. The actual hash-of-cards decisions are deterministic and
potentially dependent because hands are sampled without replacement.
Consequently H179's 44.9%-45.8% singleton predictions MUST be tested rather
than claimed exact for this implemented protocol.

Original physical 30-card one-card STANDARD, FOUR 8/8/7/7, FIVE 6 each,
SIX 5 each. Neither TWO-card THREE nor any hybrid. Predeal policies:

1. `champion`: confirmed H154 FOUR, H156 FIVE, H126 SIX.
2. `optimal_spare`: every rank-one holder volunteers if the SHA256 of
   (public salt, count, own seat, own sorted hand) falls below the exact H179
   p-star threshold for that player count (FOUR ~.42777, FIVE ~.40242,
   SIX ~.38688). Nonvolunteers play an OWN duplicated future rank, smallest
   such if available, otherwise their highest non-one card.
3. `optimal_high`: same claim bit; nonvolunteer spends highest non-one
   card (negative discard-cost control).
4. `third_spare`: same duplicate-backed nonclaimant rule but one-third
   volunteer probability, testing sensitivity to p-star.
5. `all_claim`: every rank-one owner plays 1, mathematically disastrous
   collision benchmark.
6. `seat_zero`: only seat zero may volunteer 1, singleton positional
   ownership reference, nonvolunteers collateralize their rank-one copy.

After the first round, changed policies follow their original champion's
OWN-hand and PUBLIC-history opening decisions. At the terminal cutoff
they use a safe common minimum-card reference, NOT the champion's now
incompatible posterior; **therefore H180 does not compare champion-level
actual victories**. Measure exact retrospective original-source physical
feasibility after the champion-specific opening cutoff and first-round
unique rank-one plays. Physical post-opening omniscience is for auditors only,
NEVER an action. Do not promote on an upper bound.

Two entirely new independent 1,000-deal cohorts **per player count**:
FOUR starts 991400000 and 992400000; FIVE 991500000 and 992500000;
SIX 991600000 and 992600000. No pre-study hand tuning or seat priority
selection. Audit source full games on first five seeds of each block for
legal choices, public attribution, and independent trace replay. Require
foundational one-card 4/5/6 and new skeptical tests green. Score wins only
in a later changed-policy self-consistent Bayesian full-game study IF an
opening survives independent physical testing. Report matched rescues,
regressions, feasibility and important negative witnesses. Failure of
independent hash coins to improve a single count is a legitimate falsification.

**Unorthodox hypotheses ledger:** the deck itself supplies independent-like
private pseudo-randomness without externally supplied random numbers or
after-deal discussion; one-round collision avoidance may survive when
nonvolunteer discards are collateralized by own duplicates. Counterhypothesis:
the entropy of the hand is unsuitable as an independent random seed, or
collateral waste completely overwhelms the rank-one singleton gain. Distinguish
one-round analytical success from achievable decentralized victory.
