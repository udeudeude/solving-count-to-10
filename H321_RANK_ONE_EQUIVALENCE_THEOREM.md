# H321: Pointwise rank-one equivalence theorem for FOUR and FIVE

**PROVED and independently source-verified, 2026-12-09.** Proposed and frozen before inspecting all possible private-hand types. [GitHub Actions PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48260363592). This supplements H320 and earlier full-game studies.

## Theorem, scope and proof

For any legal original predeal private hand at round one in FOUR or FIVE, H262 and H216 respectively, and both corresponding H319/H318 charter modes, **play rank 1 in exactly the same circumstances**, seat by seat: a player holding two or three copies of rank 1 claims it; a player holding one copy claims only if the player is seat 0; a player holding none never claims it.

**Proof by source-path reduction:** H216's first-round `CountCertificateCharter(5,"count_rotate_certificate")` and H262's first-round `H262Opening` -> `LastCopyGuard(4,"obsolete_only")` -> `H189CountFour` -> `CountCertificateCharter(4,...)` use the H186 fixed round-zero singleton charter `(0,)`, with all private two-copy holders claiming; the last-copy guard cannot redirect an initial rank-1 play, since it only vetoes a *future* rank already publicly spent twice, and the initial public history is empty. H316's corresponding first-rank public chart is also `(0,)`, with precisely the same own-multiplicity claim test. All other first-turn card choices can differ freely.

Therefore, for **every original physical deal** the first-round number of rank-one plays, its uniqueness, and whether all three rank-one copies were played are equal for each corresponding policy. This is an *exact pointwise statement*, not an inference from 20,000 matched samples.

## Independent executable verification

`h321_rank_one_equivalence.py` exhaustively enumerates all legal first-round local private **rank multisets** with at most three copies per rank and the correct initial seat hand sizes; checks the actual incumbent and both new implementations on every type; and independently counts those types using coefficients of `(1+x+x^2+x^3)^10` and `(1+x+x^2+x^3)^9`. The polynomial method provides a separate, non-enumerative integer cross-check.

This theorem is restricted to rank-one plays in the **first** round. It says nothing about other played ranks, higher immediate chains, subsequent policy-conditioned public beliefs, or complete-game victories. The SIX incumbent H196 follows a different first-round charter, and the theorem deliberately does **not** extend to SIX. **Completed exhaustive source result:** FOUR **52,890** legal seat/private multiset types (seat counts 17,205, 17,205, 9,240, 9,240) and FIVE **22,275** (4,455 per seat); every incumbent and both alternative policies agreed with the mathematical claimant condition. All resulting exact counts independently matched the generating-function coefficients. [Passing job](https://github.com/udeudeude/solving-count-to-10/actions/runs/48260363592). No holdouts or THREE work used.
