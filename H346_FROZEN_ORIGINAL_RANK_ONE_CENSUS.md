# H346 frozen before outcomes: first-reveal contest on original 4/5/6 cards

Registered 9 December 2026 before seeing H346 cohort outcomes. Exact H345 is a first-rank theorem, not a full-game policy result. Source: [H345 theorem](H345_FIRST_RANK_OCCUPANCY_THEOREM.md), [H346 frozen executable](h346_original_first_rank_census.py), and [skeptical tests](test_h346_original_first_rank_census.py).

**Question:** Does permitting a two-copy holder of rank 1 to play alongside a publicly nominated singleton holder improve immediate rank-1 counting relative to qualified champions? This might hurt later rounds; that is explicitly outside H346's tested objective.

Preagreed, own-hand-only one-card opening policies: (1) each variant's actual qualified champion H262/H216/H196 first move; (2) H345 one public singleton nominee seat0 plus any private 2/3-copy majority; (3) H344 collision-free nominee plus private triple monopoly; (4) private 2/3-copy majority with no nominee; and (5) SIX only, two singleton nominees seats 0 and 1 with 2/3-copy majority. For abstention choose the smallest non-1 card as a legal witness; every initial hand has at least five cards, so this is always possible. Filler selection does not affect first-rank counting but would affect subsequent game decisions.

**Frozen original physical 30-card seeds**, two independent **5,000**-deal blocks per variant, 30,000 deals total:
- FOUR 8/8/7/7: 13461000000 and 13462000000.
- FIVE 6 each: 13561000000 and 13562000000.
- SIX 5 each: 13661000000 and 13662000000.

Use the exact original game.deal seeded Python shuffle, then invoke actual champion first-turn behavior with the identical seed+10,000,000 random stream and ascending seat order as the real game. For every policy score number of first-reveal ones exactly one (rank1 counted), zero (stall), two (collision, last copy survives), three (irreversible rank1 extinction). Report paired rank1 success rescues/regressions against the champion, approximate 95% paired uncertainty, and first witness seeds. H345 physical enumeration predicts its own success on independent original deals: FOUR 3108/4060, FIVE 2836/4060, SIX 2560/4060. No tuning from the H346 evaluation data.

**Frozen limits:** This experiment is ONLY a public first-row target-1 event test, NOT complete-game victories. Early filler resource sacrifice and changed policy-conditioned late-game Bayesian inference can reverse any local advantage. H342 established that naive rotation/filler destroys needed ranks. H338 proves why altered openings require freshly reconditioned physical posteriors, not the unchanged H262/H216/H196 terminal optimization. No virgin original championship holdouts and zero three-player two-card computations. Each block must be reported independently regardless of result.

**Wild SIX tie:** H345 predicts one and two singleton nominees are tied on success (2560/4060), but two nominees cause 1000/4060 double-one collisions versus 250/4060 under one nominee. Record both metrics; maximizing immediate first-rank chance alone conceals a fourfold collision burden.
