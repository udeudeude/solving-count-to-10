# H112: A smaller, correct support can certify more hopeless choices

**Priority:** FIVE/SIX one-card STANDARD. FOUR's already confirmed H110 certificate
is the control; THREE two-distinct-card is deliberately excluded.

## The mathematical distinction

H110's anonymous model regards all external rank multisets that might be played
in the penultimate round as possible. Consequently, zero anonymous winning
score proves that even an adversarial rearrangement of *other players' choices*
cannot make the incumbent card work.

H112 instead uses the **actual deterministic champion's prior decision rule**
to condition hypothetical hidden hands on public attributable opening choices,
then computes the champion teammates' simultaneous penultimate choices for each
possible assignment. Its support is smaller. Its weighted win numerator for
an action is zero exactly when **no champion-consistent possible hidden deal**
would win if that seat chose the action while all other seats kept their
prearranged champion decisions.

Every complete hidden assignment that generated the observed public opening
under the deterministic reference is in that model's support and has strictly
positive physical-card multiplicity. If the original champion would win the
actual deal, its actual completed hidden assignment contributes a positive
term to every actual seat's incumbent-choice score. Thus **every** seat's
incumbent score would be nonzero. Hence an all-seat policy that changes an
action only on incumbent-zero, alternative-positive conditions cannot alter
any originally winning deal, even though switches occur simultaneously.
This is a pointwise first-divergence argument, not a statistical noninferiority
argument.

For the UNION candidate, a change is allowed on either (i) conditioned zero
with conditioned positive alternate or (ii) H110 anonymous zero with anonymous
positive alternate. Either certificate independently proves the reference
would lose. Both remain legally private, attributably public one-card protocols.

The theorem requires that the reference opening and simultaneous last-opening
choices be deterministic functions of the player's own hand and public prior
history. It fails if one conditions on an incorrect predecessor policy, ignores
unshared random state, or silently imports actual unseen hands. The source
auditor therefore checks that each changed deal's real hidden assignment is
contained in the conditioning support. The true physical assignment is passed
**only to the external auditor**, never to the policy or posterior constructors.

**Important limitation:** Conditional zero does *not* prove impossibility
against arbitrary coordinated opponent choices. It proves impossibility under
the unchanged original team protocol. It says nothing about how often a switch
wins, and it may be computationally expensive.

## New counterintuitive hypotheses, to test rather than assume

- **H112:** A more constrained posterior may be a more useful *logical*
  safeguard than a broad full-support surrogate, even though conditional
  probabilities are not necessarily useful for aggressive maximization.
- **H113:** SIX may offer more conditional-zero opportunities than FIVE
  because the three attributed six-card rounds strongly constrain private
  hand candidates, despite SIX having more possible world assignments.
- **H114:** A single publicly nominated seat may retain most benefits while
  reducing costly simultaneous computations; contrast all-seat, seat-zero
  and public-target nomination under identical deals.
- **H115:** Combining anonymous and policy-conditioned zeros should never
  regress, but can have a different set of rescues than either separately.
  A union of *no-regression certificates* is safe; a union of noisy predicted
  advantages is not.

## Predeclared first DEVELOPMENT experiment

Two disjoint physical cohorts per count, all candidate arms on paired seeds:

- FIVE: 933500000..933500149 and 934500000..934500149 (300 total).
- SIX: 933600000..933600219 and 934600000..934600219 (440 total).

Compare current champion with anonymous zero-only, conditional all-seat,
union all-seat, conditional seat-zero and conditional public nominee.
The first workflow gate uses source-engine and true-world posterior checks.
No development success counts as untouched confirmation. If the conditional
guard is computationally intractable, measure throughput and work on a
sound early-exit certificate rather than silently reducing rigor.

Already completed H106 SIX DEVELOPMENT (not promotion): on 1,500 physical
deals, champion 305, H106 anonymous zero-only 306, rescuing one and
regressing zero; all-seat unprotected model won 260, regressing severely.
This is the motivation, not H112 evidence.

Unorthodox ledger and outcome-based seven-day pilot are appended to
RESEARCH_LOG.md once the skeptical and developmental jobs complete.
