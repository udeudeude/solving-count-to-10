> **Repository source verification PASSED (9 December 2026):** [H359 dedicated GitHub Actions run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48411319492) completed successfully. Its independent C++17 exact census reproduced all FOUR/FIVE/SIX maxima, denominator 31,967,895,960,000, canonical chart counts and H355 fixed-chart checks. This upgrades the earlier "pending" verification statements below; it remains a restricted FIRST-REVEAL theorem, not a new whole-game champion.

# H359: exact GLOBAL optimal first-four nomination in FOUR/FIVE/SIX physical STANDARD

**9 December 2026.** [Independent source](h359_global_four_rank_all_count.cpp) · [dedicated independent exact repository workflow](.github/workflows/h359-global-rank-four-primary.yml) · [prior exact and 60,000 original physical validations](H355_COMPLETED_RESULTS.md) · [pointwise FOUR rank4 slack theorem](H356_ORIGINAL_FIRST_FOUR_SLACK_THEOREM.md).

**Question:** Earlier H352/H353 optimized the first three ranks; H355 then separately optimized rank4's singleton nominee. Is that sequential optimization globally optimal for first-row counting of ranks1 through4? **YES, across all three STANDARD player counts within this explicitly restricted predeal private-certificate charter family.** This is a mathematical first-turn result, NOT a complete-game champion claim.

Each chart chooses rank1 singleton nominee, rank2 singleton nominee, rank3 one- or two-seat nominee list, and rank4 singleton nominee. Every player prioritizes ranks1..4 if privately holding at least two copies OR nominated and holding one; otherwise plays a privately held rank at least5. For all valid original hands of 5 or more cards, this is legal by pigeonhole. For each rank1..4 at most two seats may claim on the first simultaneous row. No postdeal communication or hidden opposing private cards.

Full nominal charts: FOUR **4×4×(4+6)×4=640**; FIVE **5×5×(5+10)×5=1875**; SIX **6×6×(6+15)×6=4536**. Equal initial 6-card FIVE hands and 5-card SIX hands imply original physical seat-exchangeability, so without loss of global optimality rank1 nominee can be fixed at seat0 in those equal-hand variants. That reduces FIVE to **375** representatives, SIX to **756**. FOUR's 8/8/7/7 asymmetry requires **all 640**, giving **1,771 canonical assignments representing all 7,051 public charts**.

For each rank1..3 occupancy world, weight by the exact original physical capacity allocations, and determine the seats still free if one each of ranks1,2,3 is chosen. Analytically integrate all placements of the three rank4 physical copies among the **21 remaining original slots**; do not redeal or approximate. If rank4 nominee j is among free seats S with residual capacity m_j, the number of rank4 positions yielding **one** allowed rank4 player is

    C(21,3)-C(21-m_j,3) +
    sum over i in S, i different from j of
       [C(m_i,2)(21-m_i-m_j)+C(m_i,3)-m_j*C(m_i,2)].

If the rank4 nominee j is not free, count only rank4 monopolists in free seats:

    sum over i in S of [C(m_i,2)(21-m_i)+C(m_i,3)].

This is an independent integer inclusion-exclusion algorithm versus H355's direct full four-rank physical enumeration. It counts over exactly **31,967,895,960,000** equiprobable original first-four-rank placements and recovers all H355 fixed-chart scores.

## Globally exact optima within the restricted family

| Players | Nominal charts / symmetry-canonical charts | Global optimal first-row count-through-four | Tied canonical maxima | Example globally optimal chart |
| --- | --- | --- | ---: | --- |
| FOUR 8/8/7/7 | 640 / 640 | **5,104,120,891,520 / D = 15.96639609%** | 4 | rank1 short seat2, rank2 long seat0, rank3 seats1,2, rank4 seat3 |
| FIVE six each | 1875 / 375 | **4,462,723,920,000 / D = 13.96001766%** | 12 | rank1 seat0, rank2 seat1, rank3 seats2,3, rank4 seat4 |
| SIX five each | 4536 / 756 | **3,613,787,620,000 / D = 11.30442749%** | 60 | rank1 seat0, rank2 seat1, rank3 seats2,3, rank4 seat4 |

Here D = 31,967,895,960,000.

**Notable mathematical finding:** H353's peculiar FOUR rank1 short-seat nomination, despite LOWER immediate chances to count ranks1 and 1–2 than nominating an eight-card player, is globally optimal even through rank4 in this entire chart family. In FIVE/SIX a division of rank1,2,3,4 singleton nomination among previously unassigned seats attains the global optimum. Symmetry produces several ties.

The standalone C++17 independent code compiled and produced these exact integer results in about 1.2 seconds. The dedicated GitHub workflow was also submitted; independently passing repository status must be checked before representing it as source-verified.

## Limits

Only FIRST simultaneous opening reveal and only this finite private-certificate chart class. It is not the global optimum across arbitrary protocols and does not establish end-to-end victories. In particular, in FOUR/FIVE an **unprotected** rank4 filler has HIGHER immediate chance to count through4, as independently demonstrated by H356; in SIX rank4 protection improves early scoring, but H355 shows no proven game-win gain with a weak identical continuation. Recondition the real original 30-card Bayesian posterior before any meaningful full-game contest. The H358 full-game SIX experiment uses distinct matching original-deck likelihoods and prospectively frozen seeds. FOUR H262, FIVE H216, SIX H196 remain the only qualified full-game champions. No new untouched confirmation holdouts or three-player experiments were used.
