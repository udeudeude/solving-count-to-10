# H300: H282's information bound is exactly attainable (minimax opening theorem)

**8 December 2026. Exact result for original one-card STANDARD FOUR/FIVE/SIX.**
This closes the gap in [H282](H282_OPENING_INFORMATION_GAP_THEOREM.md): its worst-deal first-round information-theoretic upper bounds are *tight*. This is not an actual complete-game victory claim. Reproduction: [H300 exact code](h300_minimax_opening.py), [independently written skeptical checks](test_h300_minimax_opening.py), [dedicated workflow](.github/workflows/h300-minimax-opening.yml).

**Relation to prior research:** [H186](h186_count_certificate_standard.py) already investigated private numerical rank-one multiplicity claims, and [H202](h202_zero_claim_rescue_standard.py) exactly counted the SIX-player **fixed two-nominee** opening at 2560 unique / 1000 colliding / 500 silent original-slot placements. H300 does **not** present that physical opening count as a newly invented strategy. Its new contribution is the shared **predeal uniform role permutation** and, crucially, the full **sharp global minimax guarantee matching H282's information-theoretic upper bound** on every possible legal deal.

## Legally executable protocol: public predeal lottery, private multiplicity

Before dealing, publicly and **uniformly randomly** nominate a subset of k seats: **one** in FOUR, **one** in FIVE, **two** in SIX. After dealing, every player privately considers only the number c of ones in their OWN hand:

* c=3: play one (a private monopoly certificate, necessarily collision-free).
* c=2: play one (even if not nominated).
* c=1: play one iff nominated.
* c=0 or c=1 unappointed: play a card other than one. Every original STANDARD opening hand has at least five cards and at most three ones, so this is always feasible.

No player receives information about opponents' private cards. All player moves remain attributable after simultaneous public reveal. The shared lottery is drawn **before** the deal independently of card placement and is known to everybody beforehand; nobody communicates once dealt. A hostile dealer allowed to *adapt the dealt hands to the realized public lottery* would invalidate the stated minimax guarantee. This is an oblivious-deal minimax result, appropriate to original uniformly shuffled physical hands.

## Exact worst-case theorem, matching H282's universal upper bounds

There are precisely three rank-one ownership partitions. Let n be the player count, k the number of publicly nominated seats, and let P be the probability over the **predeal lottery**, conditional on any fixed legal deal.

1. **(3):** one holder of all three ones always plays, giving P(unique one)=1.
2. **(2,1):** the double holder necessarily plays; collision occurs iff the singleton holder was nominated. Thus P(unique one)=1-k/n.
3. **(1,1,1):** exactly one of the three singleton holders must be in the random nomination set. Thus P(unique one)=k * C(n-k,2) / C(n,3).

Consequently every original deal has first-round probability of counting 1 at least:

| STANDARD players | Uniform public nominee set | (3) | (2,1) | (1,1,1) | Sharp worst-deal guarantee |
| --- | --- | ---: | ---: | ---: | ---: |
| FOUR | 1 of 4 | 100% | 75% | 75% | **75%** |
| FIVE | 1 of 5 | 100% | 80% | 60% | **60%** |
| SIX | 2 of 6 | 100% | 66 2/3% | 60% | **60%** |

H282 separately exhibited a genuine original-deck family of C(n,3) deals where every first-round rank-one holder has **the same own hand in every world where it holds a one**. With no postdeal communication, any deterministic contingent policy therefore induces n fixed play-one bits on that family. Averaged over the uniform three-holder worlds, the probability of a unique play cannot exceed max_m [m*C(n-m,2)/C(n,3)], giving exactly **3/4, 3/5, 3/5** for FOUR/FIVE/SIX. Conditioning on predeal private or common random coins and then averaging establishes the same upper bound for every randomized policy, including those depending on other ranks in the player's own hand. H300 matches these bounds on **every legal original deal**, proving exact global minimax optimality for this *one-round objective*, beyond the multiplicity-only protocol class.

A fixed deterministic nomination is *not* uniformly safe across all deals; predeal randomized role choice closes the minimax gap. Conversely this does not imply a better average win probability over randomly shuffled decks: independent randomization cannot surpass the best deterministic policy's **average** objective.

**Concrete worst-deal failure example:** H282's constructed, completely legal SIX-player deal with rank-one singleton holders at seats 0,1,2 has 15 equiprobable possible public two-seat lotteries. Appointing (0,1) yields a *collision* (both play one); appointing (3,4) yields *silence* (nobody plays one); appointing (0,3) counts one uniquely. Exactly **9** of the 15 lotteries succeed, **3** collide and **3** are silent. This is a worst-case exact mathematical witness, **not** a sampled or fabricated game seed. The independent original-engine skeptical tests now include this concrete world.

## Independently exhaustive original-deck averages, and the surprising cost

Enumerating all **4,060** equally likely placements of the three rank-one cards in the 30 physical positions, averaging over all 4/5/15 equally likely public role sets, produces exact expected first-round counts. Fractional numerators are expectations over role draws, not fractional physical outcomes:

| Players | H300 unique / 4060 | H300 collisions / 4060 | H299 best deterministic unique / 4060 | H299 collisions / 4060 |
| --- | ---: | ---: | ---: | ---: |
| FOUR | **3090.5** (76.12%) | **549.5** | 3108 | 560 |
| FIVE | **2836** (69.85%) | **360** | 2836 | 360 |
| SIX | **2560** (63.05%) | **1000** | 2560 | 250 |

Thus in FIVE and SIX a **maximin predeal lottery matches the H299 maximum original-deck average probability of uniquely counting 1**. In FOUR it sacrifices a mere **17.5/4060 = 0.431 percentage points** of average rank-one coverage. The hidden cost in SIX is enormous: **four times as much first-round collision mass** as H299's fixed-seat average optimizer. In a complete game, consuming extra ones in collisions may or may not matter after a failed first round; it is certainly not automatically harmless. Maximizing worst-case opening fairness, maximizing typical immediate progress, and maximizing *whole-game success* are distinct objectives.

These arithmetic counts are exact original-deck first-round probabilities, **not sampled game victories**. Independent check enumerates every one of 4060 source-slot triples against every random appointment set; a separate checker rebuilds H282's adversarial original-hand family, and original `game.play` with `cards_per_turn=1` checks actual own-hand opening moves and full physical replay with unequal FOUR hands. No opponent-hidden-hand inference appears in live actions. All derivations are confined to STANDARD; no THREE research.

## Interpretation and next falsification

H300 is a genuine mathematical advance on H282, not another attempt to sell a local success rate as a champion. It proves that **randomization can be indispensable for worst-deal guarantees even while producing no gain at all in uniformly shuffled-deck average success**. The four-, five-, and six-player champion strategies remain **H262, H216, H196**, respectively.

A promising follow-up is a *coherent* variant that uses a public predeal role lottery with **full original-deal policy-conditioned Bayesian continuation**, on new paired independent 4/5/6 source deals, measuring actual target-10 victories and the high SIX collision cost. Do **not** splice H300's changed first round into H262/H216/H196's existing posterior unaltered; that would condition on the wrong opening policy. For FIVE, build on the genuine +11/600 H295 second-round same-tail result without retaining its much weaker H292 continuation. Neither H300 nor H295 warrants champion promotion or virgin championship holdouts.
