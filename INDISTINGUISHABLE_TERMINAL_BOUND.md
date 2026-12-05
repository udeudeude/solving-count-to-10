# Exact one-seat information obstruction in FIVE/SIX STANDARD

**Status:** mathematical impossibility theorem, explicit physically valid counterexamples, and exact *conditional* labeled-card enumeration. This is **not** a new strategy and is **not** an estimate of ordinary-game win rates. [Source](indistinguishable_terminal_worlds.py) · [original-engine audit](test_indistinguishable_terminal_worlds.py).

## The theorem

Fix any common attributable public prefix, a player's identical private residual two-card hand, and any collection of physically possible complete terminal deals compatible with those observations. Let `W_d` be all winning binary two-round joint action vectors in world `d`. Let `A_d` be the subset of the focal player's first actions occurring in `W_d`.

1. If two salvageable worlds `d,e` have **disjoint nonempty `A_d` and `A_e`**, no deterministic protocol using only the focal player's own hand and the common public history can win in both. The player's input is identical, so the same first card must be chosen. The other players' decisions cannot fix the wrong focal action, **even if those other players unrealistically see everyone's cards**.
2. Partition the conditional labeled physical-card allocations into categories `none, only_0, only_1, both`, weighted by their correct physical multiplicities. An oracle controlling ALL seats wins on `only_0 + only_1 + both` assignments. A team in which **only the focal seat is information-limited** can win on at most `max(only_0,only_1)+both`. Therefore at least `min(only_0,only_1)` omnisciently salvageable assignments are necessarily lost.
3. Independent shared randomness, if it reveals no further information about the deal, cannot exceed this bound on expected success: an ex ante mixture of the two possible focal actions is at most their larger conditional expectation. Unrestricted public signaling *before* the fixed prefix might alter the available information, so the bound is explicitly conditional on the shared prefix.

**Proof:** An admissible focal action is a function of its private observation and public history, both identical across the pair of worlds; hence the function has the same value. By definition a different value is required for every winning profile in the other world, proving (1). In a world of the `both` category either choice can be completed by the omniscient teammates; in a `only_x` world only choice `x` can. Count the weighted worlds to obtain (2). Averaging two deterministic choice scores cannot exceed their maximum, proving (3).

## Fully constructed physical examples

The first rounds are pre-agreed seat-specific scheduled cards, with a legal fallback if a scheduled card is unavailable. In both worlds **all scheduled cards are held by their assigned seats**, all public plays and targets are identical, and seat zero sees the *same complete private observation*. First round reveals one 1, one 2, and two 3s, advancing to target 3; subsequent early rounds reveal no 3, preserving target 3. No post-deal discussion, opponents' hidden-hand reading, or extra card plays occur.

**FIVE:** Four public rounds leave two cards per seat. Seat zero holds `(5,8)` in both worlds.

- World A: `((5,8),(7,5),(8,6),(3,10),(4,9))`. Its *only* winning penultimate action vector is `(1,1,1,0,0)`: seat zero must play **8** now.
- World B: `((5,8),(7,8),(9,6),(5,3),(4,10))`. Its *only* winning vector is `(0,1,1,1,0)`: seat zero must play **5** now.

**SIX:** Three public rounds leave two cards per seat. Seat zero holds `(4,7)` in both.

- World A: `((4,7),(8,6),(3,9),(7,7),(10,5),(5,4))`. Its two winning profiles both require seat zero to play **7** now.
- World B: `((4,7),(7,3),(10,7),(5,5),(9,8),(6,4))`. Its two winning profiles both require seat zero to play **4** now.

All 32/64 indexed terminal action profiles per physical example are replayed by the unmodified one-card game engine and compared with two independent terminal scorers.

## Exact conditional value of the missing information

Condition on the constructed common public prefix, the full residual multiset and seat zero's pair. For **each** physically labeled distribution to all other seats, allow those other seats an impossible full-information coordinating oracle, but force seat zero to choose from its own information alone. The remaining physical cards are allocated uniformly among labeled physical hands; a value pair `(a,b)` has multiplicity `C(left[a],2)` for equal values and `left[a]*left[b]` otherwise.

| Conditional posterior | FIVE | SIX |
|---|---:|---:|
| Physically labeled allocations | 2,520 | 113,400 |
| Omnisciently salvageable | 1,008 (40.000%) | 84,240 (74.286%) |
| Maximum with just seat zero information-limited | **576 (22.857%)** | **58,320 (51.429%)** |
| **Unavoidable information gap** | **432 (17.143 points)** | **25,920 (22.857 points)** |
| Only seat-zero action 0 wins | 432 | 25,920 |
| Only seat-zero action 1 wins | 432 | 25,920 |
| Either action permits a win | 144 | 32,400 |

