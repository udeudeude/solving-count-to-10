# H404: separate likelihood reconditioning from different Bayesian optimization

PRE-OUTCOME freeze 2026-12-10. [H401 reproduced 7 genuine H396 gains
with identical physical first four rounds](H401_COMPLETED_RESULTS.md).
This is compatible with both (a) changed posterior beliefs under the
preagreed private certificate even though no one exercised it, and
(b) a different fifth-round search algorithm. H404 tests which one
is causally necessary in the *already known* development sample.

Reproduce the frozen H396 exact original 30-card posterior coordinate
ascent source **verbatim** in h404_plan, retaining all selection seeds,
sweeps, scoring, fallback cap5000 and tie-breaking. The SINGLE controlled
difference between H404 planning arms is the policy used for prior
compatibility of hypothetical original deals: H396Opening (certificate
potentially forced in round 4) versus unchanged H216 opening
CountCertificateCharter. Unit tests require identical h404_plan True
and frozen h396_plan for independent observed public histories.

For each original historical H396 development seed20403400000–299 and
20403410000–299, replay true H216/H396 policies and MATCH published
H399 original per-seed winner flags. On only the subset where their
actual first four public rounds coincide, execute TWO otherwise
identical H404 planners whose real early play follows H216. Exact
same opening and search, only hypothetical prior changes. Independently
replay every full game, compare success among seven already observed
unchanged-prefix H396 rescues, and label whether the old-prior same
planner also wins. If it does, posterior reweighting was NOT necessary
for that rescue, although H216's optimizer itself may differ. If not,
a real counterfactual-prior effect is necessary under this
controlled planner. This is finite-sample causal evidence, not an
identity over all possible policies/worlds, nor a new playable
championship experiment.

DO NOT use any [H403 virgin holdout](H403_FROZEN_FIVE_CHAMPIONSHIP_HOLDOUT.md)
deals; do not alter H396, H398, H216 or H403 tests/policies.
No THREE optimization; FOUR 7 full rows/two unplayed, FIVE6, SIX5
original one-card standard rules remain.
