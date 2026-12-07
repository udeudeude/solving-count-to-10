# H243 mathematical correction: an obsolete-card choice is NOT automatically a decodable bit

**Exact theorem (verified by exhaustive finite codebook search).** Fix a public target and a sender. Let S(H) denote the numerically obsolete ranks held in private state H. A one-round, public-rank-based **zero-error** binary code with globally agreed public decoder exists for every possible private hand if and only if there is one shared two-coloring of the obsolete rank alphabet such that **every** S(H) contains at least one rank of each color. More than one safe card in every private hand is necessary but **not sufficient**.

For hands with exactly two obsolete choices, the collection of rank pairs is a graph. The required codebook is a proper two-coloring of every edge, so it exists **exactly when this support graph is bipartite**. A triangle is a complete obstruction.

**Concrete counterexample:** The sender's safe action support is one of `{2,4}`, `{4,6}`, `{2,6}` at public target at least 7, and in every one of these situations the sender might need to transmit either bit. All three possible hands have two immediately count-neutral choices. Nevertheless, no publicly agreed binary rank decoder works on all three: every pair would need opposite colors, which is impossible on the triangle. Exhaustively checking all **8** binary rank labelings confirms 0 universal codebooks; the best covers only **2 of the 3** supports. These are abstract supports; this is not a measured statement about their frequency in champion play or proof that this particular support family shares one reachable public prefix.

Conversely, each one of H242's **fixed** constructed two-rank pairs `{5,7}`, `{2,7}`, or `{3,4}` *individually* admits a perfect codebook. The difference between one specially engineered support and the full conditioned ensemble is essential.

The zero-error theorem applies only to a single action communicating a bit via its observable rank with a fixed globally shared decoder. A sender could instead use timing, multiple rounds, erasure conventions, or more elaborate public history to expand the channel. Such constructions must remain privately executable and costed in the actual game.

**Research implication:** H243's natural census establishes availability of alternative obsolete actions and exact reversible two-round resource-neutral swaps, but their **decodable information capacity is a separate quantity**. The next count-specific experiment should reconstruct the *policy-conditioned support family* of own-hand options at the same public histories and optimize an action-relevant codebook, measuring error/erasure probability and actual victories, not merely candidate incidence.

[Executable exact search](h243_zero_error_codebook.py) | [Skeptical tests](test_h243_zero_error_codebook.py) | [H243 preregistered natural census](H243_FROZEN_NATURAL_SIGNAL_CENSUS.md).
