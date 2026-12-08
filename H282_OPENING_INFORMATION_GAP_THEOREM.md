# H282. The first-round information gap is already provable

**8 December 2026. Exact mathematical theorems and exhaustive finite checks, not a playable winning strategy or a new champion.** Source: [h282_first_round_gap.py](h282_first_round_gap.py); independent skeptics: [test_h282_first_round_gap.py](test_h282_first_round_gap.py). Original one-card STANDARD game: exactly three physical copies of each rank 1..10; FOUR sizes 8/8/7/7, FIVE 6 each, SIX 5 each; all active seats play simultaneously and publicly attributed; no discussion after dealing.

## Theorem A: centralized first-round progress has a sharp count transition

For any original physical deal, an omniscient retrospective scheduler can make **exactly one rank-1 and exactly one rank-2 card appear in the first round** if and only if the combined six copies of ranks 1 and 2 do **not** all belong to a single seat. Thus SIX always admits first-round counting of 1,2; FOUR and FIVE do not universally admit it. Each count universally admits at least rank 1, but SIX **cannot** universally count 1,2,3 in the first round. Consequently the exact guaranteed maximum consecutive first-round prefix under *centralized complete hand knowledge* is FOUR 1, FIVE 1, SIX 2.

**Proof:** Rank-1 holders A and rank-2 holders B admit distinct representatives except when both support sets consist of the same single seat. In that case all six target cards are in that seat, preventing simultaneous distinct plays. For FOUR and FIVE, any unappointed player has a card outside {1,2}, unless all six pair cards belong to one hand (already impossible). For SIX, a seat holding five of the pair's six cards has no outside filler and must be appointed; it necessarily holds both ranks, and the single remaining target card lies in another seat and is of one rank, so appoint these two seats for opposite ranks. If no seat holds five pair cards, every other seat has an outside filler. This proves the iff condition. Counting rank 1 alone is universally possible because each seat has at least five cards but only three rank-1 copies exist, allowing other seats to avoid 1. For the SIX three-rank obstruction, put [1,1,1,2,2] in seat 0 and [2,3,3,3,4] in seat 1, and divide the remaining legal twenty cards among seats 2..5; all nine copies of ranks 1,2,3 lie in only two seats, so three different rank claims cannot occur simultaneously. FOUR/FIVE counterexamples put all six copies of ranks 1 and 2 in one long hand and distribute the rest legally.

Uniform original shuffle: the exact probability the physical opening 1+2 is impossible is the probability all six earmarked card slots fall into one seat:

| Players | Bad slot arrangements / choose(30,6) | Probability |
|---|---:|---:|
| FOUR | 70 / 593775 | 0.01178898% |
| FIVE | 5 / 593775 | 0.00084207% |
| SIX | 0 / 593775 | 0% |

This is an *existence* theorem under omniscience; original strategy may not know which ranks other players hold. The FOUR/FIVE impossibility occurs extremely rarely in uniformly random deals, so the sharp worst-case asymmetry alone does not predict win-rate improvement.

## Theorem B: no no-talk strategy guarantees even a first-round 1

For each n in {4,5,6}, construct choose(n,3) complete original legal deals indexed by which **three distinct seats hold one 1 each**. Partition the 27 non-1 cards into a fixed private filler portion of size (seat capacity minus one) for every seat, plus exactly n-3 spare fillers. In world S, seats in S receive 1 and nonholders receive one of the spare fillers. Every seat's entire private hand **when it holds 1** is identical across all worlds containing that seat. Public history before the first play is empty.

For any deterministic privately executable first-round protocol, each seat i therefore has a fixed bit b_i saying whether it plays 1 when it holds its fixed holder-hand. Correct counting of 1 in world S requires sum(i in S) b_i = 1. No bit-vector works for *every* three-seat subset S of n>=4. This remains true despite unequal FOUR hand sizes, public seat identifiers, preagreed role tables and arbitrary computations on one's own cards. Conditioning on a shared or private random seed reduces any randomized protocol to one such deterministic vector.

Furthermore with uniform random S among these constructed worlds, a fixed bit-vector with k ones succeeds exactly k*choose(n-k,2)/choose(n,3) times. Enumerating k yields:

| Players | Legal indistinguishability worlds | Best successful worlds | Average success ceiling | Best k |
|---|---:|---:|---:|---|
| FOUR | 4 | 3 | 75% | 1 |
| FIVE | 10 | 6 | 60% | 1 or 2 |
| SIX | 20 | 12 | 60% | 2 |

Averaging then proves: **for every randomized no-talk first-round policy, some legal original dealt hand in this family has probability of counting 1 at most the stated bound**. This is a legitimate distributional lower bound and a worst-deal guarantee limit, *not* a bound on win rates over uniformly shuffled original decks or later rounds. A predeal uniformly randomized fixed k-seat claimant set achieves those averages in this special family, but that does not imply global game optimality. First-round failure need not prevent later success.

## Independent verification and scope

The finite checker directly tested **4,755 feasible seat-occupancy profiles** (400 FOUR, 1,225 FIVE, 3,130 SIX), covering 11,875,500 different rank-1/rank-2 original colored slot placements *per player count* via exact integer multiplicity weights. Zero discrepancies with the constructive iff theorem. A separate skeptical suite enumerates every legal first-round bit pattern, checks all original full-deck indistinguishability worlds, counterexamples and original game.py physical one-card replay. No live opponent's unplayed hand was ever given to a proposed player policy; offline omniscience appears only in marked constructive existence checks.

**Interpretation:** H279/H280's physical feasibility versus weak live coordination is no longer merely a simulation discrepancy. Already at the first simultaneous play, complete-information feasibility and universally correct own-hand-only action are mathematically different. The natural future research question is how public subsequent attributed plays bridge that gap, and whether such protocols yield *more complete-game victories on independently frozen paired original decks*. This theorem does not prove the universal H281 five-round SIX fixed-pair conjecture.