The rest are physically unsalvageable. These are **exact condition-specific counts**, not ordinary FIVE/SIX STANDARD win probabilities or general bounds on the advanced champions. The special scripted prefix is a mathematical test case, not a recommended opening.

## Consequence and unorthodox ledger

**Proved:** More computing or a stronger posterior cannot, by itself, turn indistinguishable worlds into distinguishable worlds; even permitting four or five other players to cheat with full information leaves a strict gap. **Proved:** a shared public random coin uncorrelated with private cards cannot eliminate the gap. **Hypothesis for future testing:** Prearranged earlier *costly, attributable* action codes might reveal enough distinguishing information to overcome some terminal conflict at the cost of consuming useful cards. Test their *net* effect on untouched full-game physical deals separately for FOUR/FIVE/SIX. Earlier simple temporal-cut protocols were empirically negative; do not recycle them under a new name.

**Boundary:** This argument does not prove the present FIVE/SIX champions are optimal or establish the global gap relative to their fixed-prefix full-information oracle. It demonstrates a genuine **information-theoretic obstruction** and supplies a testable way to upper-bound any chosen public belief state, distinct from the earlier omniscient-only ceiling.

## A constructive one-bit timing code resolves BOTH counterexample worlds

The obstruction depends on the **same** public prefix. The source-engine-tested
[legal one-bit timing policy](indistinguishable_terminal_worlds.py)
demonstrates exactly how changing the public prefix can defeat that obstruction.

Before the deal, every seat agrees that seat 1 may reverse the timing of its
scheduled second- and third-round cards, based only on **its own current
hand**. In FIVE the private marker is holding 5; in SIX it is holding 6. In both cases the signal swaps **1 and 2**, already obsolete after the first round. The second-round
attributed public play broadcasts the bit. All players then use a
previously agreed, publicly selected terminal action codeword.

- FIVE world A reveals the penultimate `(8,5,6,3,4)`; world B reveals
  `(5,8,6,3,4)`. Both count through 10, and the two worlds spend exactly
  the same earlier card multiset.
- SIX world A reveals `(7,6,3,7,5,4)`; world B reveals
  `(4,3,7,5,8,6)`. Both count through 10.
- The single simultaneous play per seat per round, identical total cards
  spent before the endgame, and no after-deal speech are preserved.
  The swap happens after the target already became 3, so neither timing
  change alters counting progress in these two examples.

**Proved and original-engine replayed**: A single bit transmitted by
**when** an otherwise expendable public card is played can coordinate
victories that are impossible under an unchanged public history. This
constructive mechanism does **not** imply that the highly contrived
witness-specific protocol beats actual champions on random deals; a
generalized timing code might incur substantial opportunity costs and
must be tested on paired untouched physical deals.

Independent literal physical-copy enumeration, not relying on the
weighted recursion or its terminal scoring routine, reproduces ALL
four census categories exactly for FIVE and SIX:
[independent_labeled_census.py](independent_labeled_census.py).

### Obsolete timing-exchange lemma (stronger constructive result)

Let the public target before round r be `t`. A seat privately holds two
distinct numbers `a,b<t`, which its pre-agreed protocol would reveal in
rounds r and r+1 respectively. Assume every other player's plays in both
rounds are independent of whether this seat reveals `a,b` or `b,a`,
and that all intervening players retain their ability to act.

**Then swapping their order does not change either target transition or
the remaining physical cards after round r+1.** Both numbers are already
obsolete and targets never decrease; neither can contribute to counting in
either round. Yet the **attributed public order** distinguishes the two
possibilities, transmitting one bit. If others alter their intervening
decisions in response to the signal, that invariance claim needs renewed
proof, not assumption.

The revised explicit FIVE and SIX examples use exactly this stronger
construction. Target becomes 3 after round 1, then seat 1 reveals **2,1**
in witness A versus **1,2** in witness B during rounds 2 and 3. All other
early actions follow the same precommitted schedule, and both terminal
completions are victorious. Thus the bit costs **zero additional cards and
zero counting progress in these demonstrated histories**. It is not
universally free on arbitrary deals where two distinct already obsolete
cards may be unavailable or where teammates react during the exchange.
