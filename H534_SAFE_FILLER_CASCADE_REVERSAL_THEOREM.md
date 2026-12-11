# H534: exact cascade-reversal theorem for "safe" private fillers

December 11, 2026. This is an exact **restricted local mathematical statement**, checked by exhaustive rank-mask enumeration and by two actual legal 30-card FIVE deals. It is not a full-game winning policy or an inference from opponents' hidden hands. Its motivation is the completed H533 prospective 3,000-original-deal second-round intervention and its actual SIX counterexample.

## Statement

Fix a public history with current required rank `t`, and a simultaneously selected row of one card per active seat. Fix all other seats' actions. Suppose an acting seat originally proposes `t`, but instead plays either:

1. A privately held obsolete `u<t`; or
2. A privately held future `u>t` of which this seat holds at least **two** copies *before* the row, leaving at least one private `u` after playing one.

It retains its original private `t`. Let `A` be the original post-row target and `B` the changed post-row target. If the changed row creates a **newly fatal publicly exhausted necessary rank** `r` that was not fatal after the original row, then:

**(i)** `r` is neither `t` nor the replacement `u` (where `u>t`);  
**(ii)** `B <= r < A`.

Thus the allegedly safe substitute cannot itself exhaust its own replaced future rank, nor can it exhaust the withheld current target. Yet changing the earlier singleton chain can strand a **third** rank `r` that the original row would successfully have counted. Public future-rank death can therefore become *more likely* even without physically exhausting either of the altered ranks.

### Proof

The player still privately holds its target `t` after substituting, so strictly fewer than three physical copies of `t` have been publicly played. In case (2), it also still privately holds a `u`, so strictly fewer than three copies of `u` have been played. For any other rank `r`, total public expenditure is unchanged, since all other simultaneous actions are fixed. If it is exhausted and uncounted after the changed row but was not already exhausted and uncounted after the baseline, then the unchanged expenditure of exactly three copies means it **was already counted** in the baseline: `r<A`. It remains necessary in the candidate: `r>=B`. Consequently `B<=r<A`, proving the stated containment. The proof applies to FOUR, FIVE and SIX (and, subject to one-card semantics, more broadly); it does not assert that the changed row improves anything.

## Exhaustive bounded independent check

[h534_safe_filler_cascade_theorem.py](h534_safe_filler_cascade_theorem.py) enumerates all admissible public counts and all simultaneous other-seat contributions for a current target 3 and ranks 3/4/5, with physical at-most-three copies, an unplayed owned target 3, and for the duplicate-future arm an unplayed owned rank 5. This is a deliberately bounded rank-mask exhaustive check; **some rank masks need not extend to complete original games**. Separate complete physical witnesses below establish strict realizability.

| STANDARD players | Obsolete masks checked | New necessary fatality after safe substitution | Duplicated future masks checked | New necessary fatality after safe substitution |
|---|---:|---:|---:|---:|
| FOUR | 425 | 33 | 155 | 9 |
| FIVE | 520 | 36 | 173 | 9 |
| SIX | 572 | 36 | 179 | 9 |

Every new fatality satisfies the exact theorem, with zero containment violations. The numbers count local admissible rank-mask cases, **not frequencies or probabilities** under a random 30-card deal. Independent tests are [test_h534_safe_filler_cascade_theorem.py](test_h534_safe_filler_cascade_theorem.py). **Independent verification COMPLETE:** [H534 source and complete original physical witness workflow run 48879740049](https://github.com/udeudeude/solving-count-to-10/actions/runs/48879740049) finished SUCCESS. All bounded-matrix exact counts, original-deck FIVE witness executions, and standard 4/5/6 unit tests passed.

## Actual complete 30-card physical witnesses

Both original FIVE hands are in the executable theorem source and contain exactly three copies of each rank, six cards per seat. Public first row plays `(1,2,4,4,9)`, correctly advancing from 1 to **3**. The baseline second simultaneous row `(3,4,5,7,8)` advances through ranks 3, 4, 5 to **6**, and rank 4's third physical copy is counted. Replacing seat 0's rank 3 with **obsolete 1** instead leaves the count at **3** and all three rank-4 copies spent: rank 4 becomes fatal. A separate fully legal original deal allows seat 0 to replace rank 3 with rank **6 while holding two copies of 6**. It again stalls at 3 and kills rank 4. The rank-6 substitute is privately duplicated, so its own rank is not exhausted.

A more important **prospective original SIX experiment witness** is H533 deal **20411460190**: common authentic H196 first row `(4,1,9,4,2,7)` counts to 3; authentic second row `(6,3,4,5,10,1)` counts through rank 6 to target **7**; H533's privately duplicated safe future filler changes seat 1's proposed 3 to **5**, so the second row `(6,5,4,5,10,1)` stalls at 3 and publicly exhausts rank 4. This was observed in the frozen source comparison, not invented as a proof illustration; see the immutable [H535 original outcome archive](H535_CAPTURED_H533_ORIGINAL_SECOND_ROUNDS.json).

## Consequence

A safe filler needs **cascade awareness**: avoiding exhaustion of the *substituted card* is not enough. A useful future protocol must preserve or compensate for contiguous ranks that other seats may be counting simultaneously. No qualification, full-game promotion or untouched championship holdout is involved.
