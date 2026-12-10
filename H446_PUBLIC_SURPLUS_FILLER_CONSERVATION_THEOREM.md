# H446: the public surplus versus obsolete-filler conservation identity

2026-12-10. **Exact mathematical identity**, not an empirical success rate or proof that a particular strategy wins.

For an original 30-card game containing three copies of each rank, after `k` public simultaneous rounds of `p` active players let `t` be the next required rank, and let `c_v` be the publicly attributed number of copies of rank `v` already played. Define `r_v = 3 - c_v`.

* `N = 30 - pk` is the number of physically unplayed cards.
* `O = sum_{v<t} r_v` counts unplayed **obsolete filler** cards.
* `L = # {v in t..10 : r_v > 0}` counts live needed ranks.
* `S = sum_{v=t}^{10} max(0, r_v - 1)` counts all *surplus* necessary-rank copies beyond one surviving copy of each live rank.

Then, for every legal public history,

**S + O + L = N.**

Proof: partition the remaining physical deck into obsolete and still-needed cards. Each live needed rank contributes exactly one baseline copy and `r_v-1` surplus copies; each extinct needed rank contributes zero. Summing gives `N=O+L+S`. No independence, random-shuffle or game-strategy assumptions are needed.

**If no still-needed rank has become extinct**, `L=11-t`, hence

**S + O = 30 - pk - (11-t).**

For the last-two-round measurement point: FOUR uses `k=5,p=4,N=10` (including its two cards that ultimately remain unplayed); FIVE uses `k=4,p=5,N=10`; SIX uses `k=3,p=6,N=12`.

**Interpretation:** at a *fixed public target and fixed rank-survival status*, additional surviving copies of necessary ranks mean correspondingly **fewer** obsolete cards available as harmless fillers. A high public-surplus reading can therefore mark either helpful redundancy or dangerous scarcity of filler actions. Its sign is not mechanically determined. H444 independently measured this signal against the existing H443 archive, and H445 prospectively tests its sign on genuinely fresh original deals. Exact conservation is no reason to claim a winning new strategy.

The signal uses only PUBLIC counts, so it is genuinely available without private-card disclosure. Yet no combination of these public counts can reconstruct seat-level card co-location in general (H436). Neither the exact identity nor a statistical association can be used as actual hidden-hand knowledge.
