> **Independent source verification COMPLETE, 9 December 2026:** [H345 executable + skeptical original-deck tests 9/9 PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48362153939); [literal three exact source records](H345_SOURCE_VERIFIED_RESULTS.json). The claimed 3108/2836/2560 maxima, 2646/2116/1810 safe comparator and SIX collision asymmetry were all confirmed on original physical 4060-slot placements. This is an exact restricted first-reveal theorem only.

# H345: exact optimum for counting rank 1 on the first simultaneous reveal

**New original-deck mathematical result, 9 December 2026.** [Executable symbolic and independent 4,060-slot enumeration](h345_first_rank_occupancy_optimum.py) · [skeptical tests](test_h345_first_rank_occupancy_optimum.py). This is a **first-round-only** result for the primary FOUR/FIVE/SIX one-card STANDARD variants, **not** an upper bound on arbitrary private-hand-dependent strategies, collision-free protocol, or proof of complete-game wins.

## Narrow, precise strategy class

Before anyone plays, everyone publicly agrees to a deterministic rule specified for each seat independently by three bits. A seat knows its own number `m` of physical rank-1 cards; it plays one rank-1 card precisely when the bit for `m=1,2,3` is set. If the bit is zero, it can legally play another rank because all initial hand sizes are 5, 6, 7 or 8, strictly more than all three copies of rank 1. For `m=0` it obviously plays another rank. Every player plays exactly one simultaneous card. Apart from their own rank-1 multiplicity and seat index, rules cannot use other private ranks or any previously revealed information. Such other information might improve the true optimum; we make **no** claim about it.

The first counted rank is 1. Therefore rank 1 is counted on this reveal iff exactly one player presents rank 1, independently of which non-1 fillers others select. The original shuffled deck induces exactly `C(30,3)=4060` equiprobable placements of the three rank-1 copies among the 30 physical hand positions.

**Theorem:** In this restricted yet playable decentralized policy class, maximum rank-1 immediate counting probabilities are exactly:

| Standard count | Initial capacities | Optimum successes / 4060 | Immediate rank-1 probability | Existing H344 safe nominee + triple monopoly | Difference |
|---|---|---:|---:|---:|---:|
| FOUR | 8/8/7/7 | **3108** | **76.5517%** | 2646 (65.1724%) | **+11.3793 points** |
| FIVE | 6/6/6/6/6 | **2836** | **69.8522%** | 2116 (52.1182%) | **+17.7340 points** |
| SIX | 5/5/5/5/5/5 | **2560** | **63.0542%** | 1810 (44.5813%) | **+18.4729 points** |

**One optimal policy in all three counts:** Preagree one nominated singleton rank-1 owner. If a player privately has **at least two copies** of rank 1, that player attempts to play rank 1, regardless of their seat. If a player has **exactly one copy**, they attempt to play it iff they occupy the public nominated seat. Otherwise they play a different card. For FOUR, nominate one of the two eight-card seats. In FIVE any seat is equivalent before the reveal. In SIX **two** nominated singleton seats can *tie* this optimum, but introduce dramatically more two-rank-1 collisions, so choose only one. Exactly one unused rank-1 copy is drawn per attempting seat, never two in a single hand.

## Exact proof and optimization

Let `s_i` be the initial hand capacity for seat `i`. Write `a_i` for its decision to play rank 1 when holding exactly one copy, `b_i` for exactly two copies and `c_i` for all three copies. The three disjoint possible initial ownership partitions are:

1. **3:** All three copies in seat `i`, physical weight `C(s_i,3)`. Success iff `c_i=1`, so choosing all `c_i=1` is weakly optimal.
2. **2+1:** Two in seat `i`, one in another seat `j`, physical weight `C(s_i,2)*s_j`. Success iff `b_i XOR a_j=1`. For fixed singleton prescriptions, choosing `b_i=1` is optimal precisely when the total capacities of other seats with `a_j=0` are **at least** those with `a_j=1` (ties arbitrary).
3. **1+1+1:** Single copies in three distinct seats `i,j,k`, weight `s_i*s_j*s_k`. Success iff `a_i+a_j+a_k=1`.

Fix all `c_i=1`, enumerate only the `2^n` singleton-election vectors and select optimal `b_i` analytically via the weighted threshold above. This gives exact maxima 3108, 2836, 2560. As an **independent verification**, also enumerate **all 4060 physical rank-copy placements**, score every one of the `2^(2n)` possible `(a,b)` action tables without the threshold derivation, and recover the same three maxima. Thus this is a finite exhaustive proof for the specified policy class, not a Monte Carlo estimate.

## Wild but crucial collision tradeoff

Unlike the H344 rank-owner plus *full three-copy monopoly* protocol, this optimal **two-copy majority + one public singleton nominee** policy **is not collision-free**. In the physical allocation `2+1`, the double-holder may play rank 1 simultaneously with a singleton holder who is the nominee, so they play rank 1 **twice**, neither copy counts, and only one survivor remains. With one nominee the exact double-1 collision counts out of 4060 are FOUR **560**, FIVE **360**, SIX **250**. Under this one-nominee policy **three rank-1 copies are never played on the first reveal without counting it**, so a first-round collision does not by itself make rank 1 unreachable. But it can lose time and damage the later resource budget.

Especially surprising: SIX can nominate one or two singleton seats and achieve the **same** 2560/4060 immediate success, but two nominees cause **1000** double-1 collisions, versus **250** under one nominee. Thus optimizing only first-rank progress produces a flat objective with a much riskier alternative. The apparent exact victory probability is **not** the end-to-end count-to-10 success probability: downstream resource conservation and publicly conditioned private-information inference can reverse these preferences.

## Research consequence and prospective falsifier

Directly compare this mixed collision-permitting local rule against the collision-free H344 election and the **actual incumbent opening choices** on new original physical FOUR/FIVE/SIX deals. First measure only the *first-reveal counted rank-1 event*, rank-2/3 opportunity, and exact rank-1 residual survival; do not silently borrow the champions' original late-game Bayesian posterior after altering their opening. If actual complete-game tests are subsequently needed, construct **new rule-conditioned original-deck posteriors** (H338 demonstrates why this matters). Separately quantify whether the 1-vs-2 nominee SIX tie is broken in actual game outcomes by the enormous collision gap. This is a concrete test of a rational but counterintuitive idea: willingly allowing an avoidable duplicate target play may improve immediate chances without improving final victory.

All computations apply to the genuine FOUR seven-round horizon and leave its last two cards unused if unfinished. FIVE/SIX horizons and postdeal silence remain intact; no three-player computation or virgin holdout is consumed.
