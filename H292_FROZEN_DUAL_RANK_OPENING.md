# H292 frozen dual-rank private opening: FOUR/FIVE/SIX STANDARD

Registered 2026-12-08 before any GitHub experiment outcomes. This study concerns original 30-card, one-card-per-active-player STANDARD games. No three-player work.

## New problem, not a repeat of H186

H186 already optimized the rank-1-only private multiplicity opening and obtained FOUR 3108/4060, FIVE 2836/4060, SIX 2560/4060 unique first-rank plays. H290 subsequently optimized a restricted presence-only publicly nominated rank-1 opening. H282/H286 established worst-deal no-talk information limits.

H292 instead jointly optimizes EXACTLY ONE rank 1 AND EXACTLY ONE rank 2 in round one, using only each seat's private pair (number of 1s, number of 2s). An action is 1, 2, or 0 (some rank >2), respecting that only one card can be played and 0 is impossible if a hand is entirely composed of ranks 1/2.

## Mathematics

Original seat capacities are 8/8/7/7, 6/6/6/6/6, and 5/5/5/5/5/5. There are D=C(30,3)*C(27,3) = **11,875,500** equally likely labeled rank-1/rank-2 placements. A count profile (a_i,b_i) has mass PRODUCT_i [C(s_i,a_i) C(s_i-a_i,b_i)], subject to sum a_i = sum b_i = 3. For privately preagreed seat codebooks f_i(a_i,b_i), sum this mass over profiles where exactly one seat selects 1 and exactly one selects 2. These sums are exact for every codebook.

Forty deterministic seeded coordinate-ascent restarts (seed=292) found these INTEGER local objectives; this is **NOT proof of global codebook optimality**, only verified achievable lower bounds after independent checking:

| Count | Initial joint-priority table | Best selected joint codebook | Gain |
|---|---:|---:|---:|
| FOUR | 6,285,300/D (52.9266%) | 6,458,564/D (54.3856%) | +1.459 percentage points |
| FIVE | 5,353,640/D (45.0814%) | 5,397,020/D (45.4467%) | +0.365 percentage points |
| SIX | 4,449,000/D (37.4637%) | 4,960,100/D (41.7675%) | +4.304 percentage points |

The larger SIX opening improvement is an immediate event, NOT a complete-game win-rate improvement. These numbers do not contradict H286 worst-deal information barriers.

## Playable challenger

At opening, a player consults only their hand and a preagreed count-table entry. If the table prescribes 1 or 2 they play it; 0 means spend another available rank >2, preferring a normal H186 opening move if also >2. After round one, all players use CountCertificateCharter(players, count_first_certificate) as a non-Bayesian continuation. We deliberately DO NOT reuse the original H196/H216/H262 posterior following an altered opening. Public attributable plays, no discussion, private hands, and unequal FOUR hands are respected.

## Prospective experiment

Two independent 300-deal development blocks per count, with exactly matched original-deck deals for H292, H186 same-continuation reference, and current true champions. FOUR 2036920100/2036921100; FIVE 2037920100/2037921100; SIX 2038920100/2038921100. Every game gets independent physical replay and attributable-seat checks. Outcomes include full-game victories, first-round 1+2, exact paired two-sided discordant-pair probabilities, rescue/regression seeds, and changed opening frequency.

Promote only if BOTH count-specific development blocks show strictly positive net true victories over champion AND pooled exact paired p<0.01. THEN independently confirm on untouched two >=3000-game holdouts; otherwise no promotion. Original champion registry FOUR H262, FIVE H216, SIX H196 remains frozen pending evidence. Never tune the H292 candidate on its development outcome.

## Skeptical falsifiers

Earlier 1+2 progress may consume indispensable later rank resources. Codebooks may be coordinate-local, not global optima. A full-hand policy may beat multiplicity-only information. An H186 non-posterior continuation may be substantially weaker than the genuine champions. The H186 identical-tail comparator explicitly diagnoses this last confounder. Neither local objective nor central hindsight data counts as actual victory evidence.
