# H239: strict rescues exist in FULL reachable ORIGINAL STANDARD games

7 December 2026. Constructive proofs for all three priority counts. This supplements [H239's frozen theorem and comparative trial](H239_DUAL_MONOPOLY_THEOREM_AND_FROZEN_PROTOCOL.md) and corrects the limitation of synthetic cut examples. These are fully specified original 30-card **legal reachable games**, but their reference policy is a **pre-agreed, own-hand-only scripted policy**, NOT the optimized H220/H216/H196 champions. Therefore **NOT evidence of a champion win-rate improvement**.

All rows in each prefix are **simultaneous publicly attributable plays**, in seat order. All scripts are fixed *before the deal* and require neither postdeal discussion nor looking at other players' hands. If a player lacks the scripted card, they choose their own minimum instead. The specially constructed deals always have the scripted choices. Final rounds are compulsory.

## FOUR, short hands 8/8/7/7

Prefix six simultaneous rounds:

```
1 2 3 4       -> target 5
5 6 7 8       -> target 9
9 9 10 10     -> target stays 9 (collision)
1 1 5 5       -> target 9
6 6 7 7       -> target 9
8 8 3 4       -> target 9
```

Residual seat hands: `(9,10),(2,3),(2),(4)`. Every rank 1..10 occurs three times across the full original deal. Exactly two 9s and two 10s were previously played publicly.

Reference penultimate `10,2,2,4`: current target 9 cannot count; compulsory final `9,3` loses. H239 candidate penultimate `9,2,2,4`: target moves to 10; compulsory final `10,3` counts 10 and **wins**.

## FIVE, five equal six-card hands

Prefix four rounds:

```
1 2 3 4 5      -> target 6
6 7 8 8 10     -> target 8
9 9 10 1 2     -> target 8
3 4 5 6 7      -> target 8
```

Residual seat hands: `(8,10),(9,1),(2,3),(4,5),(6,7)`. Two 8s and two 10s have already been publicly spent.

Reference penultimate `10,9,2,4,6` leaves target 8; compulsory final `8,1,3,5,7` loses. H239 penultimate `8,9,2,4,6` advances directly to 10; compulsory final `10,1,3,5,7` **wins**.

## SIX, six equal five-card hands

Prefix three rounds:

```
1 2 3 4 5 6       -> target 7
7 8 8 9 9 10      -> target 8
3 4 5 6 7 10      -> target 8
```

Residual seat hands: `(8,10),(9,1),(2,3),(4,5),(6,7),(1,2)`. Two 8s and two 10s have already been publicly spent.

Reference penultimate `10,9,2,4,6,1` leaves target 8; compulsory final `8,1,3,5,7,2` loses. H239 penultimate `8,9,2,4,6,1` advances to 10; compulsory final `10,1,3,5,7,2` **wins**.

## What is proved and what remains unknown

For each priority count, strict H239 improvement over **some privately executable, publicly pre-agreed strategy** is genuinely achievable, not merely imaginable at an unreachable cut. The proof that a certified swap never regresses applies to **every** original deal and simultaneous opponent choice. An actual improvement over the historical optimized champions remains a separate empirical proposition tested by [H239's independent original-deal paired workflow](.github/workflows/h239-certified-dual-monopoly.yml). Reproducible [source using ORIGINAL game.play and independent_replay](h239_reachable_standard_witness.py) verifies physical multiplicities, all legal choices, complete count histories, no early intervention, and compulsory last rounds.
