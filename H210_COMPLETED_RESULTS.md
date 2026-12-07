# H210 completed: deliberate parity signals need the correct posterior, but do not beat SIX H196

**7 December 2026.** Both prospectively seeded 400-deal SIX STANDARD original-game cohorts and the separate 12-test skeptical job **PASS**: [Actions run 47749014959](https://github.com/udeudeude/solving-count-to-10/actions/runs/47749014959). The source was frozen in [H210 protocol](H210_COHERENT_PARITY_SIX_PROTOCOL.md) before outcomes. Every turn plays one own card; hands are 5/5/5/5/5/5, attributable simultaneous plays, no live use of another seat's hidden hand. Full changed H209 opening is replayed under hypothetical original deals in the terminal posterior.

| SIX actual victories | Cohort A, 400 (1270600000) | Cohort B, 400 (1271600000) | Combined, 800 |
| --- | ---: | ---: | ---: |
| Frozen champion H196 | 84 | 97 | **181** |
| H205 trained passive, coherent | 101 | 101 | **202** |
| H209 even-holder, naive ending | 18 | 23 | 41 |
| H210 even-holder, correct ending | 87 | 85 | **172** |
| H209 odd-holder, naive ending | 23 | 19 | 42 |
| H210 odd-holder, correct ending | 98 | 82 | **180** |

**Paired exact two-sided binomial tests recalculated independently from finished logs:**

- H210 even vs H196: cohort A 71 rescues/68 regressions; cohort B 68/80; pooled **139/148**, -9/800 = -1.125 percentage points, p=**0.6368426842**.
- H210 odd vs H196: cohort A 79/65; cohort B 59/74; pooled **138/139**, -1/800 = -0.125 points, p=**1.0**.
- H210 even coherent vs identical-opening naive: cohort A 71/2, B 65/3; pooled **136/5**, +131/800 = +16.375 points, p=**3.21811e-34**.
- H210 odd coherent vs identical-opening naive: cohort A 81/6, B 64/1; pooled **145/7**, +138/800 = +17.25 points, p=**1.18918e-34**.
- H210 even vs trained passive: cohort A 51/65, B 58/74; pooled **109/139**, -30, p=**0.0653310**.
- H210 odd vs trained passive: cohort A 58/61, B 48/67; pooled **106/128**, -22, p=**0.1696764**.

WITNESS seeds from the original runner: A even rescue 1270600004 / loss 1270600010; A odd rescue 1270600000 / loss 1270600009; B even rescue 1271600008 / loss 1271600001; B odd rescue 1271600003 / loss 1271600001. Full traces reproducible with `h210_coherent_parity_six.py`. Separate skeptical run tested original one-card legality, same first three public rounds between naive/coherent, exact private pair in own conditioned posterior, no postdeal hand leaks.

**Interpretation:** Correctly conditioned public Bayesian terminal decisively rescues the same opening versus a naive ending. But extremely accurate early bit transmission does **not** yield a better complete-game policy than H196; both cohort signs conflict for the odd candidate. The trained *passive* contender wins the most numerically on this developmental sample but was previously rejected by H207 prospective 4,000-game confirmation. None of these developmental results qualifies for promotion.

**Champion registry remains FOUR H189, FIVE H188, SIX H196; fourteen historical confirmed real-game improvements.** No THREE tests this run. Fresh follow-up hypothesis: make the parity signal *deliberately unreliable* when honest signaling would discard a strategically valuable unique local rank. Test physical future-rank preservation across FOUR/FIVE/SIX before investing in a new exact altered-opening posterior.

## Unorthodox hypothesis ledger

- H210-A strong early information automatically improves complete-game wins: **not supported** in the frozen 800 actual games.
- H210-B original-deal posterior dramatically repairs a changed signaling opening: **strongly supported for actual victories** (above paired evidence).
- H210-C an early bit about rank 1 can be obsolete by round four: **plausible mechanism, not causally isolated**.
- H210-D parity orientation changes material opportunity despite equivalent nominal bit: **numerical effect observed, statistically inconclusive**.
