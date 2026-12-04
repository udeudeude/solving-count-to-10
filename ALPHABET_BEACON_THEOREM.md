# Alphabet beacon: an almost error-free two-symbol channel (Session 55, 2026-12-04)

## Legal convention and exact physical theorem

The game contains exactly three physical copies of each value 1..10. In six-player STANDARD each seat begins with five cards and publicly reveals **one** card each active round. Revealed actions are attributable by seat. After dealing, no discussion or revelation of private hands is allowed.

Under the frozen RebalancedSix first-round book, seat 0 cannot ordinarily play 10. Existing BeaconYieldSix therefore uses an opening 10 to certify that seat 0 retained exactly one 1. If the count remains 1, seat 0 plays that 1 in round two and everyone else avoids 1. This is a deterministic local guarantee, not a whole-game guarantee.

**New prearranged code:** seat 0 uses 10 when it would otherwise play its sole 1; if 10 is unavailable, it can instead send 8 (or, in a separate convention, 9). To avoid a false signal, ordinary opening 8/10 (or 9/10) moves are redirected to another number in hand whenever possible. Second-round holders treat either attributed symbol as a presumed retained 1: seat 0 plays 1 *if actually held*, otherwise its lawful ordinary move; all other seats avoid 1 if the count remains 1. The protocol never demands a nonexistent card, sees no opponent's private hand, and does not communicate after dealing.

**Exact combinatorial obstruction:** two reserved values have six physical copies. For an initial hand of size h, the number of distinct physical hands with no nonreserved escape is C(6,h) if h<=6, and zero if h>6. In FOUR STANDARD, every initial hand has 7 or 8 cards, so a two-symbol code can avoid ambiguous ordinary fallback completely. In FIVE STANDARD, h=6 and there is **one** unescapable hand. In SIX STANDARD, h=5 and there are exactly **six**. This is a combinatorial statement about the fallback obstruction, not proof that a given protocol wins or even has useful signals for all player counts.

Under RebalancedSix specifically, exhaustive enumeration of all C(30,5)=142,506 physical initial seat-0 hands shows:

| Opening seat-0 event | Physical hands | Exact explanation |
| --- | ---: | --- |
| Primary 10, truly retains one 1 | 20,754 | Ordinary move was 1, hand held exactly one 1 and a 10 |
| Secondary 8 (or 9), truly retains one 1 | 13,905 | Same trigger but 10 absent and secondary present |
| Secondary 8 (or 9), **does not** retain 1 | **6** | All five cards drawn from the three copies each of secondary and 10 |
| Total high-symbol occurrences | **34,665** | 34,659 true signals and 6 false |

The primary 10 symbol remains **zero-error**. The secondary symbol is **not** an exact certificate: its conditional false-signal probability under a uniform random initial hand is 6/34,665 = **0.01731%** (both symbols pooled). The chance of an exceptional initial hand is 6/142,506 = **0.004210%**. True signaling opportunities rise from 20,754 to 34,659, a **66.999%** expansion relative to the single 10.

For 8, the old natural ordinary 8 fallback occurs on 120 initial hands; for 9 it occurs on 6. The policy suppresses all avoidable such moves. Exhaustive skeptical tests verify the exact counts, no incorrect primary 10, and precisely six secondary exceptions, independently checking the physical three-copy deck. On the exceptional branch, there is NO guaranteed round-two target advancement; the agent must and does play an available card.

## Why this differs from two unconditional perfect symbols

[HIGH_BEACON_THEOREM.md](HIGH_BEACON_THEOREM.md) proves that a *zero-error* pair of high-value indicators at one five-card seat is impossible: sometimes the private hand is entirely those two values and contains no 1. The new protocol **does not refute** that theorem. Instead it deliberately permits six unavoidable false positives, akin to a low-noise channel code. This trades an extraordinarily small error rate for a much larger fraction of deals able to signal.

