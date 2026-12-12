# H585: exact original FIVE adversarial neighborhood around the H583 Hall obstruction

**December 12, 2026, fully verified.** This is retrospective offline open-hands existence mathematics, NOT a playable private-information strategy and NOT an independent universal theorem.

The initial state is the full-rank-covered but H580/H583-reservation-incompatible original FIVE deal from [H583](H583_RANK_COVERED_FIVE_HALL_OBSTRUCTION.md):

```text
Seat 0: 6 7 7 8 9 9
Seat 1: 5 5 6 6 10 10
Seat 2: 2 2 3 3 4 5
Seat 3: 4 4 7 8 8 9
Seat 4: 1 1 1 2 3 10
```

A neighbor is formed by exchanging exactly one numerical card from one player's hand with a different numerical card in another's. This preserves all physical copies, original five-card? **Correction:** original FIVE means **five players holding six cards each**, and all six standard simultaneous one-card rounds. Numerical states are canonicalized by sorting each seat's hand. The search exhausts ALL distinct states at exchange distance 0, 1, or 2; it does not sample.

| Complete neighborhood | Distinct original physical numerical deals | H580 restricted window cert succeeds | H580 fails but complete H584 oracle constructs win | Actual complete wins constructed |
|---|---:|---:|---:|---:|
| Distance ≤1 | 136 | 108 | 28 | **136** |
| Distance ≤2 | **8,421** | 7,507 | **914** | **8,421** |

New unique states at exact distance one: **135**; at exact distance two: **8,285**. Each of all 8,421 deals received a complete physical winning row certificate, independently validated against the actual rank multiplicities and SIX-round seating. The earlier local H580 exclusion is therefore NOT evidence of an initial-game loss.

[Reproducible exhaustive neighborhood source](h585_h583_exact_swap_neighborhood.py) · [Independent two-job verification, 2/2 PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48996056060).

**Subsequent stronger H586 theorem** [universal FOUR/FIVE mathematical proof](H586_UNIVERSAL_FOUR_FIVE_WIN_THEOREM.md) now settles the initial-deal question globally, not merely in this 8,421-deal neighborhood. H585 remains a useful independent stress test of exact H584 certificates around previously troublesome concentrated hands.
