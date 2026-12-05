# Private numerical monopoly certificate in STANDARD (H92)

> **Prior-work attribution:** The near-future private Hall-blocker theorem was already implemented and tested in [private_blocker_shield_standard.py](private_blocker_shield_standard.py) for FIVE/SIX. This session is **not claiming discovery of a new mathematical certificate**. H92 extends the already-known mechanism to FOUR's uneven hand sizes, composes it with the newly confirmed FIVE team planner and current SIX protected baseline, and independently rechecks first-divergence nonregression for all three. Whether this adaptation produces any new victories is an empirical question. See the original implementation before interpreting results.

**Status: proved first-divergence safety under the game model, conditional on the baseline policy being deterministic and legal. A previously frozen independent FOUR 8,000-deal holdout subsequently established a statistically significant positive victory-rate improvement. The theorem and the empirical confirmation are distinct results.**

This extends the existing publicly visible distant-last-copy shield with a
private *temporal Hall obstruction* accessible to every individual player.
A public strategy cannot normally know which participant owns the last
remaining copy of a needed value, but its owner can sometimes certify that
fact from *their own hand and publicly attributed earlier plays*.

## Certificate

Consider a simultaneous one-card round with target t, exactly m active seats,
and a player's baseline candidate v present in their private hand.

(1) Exactly two of the physical three copies of v have been publicly played,
so the copy of v in their hand is the **only unplayed v**.

(2) Either:
  - **Distance obstruction:** v >= t+m, so reaching v this round requires
    more than m distinct consecutive uniquely played numbers; or
  - **Private monopoly obstruction:** there exists a needed prerequisite
    u with t <= u < v such that the player's own unplayed hand contains
    **all 3-shown(u) remaining physical copies of u**, with at least one
    copy remaining.

In the second case, if this player plays v, that player cannot also play u
in the same one-card round, and by the private numerical monopoly nobody
else can play u. Therefore u is not uniquely played; the count stops no
later than u, strictly before v. In the first case reaching v requires at
least v-t+1 > m distinct singleton values from only m cards, impossible.
In either case v cannot advance the count *now*, but the last physical v
would be discarded. Later rounds cannot advance past v, so the original
action forces eventual failure irrespective of what other participants do.

## No-regression theorem

Let B be any deterministic legal one-card policy for STANDARD, and G be a
preagreed new policy which follows B until B would select a certified
doomed last copy v. At that point G instead plays ANY different legal card
from its own hand; later G may use any other legal continuation, including
a public-only fallback if B's historic Bayesian policy has become
incompatible with the altered public transcript.

Suppose some physical deal succeeds under B and fails under G. Take the
first round and seat where their attributable actions differ. Their
previous public history, private residual hands and deterministic baseline
choices must be identical up to that first difference. G could differ only
because B's chosen v had a valid certificate, which proves B could not win
that deal. Contradiction. Thus **G cannot regress any winning B deal**.

This is a statement about physical victories under the original game,
**not** that G always produces counting progress when invoked, nor that
the game is guaranteed winnable. The theorem does not require access to
another player's hand. Its correctness is preserved for FOUR's 8/8/7/7
unequal hands by counting four active seats through round seven and only
two in round eight. FIVE and SIX retain all five/six seats for their
ordinary penultimate and terminal rounds.

## Candidate continuation

[private_monopoly_certificate_standard.py](private_monopoly_certificate_standard.py)
implements G around the established [versioned one-card champions](standard_champions.py).
If the certificate names private monopoly u, play u instead of v. Since
only this player has any remaining u, it is guaranteed not to collide in
the current round; whether it advances the count still depends on the
other required target numbers. If the certificate is only distance-based,
play the available alternative closest to the target while favoring
nonobsolete values. Following any first divergence, if the reference's
historical Bayesian posterior rejects the newly possible public history,
the wrapper uses a legal hand/public-target fallback.

### Skeptical boundary cases

1. Seeing two copies of v is essential. If another hidden v exists,
   discarding v might not be fatal.
2. Owning *some* u is insufficient for monopoly: the player's private
   multiplicity must equal the exact publicly known residual copy count.
3. A monopoly prerequisite must lie in [t,v), not after v or before t.
4. For FOUR, both shorter-hand seats still play in round seven. Treating
   them as inactive until round eight would create false certificates.
5. The baseline is deterministic; common public random seeds could be
   supported only by coupling the identical seed stream correctly.
6. Current \`PrivateMonopolyShield\` raises on a counterexample where an
   audited baseline victory regresses. Its [independent skeptical tests](test_private_monopoly_certificate_standard.py)
   replay the original engine and reconstruct genuine first-divergence
   certificates from the physical hands only in the outside evaluator.

H92 is a mathematically precise, testable unusual hypothesis:
**private numerical monopolies can be more valuable as impossibility
certificates than as instructions to play the desired number immediately.**
The mathematical nonregression guarantee makes even a rare genuine rescue
a candidate improvement; however no population-scale effect may be
inferred until comparative simulations and independent untouched
confirmation are available.


## Post-theorem empirical confirmation and promotion (2026-12-05)

[Previously frozen FOUR independent holdout, all jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47509417223): two disjoint 4,000-physical-deal cohorts yielded unguarded DualLateFour 2,869 / 2,891 wins, guarded 2,881 / 2,903 wins, respectively. Pooled previous 5,760/8,000=72.000%, guarded 5,784/8,000=72.300%; 24 rescues, zero regressions, paired gain +0.300 +/-0.120 percentage points (approximate 95% interval), two-sided exact discordance probability 1.19e-7. Original-engine replay and first-divergence certificate audits passed. No holdout tuning. Thus `PrivateMonopolyShield(4,DualLateFour(reference_four(),1))` is the promoted FOUR computational STANDARD champion. [Registry](standard_champions.py) distinguishes it from the unprotected frozen historical reference. FIVE/SIX exploratory 600-deal H92 cohorts showed no additional victories, so the guarded variants are not promoted for those player counts. The mechanism itself predates H92; novelty here is the current-FOUR adaptation and independent gain.
