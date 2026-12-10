# H367: Authentically legal FOUR three-seat coordination barrier (9 December 2026)

**New exact original physical 30-card construction, separate from H366 FIVE/SIX.** This specifically corrects the high-risk earlier-four-player methodological problem: only SEVEN full simultaneous four-seat one-card rounds are legal, with initial hands **8/8/7/7**, and **one original card in each eight-card seat remains unused**. No eighth round is introduced. It extends [H366 higher-order coordination](H366_HIGH_ORDER_TERMINAL_SYNERGY.md) to the third primary player count.

## Concrete attributed, physically legal 5-round public prefix

Every row below represents simultaneous one-card plays in seat order (0,1,2,3). Every seat may execute a precommitted instruction based on seat, public round number and its own available cards, with no discussion or hidden-hand revelation after the deal.

| Round | Public plays | Counting target after |
|---|---|---|
| 1 | 1,2,3,4 | 5 |
| 2 | 5,5,6,6 | 5 |
| 3 | 2,3,4,7 | 5 |
| 4 | 3,4,7,8 | 5 |
| 5 | 9,9,10,10 | 5 |

After these five rows, remaining private hands by seat are **(2,9,8), (8,1,5), (10,7), (1,6)**, of lengths 3/3/2/2. Together with the five public rows, they constitute precisely three copies each of ranks 1..10 and initial hands 8/8/7/7. Two full rounds remain.

Consider losing round-six joint choice **(2,8,10,1)**. Even if the team receives *perfect information and may jointly choose every legal seventh-row card*, there is **no** winning completion under that opening. More strongly, exhaustively considering each alternative sixth-row choice among all players, **no first-row deviation affecting fewer than THREE players can have any winning seventh-row completion**. However, switching the sixth row to **(2,5,7,6)** (changing seats 1,2,3 together) counts ranks 5–7; row seven **(9,8,10,1)** then counts ranks 8–10 and wins. Long-hand seats 0 and 1 still have **exactly one unused card each** after seventh row.

## Exhaustive certificate

The sixth-round choice space is **3×3×2×2 =36 profiles**. After any such choice, the seventh-round choice space is **2×2×1×1 =4 profiles**, totalling **144 fully enumerated legal 2-row continuations**. Precisely **three** winning full continuations exist:

| Round 6 | Round 7 | Seats changed from losing round 6 |
|---|---|---:|
| (2,5,7,6) | (9,8,10,1) | 3 |
| (8,5,7,6) | (9,8,10,1) | 4 |
| (8,5,7,6) | (9,1,10,1) | 4 |

Thus the minimum coalition size for changing the chosen sixth-row actions to permit a win from this particular losing baseline is **exactly THREE**. This is a mathematical existence statement about a constructed original physical game and an offline counterfactual, **not** a claim the H262 champion reaches this fixture or that the live players know each other's remaining cards.

[Standalone exhaustive code](h367_four_legal_synergy.py) · [separate skeptical implementation and original-deck tests](test_h367_four_legal_synergy.py) · [dedicated source workflow](.github/workflows/h367-four-legal-synergy.yml).

H366's frozen independent matched ORIGINAL deals for 4/5/6 will establish whether meaningful oracle-rescuable headroom actually occurs under champion-generated public prefixes. The H367 construction cannot establish prevalence or a better playable policy. A predeal coordination codebook must obey each seat's own-hand/public-only information restriction. The unorthodox implication is that even giving a genie control of the seventh row does not allow a single or pair correction in the sixth to recover the game.

**Status at registration:** exhaustive mathematical result checked by a second independent local enumeration; repository skeptical source workflow submitted and independent run not yet confirmed. No untouched championship seeds or three-player special-variant research. Qualified FOUR H262 / FIVE H216 / SIX H196 unchanged. The Dec2–8 pilot retains its corrected historical verdict and is not retroactively credited.
