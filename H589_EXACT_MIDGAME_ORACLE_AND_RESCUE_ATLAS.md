# H589: exact residual-game reachability, and H588 early coordination barrier

December 12, 2026. Primary: original STANDARD 4/5/6 one-card-per-active-seat, FOUR seven full rounds with two unused cards, FIVE six, SIX five. This is **offline mathematics**, NEVER a legal player knowing others' hands.

## Research question

H588 tested two lawful, independently certifiable H223 last-copy veto alternatives on the current qualified champions. Each changed an *already certain losing* champion play, yet 0 of the original FOUR/FIVE/SIX changes yielded a win. Is the correction too late in the stronger sense that **even an omniscient team coordinating every remaining round** cannot win after the corrected first divergent row? Or is an actual victory physically achievable there but unreachable by the current decentralized continuation policies?

H224 previously exhaustively studied H223-triggered **last two rounds**, using older FOUR/FIVE champions, and found two salvageable FIVE exceptions. H589 extends the question to first divergences at **any original legal round**, for the current H384/H398/H196 champions, and independently distinguishes different corrected opening rows in the bridge and shelter variants. It does NOT rediscover H223, re-prove universal initial solvability (H586), or claim a better legal policy.

## Exact mathematical theorem for arbitrary residual states

Consider any position immediately before a full simultaneous round, with target q, R available full rounds and each of n players holding at least R physical cards, possibly with surplus unused cards. Values are among 1..10 and only values q..10 still need to be counted.

A complete winning continuation of at most R rounds exists **if and only if** there are:

1. A nondecreasing map T from the needed ranks q..10 to round indices 0..R-1, admitting ties and unused or stalled rounds.
2. For each rank r, an owner s with a physical copy of r, such that no seat is designated to count two different ranks in the same row.
3. For every seat, a physical matching of its as-yet-unused cards to each unreserved seat-row slot. A physical card of a still-needed rank r must avoid the single row T(r), whereas a previously counted rank is an unrestricted filler. Unused cards may remain in hand.

**Necessity:** In an actual victory, each needed rank advances the count exactly once, and must occur uniquely in that counting row, with one actual holder. Counting rows are monotone with rank. Every other play of that rank must be on another row; even the two copies of a duplicated number cannot share its successful counting row. The remaining physical plays therefore give exactly the required matching.

**Sufficiency:** Place every reserved representative on its designated row, then fill remaining slots via the matchings. Rank r is unique in its designated row. By induction on consecutive required ranks, the count has reached at least r by the end of row T(r); it therefore reaches 11 no later than T(10). A rank counted accidentally *earlier* can only accelerate this conclusion. All plays come from actual hands, and each seat plays once in each full row. This proves the equivalence, including zero-count rounds and unequal hand sizes.

The implementation [h589_exact_private_failure_oracle.py](h589_exact_private_failure_oracle.py) exhaustively enumerates the monotone maps and designated physical owners, rejecting conflicting owner-row assignments, then solves each individual seat's remaining card-to-row bipartite matching. It stops at a witness or exhausts the finite state space, so a negative result is **an exact impossibility certificate for that particular residual position**, unlike a failed greedy search.

Independent [skeptical tests](test_h589_exact_private_failure_oracle.py) compare this algorithm against an entirely separate brute-force enumeration of all physical full-row actions in small worlds; check 4/5/6 original dealer and 7/6/5-row rules; and demand a positive control from H588's legal FOUR seed20588641724, where a weak highest-first baseline is rescued by shelter. An additional postgame physical replay verifies every actual constructed witness in official original cards.

## Frozen evaluation

Use precisely the previously frozen H588 **development** seeds, not virgin championship holdouts:

- FOUR: 20588840000..20588840299 and 20588940000..20588940299.
- FIVE: 20588850000..20588850299 and 20588950000..20588950299.
- SIX: 20588860000..20588860299 and 20588960000..20588960299.

For each baseline/bridge/shelter run: audit its first different public full row, prove H223 certificate via original owner-specific cards, independently reconstruct all hands immediately **after that divergent row**, and invoke the exact suffix oracle with the remaining original legal number of complete rounds. Archive the first-change row, rank exhaustion, exact existence answer, and (if positive) physical schedule. The full-information oracle sees all hands solely after the legal game for diagnostics, never during real policy actions.

