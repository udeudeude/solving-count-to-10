# H610: sharp graph-coloring ceiling for public one-bit target access

**December 12, 2026. Exact restricted-protocol theorem, independent of H609's empirical outcomes.** This is classical graph-coloring mathematics applied specifically to the prospective H609 TWO-unplayed-current-target public-role design. It is **not** a new result in graph theory, a global win-rate upper bound, or a theorem excluding richer own-hand/public-history strategies.

## Proposition: perfect one-shot target de-collision is impossible on a triangle

Fix a legally public history and assume exactly TWO unplayed copies of the current target, held by TWO DISTINCT seats, each with another card to submit. Suppose the team's preagreed access policy assigns each seat a public binary permission `a_i in {0,1}` and each target holder submits target **if and only if** authorized. The team wants the next simultaneous row to contain exactly one copy of the target for **every feasible holder pair**.

For distinct holders `i,j`, precisely one target appears if and only if `a_i != a_j`. Let graph G have seats as vertices and an edge for each feasible holder pair given the public state and protocol assumptions. A single public binary permission codebook guarantees exactly one target on every possible holder pair **if and only if G is bipartite**, with authorizations given by any proper two-coloring. Any triangle or other odd cycle makes guaranteed one-shot progress impossible under this restricted mechanism.

In particular, if **every** holder pair among n >= 3 seats is possible, G is the complete graph K_n and is not bipartite. No deterministic one-bit public seat assignment can ensure a unique current target across all such worlds. Using a public random seed cannot guarantee certainty either: each deterministic seed fails on some edge, and success probability one for all edges would require every positive-probability seed to color every edge.

## Sharp minimax under uniformly distributed holder pairs

If exactly two distinct holders are sampled uniformly from all `C(n,2)` pairs, assigning permission to k seats makes precisely `k(n-k)` cross-partition holder pairs successful. Thus the maximum exact chance of one immediately unique target is

`floor(n*n/4) / (n*(n-1)/2)`,

attained by a balanced partition. This is an average over the **explicit artificial uniformly random ownership-pair model**, not over original physically dealt complete games. It is also a bound for arbitrary mixtures of public permissions because each deterministic partition already obeys it.

| STANDARD players | Possible distinct holder pairs | Best one-bit public codebook successes | Fraction |
|---|---:|---:|---:|
| FOUR | 6 | 4 | 2/3 |
| FIVE | 10 | 6 | 3/5 |
| SIX | 15 | 9 | 3/5 |

The parity turnstile in H609 assigns balanced groups, so under this restricted model no alternative *static binary permission partition* is better. However, FOUR's protected long-seat H384 decision law and private duplicate holders violate the simplifying assumption, so the raw ratio must **never** be applied to FOUR's observed game win rate. FIVE/SIX use the forced-authorized variant only in eligible penultimate cases; missing the current target in a particular row is not necessarily losing the whole game.

## Falsifiable implications and constructive escape routes

1. If public history and role-compatibility eliminate an odd cycle of feasible holder pairs, a lawful two-coloring can genuinely provide guaranteed target uniqueness on that state. Determining the relevant feasible graph under a *self-consistent policy posterior* is an important follow-up, not a source of opponent-hand information at runtime.
2. If every candidate pair remains possible, no seat-only public binary permission design can reliably solve the collision. Repeated rounds with evolving public history, private duplicate-card certificates, richer private-hand rules and deliberate multi-rank progress can escape this restricted impossibility. More authorization bits alone cannot solve the same one-shot all-pairs specification if each seat has a fixed yes/no action per state.
3. A probability-maximizing codebook based on a nonuniform and calibrated public-history posterior may do better than arbitrary parity, even though the uniform-pair bound stays true under its stated assumptions.

[Reproducible independent exact enumeration](h610_holder_graph_access.py) · [Skeptical exhaustive tests](test_h610_holder_graph_access.py). No new championship holdouts, no THREE optimization; all resource allocation remains FOUR/FIVE/SIX STANDARD.