A crucial economic difference from simply switching the old 10 beacon to 8 or 9: **10 always has priority**. Earlier high values are sacrificed only on hands with no 10, so 8/9 never displaces a usable 10. The earlier matched-hand experiment found harmful costs when such displacement occurred; the new conditional alphabet avoids exactly that failure mode.

## Predeclared independently verified terminal results

The policy and tests were committed before two previously unused 50,000-deal holdout seeds 223600000 and 224600000 were evaluated by the repository's original `game.play`. Two further 40,000-deal local exploratory cohorts were inspected before freezing these separate holdouts; they are **not** included in the confirmation totals.

[Passing GitHub Actions workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47364946223): skeptical tests, development job, and **both** independent holdout jobs passed, including independent physical replay for audited games.

| Six-player SIMPLE strategy | Holdout A wins / 50,000 | Holdout B wins / 50,000 | Combined / 100,000 |
| --- | ---: | ---: | ---: |
| Existing BeaconYieldSix (10 only) | 7,062 | 7,032 | **14,094 (14.094%)** |
| New alphabet 10-or-8 | 7,206 | 7,188 | **14,394 (14.394%)** |
| New alphabet 10-or-9 | 7,205 | 7,238 | **14,443 (14.443%)** |
| Suppression-only eight (no second signal) | 7,062 | 7,032 | **14,094 (14.094%)** |

Identical physical deals paired across variants. Compared with the same 10-only reference, the 8 alphabet rescued **1,138** and regressed **838** games, an improvement of **+0.300 +/-0.087 percentage points** (approximate paired 95% interval half-width). The 9 alphabet rescued **1,243** and regressed **894** games, **+0.349 +/-0.091 points**. Both independent cohorts favored both new alphabets. Neither is yet independently distinguished from the other; the 0.049-point marginal difference is not a valid promotion test by itself. Suppressing ordinary 8 without creating a new signal produced only one rescue and one regression across the same 100,000 hands. Thus the additional public coordination, not merely the fallback tweak, is the observed source of gain.

Examples of verified seed-level reversals: for 8, rescue 223600350 and regression 223600015; for 9, rescue 223600043 and regression 223600042. All changed actions obey the one-card STANDARD rules. Although the source-engine confirmation is independent of the local simulator, comparing policies on paired seeds does not eliminate statistical uncertainty.

**Status:** A real, replicated improvement to the SIX-player **simple** beacon family, not a demonstrated improvement over six-player computational BestValueFourthSix (20.783% from separate studies). FOUR PluralityRescue and FIVE FifthFive also remain computational champions. A subsequent exact Bayesian continuation must account for both codeword likelihoods and the six false-secondary hands; inheriting the old exact beacon posterior would be incorrect.

## Unorthodox hypotheses and future experiments

1. **Permit a bounded amount of information noise rather than require perfect public certificates.** Confirmed: six false positive physical hands exist, but both two-symbol policies improve terminal success on 100,000 paired deals. This is an empirical protocol success, not a universal optimal coding theorem.
2. **A scarce high card can be more valuable as an encoding alphabet than as a move.** Confirmed locally in this six-player family but not yet optimized for earlier values, other players, or other openings.
3. **Larger initial hands change information-theoretic feasibility across player counts.** Proved: FOUR has no two-symbol escape obstruction, FIVE has one, SIX has six. Test whether a genuinely zero-error two-symbol convention improves FOUR PluralityRescue rather than assuming six-player transfer.
4. **Use a third high symbol with bounded false positives or deliberately vary a symbol to encode future-matching scarcity.** Open: the no-escape mass grows as C(9,5)=126 for three reserved values in SIX, so throughput and error compete. Any posterior must include all exceptional signals; and a first-round false signal can be harmful even if extremely rare.

Next: compare alphabets 8 and 9 directly with paired uncertainty, examine the marginal value of signaling when only the secondary is present, and attach a correctly reconditioned Bayesian continuation, against an untouched computational champion holdout. All tests and reported comparisons concern legal 4-, 5-, 6-player STANDARD play only, with six-player optimization this session.