[Reproducible four-job remote workflow](.github/workflows/h589-exact-rescue-atlas.yml). Results, source job status, numerical counts, and concrete examples must be appended **only after verified actual execution**.

### Consequences for future research

If H589 returns no positive corrected suffixes, the tested H223 solo veto is often *physically too late*: any useful change must include other participants in the divergent round or an earlier public legal action. If some are positive, there is a specific complete winning continuation to study for a legal public-history-conditioned coordination protocol. Either result is causal evidence beyond simply observing 0/27 H588 rescued games. A proof of pointwise nonregression does not imply any improvement. Three-player two-distinct-card strategy remains secondary, the seven-day pilot stays historically graded, and no virgin holdouts are used.


## All original four-job source results independently completed

[GitHub original-workflow run 49010156058: four of four jobs SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/49010156058). The four jobs independently ran the exhaustive tiny-world skeptics and 600 original 30-card deals per player count, each with the original H384/H398/H196 champion plus lawful H588 bridge and shelter. Every changed first row was proved to carry an actual H223 private predecessor monopoly certificate, and every constructed omniscient winning continuation was physically independently replayed. All six source outputs, including full individual corrected-position witnesses and their rank-depletion status, are [archived without recomputing or cherry-picking](H589_CAPTURED_EXACT_RESIDUAL_ATLAS.json).

| STANDARD variant | Original deals examined | Distinct first-H588-certificate games | Omniscient victory possible **after** corrected row | Physically impossible **after** corrected row |
|---|---:|---:|---:|---:|
| FOUR, original seven rounds | 600 | 4 | **0** | 4 |
| FIVE, original six rounds | 600 | 7 | **2** | 5 |
| SIX, original five rounds | 600 | 16 | **0** | 16 |
| **Total** | **1,800** | **27** | **2** | **25** |

For each of the 27 distinct changed deals, *both* bridge and shelter have the same yes/no exact future-winnability classification; for the two positive FIVE deals, both modes have their own physically valid winning continuation. Their original seeds are **20588950215** and **20588950290**. Importantly, both actual legally played guard continuations LOSE, so H589 separates an actual decentralized execution failure from the *existence* of a feasible alternative full-information continuation.

Of the 25 irrecoverable corrected games, **23 have already exhausted all three copies of at least one still-needed number**, as reconstructed from independently attributed public plays, including every one of SIX's 16 corrected games and FIVE's five irrecoverable games. The remaining **two** are FOUR cases in which the correction occurs in the seventh and final permitted round and counting has not reached 11, despite no currently needed rank being publicly extinct. All four FOUR first changes occur in that final round, so no later repair can be executed. Thus there were **no unexplained residual Hall-type obstructions** among these particular frozen corrections, though the exact mathematical oracle permits such obstructions in principle.

**Strong qualified negative test:** In all 1,800 original games the corrected private H588 policies delivered **zero additional game wins**, independently reported in [H588](H588_SELF_OCCLUSION_THEOREM_AND_PAIRED_STUDY.md). Of 27 points at which the original champion first proposed a provably fatal move, 25 were already beyond even perfect-information *future* rescue once the alternative was selected. The two exceptional FIVE cases identify a real but apparently difficult coordination opportunity. This is a **small selected diagnostic sample**, not an estimate of general perfect-information solvability (already universally proved for original 4/5/6 starts in H586), nor a general upper bound on a different protocol that also changes earlier or simultaneous other-seat actions.

H590 [independently verified exact local joint-row intervention](H590_FIRST_IRREVERSIBLE_COORDINATION_RESULTS.md) follows these two FIVE positions into their actual subsequent histories, finding one trajectory where **two simultaneous seats must change** at the first later irreversible row. Next, test whether that barrier persists under correct policy-conditioned Bayesian continuation rather than the known H588 deterministic off-support fallback. No live strategy was allowed to read the oracle's full hands and no virgin championship holdouts were consumed.
