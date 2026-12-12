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
