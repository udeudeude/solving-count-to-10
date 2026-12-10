# H422: Scarce-target preemption is NOT pathwise safe in FOUR, FIVE or SIX

December 10, 2026. Constructive mathematical counterexample, independently computed before H421 original trial results. [Executable original-deck validator](h422_last_copy_counterexample.py).

H421Pull conjectures that a player should move the last surviving copy of the present target into the penultimate round, rather than obeying the existing strategy. **Its unique-target guarantee is true. A monotonic-win corollary is false.** For each count we explicitly construct a legal original 30-card deal with 3 copies of each rank, fully attributable public rows leaving target 8 with exactly two copies of 8 publicly spent, and a legal remaining one-card-per-seat position where using 9 instead of 8 in seat zero makes victory physically possible, whereas overriding to 8 makes victory physically impossible for the remaining fixed team actions.

**Public rows, with seat order 0 upward:**

- FOUR (five rows): (1,2,3,4); (5,6,7,10); (8,8,1,1); (2,3,4,5); (3,6,7,10).
- FIVE (four rows): (1,2,3,4,5); (6,7,8,8,9); (1,2,3,4,5); (6,7,7,10,10).
- SIX (three rows): (1,2,3,4,5,6); (7,8,8,10,10,9); (1,2,3,4,5,6).

All rows are legal simultaneous publicly attributable ranks, every rank occurs at most three times including still-held copies, and the target after these exact rows is 8. The remaining private hands, respectively:

- FOUR: (8,9,9), (10,2,7), (9,4), (5,6).
- FIVE: (8,9), (9,1), (10,2), (3,4), (5,6).
- SIX: (8,9), (9,1), (10,2), (3,4), (5,6), (7,7).

**Penultimate comparison:** FOUR original (9,2,4,5) versus pull (8,2,4,5); FIVE original (9,1,2,3,5) versus pull (8,1,2,3,5); SIX original (9,1,2,3,5,7) versus pull (8,1,2,3,5,7).

Original actions make no progress past target 8 in the penultimate round. But the mandatory final round can then expose 8,9,10 as three singletons, winning. The target pull exposes 8 early and progresses to 9; its remaining forced cards expose **two 9s simultaneously**, so 9 is not unique. In FOUR, both long seats retain their proper extra unused card, and no possible seventh-row choice can avoid this collision; no eighth round is invented.

**Proof status:** exact finite constructive counterexample for each count, not a probability claim. This disproves *universal win-preserving dominance*, while leaving open whether the heuristic improves average success. It does **not** claim any of the champions would have chosen the hypothetical original action on these examples, nor does it use an omniscient live policy. H421 paired original-cohort trials must answer the empirical question separately.

**Cross-disciplinary interpretation:** greedy local advancement is not a monotone potential function under per-round singleton counting. This is a temporal resource-allocation problem: advancing the clock consumes a card that might be required to ensure the proper singleton multiplicity in a later round.
