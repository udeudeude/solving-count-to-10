# H487 exact public-posterior endgame hypergraph cut

December 11, 2026. New theoretical and algorithmic consequence of the negative H484 original-game result. FIVE and SIX standard one-card variants only. The proof and executable 2^4 / 2^5 state exact solver do **not** claim a new playable champion.

## Exact conditional reduction

At the publicly observed penultimate target-ten response, every player has exactly two cards. Select a publicly computed, preagreed set A of seats that will play ten if personally held, while everyone else plays its own minimum. The subsequent row is compulsory. No private-hand access by the shared coalition selector, discussion or post-deal hand reveal is permitted.

Each possible hidden remaining-ten ownership vector has at most three copies total. Some cases are *coalition-independent*: zero remaining tens always lose; one remaining ten always wins; any double-ten holder always wins. In the remaining cases, the ten owners are either a distinct seat pair {i,j} or a distinct seat triple {i,j,k}, each with exactly one ten. A winning two-round response occurs **if and only if the owners are not all the same public color**: 0 < |owners ∩ A| < |owners|. For pairs, this is an ordinary graph edge-cut objective. For triples, this is the weighted NOT-ALL-EQUAL three-hyperedge objective.

Let w_ij and w_ijk be the NONNEGATIVE joint weights for the corresponding **remaining-ten owner sets**, conditional on a **shared legally computable public history** and the actual earlier preagreed policy. The conditional success probability of a fixed coalition is a coalition-independent constant plus the sum of w_ij for separated pairs and w_ijk for non-monochromatic triples. Thus **optimal public fixed-coalition selection is a weighted Max-Cut / Max-Not-All-Equal hypergraph problem**.

Complementing all membership bits preserves this success objective. An exact solver therefore checks only 2^(n-1) publicly known coalitions: **16 in FIVE, 32 in SIX**. The implemented H487 routine accepts weights, validates their structure, enumerates all complementary equivalence classes and returns an exact maximizer. Independent finite physical-card removal and all full 2^n coalitions verify the objective and optimizer; uniform weights give the balanced solution, while posterior concentrated on ten holders seats 0 and 1 makes the original H484 balanced set strictly suboptimal.

## Why H484 failed and what to try next

H486 showed a balanced split maximizes expected success under exchangeable rank-ten slot allocations. H484 then showed it FAILED against genuine qualified champions on 600 new physical original deals/count. H487 identifies the exact missing ingredient: historical PUBLIC attributable player-specific plays break ownership symmetry. The correct solution is not another static subgroup. It is to construct joint posterior edge/triple weights conditioned on **the real opening policy likelihood**, then solve the tiny exact hypergraph cut. The common weights must arise only from information visible to every player, not from peeking at anyone's private hand. If teammates take actions with different private-conditional posterior beliefs, the common-codebook assumption needs explicit treatment.

H487 is a **proved exact conditional optimization reduction with executable tests**, not a full-game victory improvement and not evidence of a fresh holdout. It applies ONLY to the FIVE/SIX equal two-card penultimate target-ten local problem. FOUR's seventh row has two forced short seats and no corrective eighth round, so this reduction cannot be transplanted.

[Source](h487_public_hypercut.py), [independent physical checks](test_h487_public_hypercut.py), [original balanced negative result](H484_COMPLETED_ORIGINAL_RESULTS.md), [weighted null-model theorem](H486_WEIGHTED_TEN_COALITION_THEOREM.md).
