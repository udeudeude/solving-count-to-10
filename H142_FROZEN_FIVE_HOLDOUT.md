# H142 frozen independent FIVE STANDARD holdout

**Frozen on 2026-12-06 UTC before examining any holdout results.** Source: [H141 developmental original-engine findings](H141_COMPLETED_RESULTS.md) 175/400 wins vs H127 149/400, 60 rescues / 34 regressions, paired two-sided p~0.00955. Four exploratory approaches and a terminal control were compared; therefore this developmental success is NOT itself independent confirmation.

## Exactly one frozen candidate

- Incumbent reference: `champion_standard(5)`, the independently confirmed H127 unchanged.
- Challenger: `H141TrueOpeningFive(mode="last",cap=5000,passes=2)` unchanged. For its first four simultaneous rounds each seat's deterministic policy considers only its own hand, target and prior attributed public plays; the final two rounds use its *own altered-opening* exact original-physical-deal posterior when no more than 5,000 globally compatible rank worlds exist, and otherwise the documented anonymous fallback. Neither policy sees an opponent's real hidden hand.
- Original source `game.deal(5,Random(seed))` creates five six-card hands from three copies each of 1..10. The same deal is played independently by both strategies with `Random(seed+10000000)`, one card per active seat. Full outcomes and all changed traces are replayed via independent physical-card source auditor; every move is publicly attributable and unique per active seat. No discussion after deal.
- Two completely untouched deterministic physical cohorts, **2,000 each**: 901500000..901501999 and 902500000..902501999. These are disjoint from all developmental H138/H139/H140/H141 seeds, earlier H135/H136/H137 cohorts and original champion holdouts. No retuning based on these 4,000 deals.
- Dedicated independent skeptical tests and both physical cohorts must PASS, with no hidden-hand leakage or unsupported posterior worlds. Report win totals, paired rescues, regressions, exact two-sided discordant-pair significance, approximate paired 95% uncertainty, and real failures.
- Promotion rule: consider H141 as a replacement FIVE champion only if both independent cohort audits pass and pooled paired improvement is convincingly positive (exact paired two-sided p below 0.01), with no obvious cohort contradiction. After any promotion, preserve an immutable H127 historic reference and run post-promotion tests. If no confirmation, record the negative and keep H127.

The projected result is NOT assumed. FOUR stays H129 and SIX H126; they are not inferred from this FIVE-only experiment. The seven-day pilot is judged by reproducible advances in victories and theory, not test completion alone.

[Prospective evaluation code](h142_independent_five.py) · [independent skeptical tests](test_h142_independent_five.py) · [precommitted workflow](.github/workflows/h142-independent-five.yml).
