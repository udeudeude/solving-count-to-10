"""H641 fail-safe append-only canonical handoff for independently verified H637
plus local-exact H639/H640. Runs in a GitHub checkout, not model memory.
"""
from pathlib import Path
from h638_write_handoff import run as ensure_h637
ROOT=Path(__file__).resolve().parent
MARK='2026-12-13 H639/H640 exact physical FOUR first-row extinction probability'
SUMMARY=("**DECEMBER 13 H639/H640 NEW EXACT FOUR ORIGINAL-PHYSICAL FUTURE-RANK "
         "DEATH THEOREM (remote H639/H640 skeptical checks pending):** "
         "[H639 exact fatal pattern construction](H639_FOUR_EXACT_FATAL_PATTERN_COUNTEREXAMPLE.md) "
         "[H640 original physical probability theorem](H640_FOUR_EXACT_RANK_DEATH_PROBABILITY.md). "
         "H637 found alternating even/odd seat low/high fillers yielded zero "
         "triply exhausted future ranks4..10 on 24,000 FOUR original first rows. "
         "That ZERO is not a guarantee: H639 constructs a fully physical "
         "8/8/7/7 deal with opening (5,1,5,5), exhausting all three 5s. "
         "H640 enumerates exact original distinguishable seat-slot allocations "
         "to prove future rank extinction FIRST-ROW risks LOW and HIGH "
         "**0.003926648956945** each versus ALTERNATING "
         "**0.000001098144022741**, an approximately **3575.7-fold** "
         "reduction on this frozen H637 role chart. Alternating first-row "
         "zero/24000 was expected 0.0264 deaths, with 97.40% chance of zero. "
         "Restricted opening theorem, not whole-game success or universal "
         "optimum. FOUR's alternating filler also reduced first-row progress "
         "through4 from 5295 to1351/24000 vs LOW. H638 coherent SIX prospective "
         "full-game test remains separate and must be independently verified. "
         "All 4/5/6 champion holdouts pristine, historical pilot unchanged, "
         "THREE reference only.\n\n")
LOG='''
## 2026-12-13 H639/H640 exact FOUR physical extinction probability (skeptical CI pending)

H639 independently searched all 84 (three filler charts x seven future ranks x
four different triple-seat sets) exact integer-capacity patterns for initial
private hands 8/8/7/7. For a given future rank k and chosen three seats,
their first actions all choose k exactly when (i) they each hold one k,
(ii) none can instead claim rank1/2/3 via the predeal singleton nominations
or own private two-copy certificate, and (iii) no smaller/higher future
alternative exists under each seat's chosen low/high filler rule. Exact
bounded-card DP finds 8 feasible triple-rank first-row deaths under uniform
LOW, 8 under uniform HIGH, and 7 under ALTERNATING. A valid constructed
original physical deal with seat actions (5,1,5,5) proves alternating
FOUR can exhaust all three rank-5 cards in the first row. The exact
FOUR game is seven 4-seat rounds, never an illegal eighth two-seat round.
[H639 proof and literal physical witness](H639_FOUR_EXACT_FATAL_PATTERN_COUNTEREXAMPLE.md).

H640 then independently counts the weight of EVERY rank+seat death pattern
using finite combinatorics over the original 30 distinguishable deal slots.
The exact sample space 30!/(3!)^10 = 4,386,797,336,285,844,480,000,000
is recovered by a separate unrestricted weighted DP. Numerators and
probabilities for any first-row fatal triple of rank4..10:
LOW=HIGH 17,225,413,184,855,715,840,000, p=0.003926648956944954;
ALTERNATING 4,817,335,273,820,160,000, p=0.000001098144022741392.
The three-seat triple-death events are pairwise disjoint because only FOUR
cards are played in a row. Thus the exact relative extinction-risk reduction
is approximately 3575.7-fold for this fixed H637 first-row role charter.
The 24k H637 original paired observations (LOW92, HIGH99, ALT0) align
with predicted counts (94.24, 94.24, 0.0264). Under independent sampling,
probability of no alternating first-row deaths is 97.3989%.

**Skeptical caution:** This does NOT prove a superior FOUR full-game
strategy! Alternating filler reduced opening progress through4 relative
to uniform low (H637:1351 vs5295/24000). First-row rank extinction is
sufficient but not necessary for eventual defeat. H639/H640 GitHub jobs
are registered, pending verification at this handoff. No championship
holdouts used, no THREE optimization, Dec2-8 seven-day pilot unchanged.
H638 SIX same-deal complete-game prospective research is separate.
'''
LEDGER='''
### 2026-12-13 H639/H640: near-perfect error-avoiding frequency-reuse is not zero error

The H637 even/odd low/high filler code yielded ZERO rank4..10 triple
deaths in 24,000 sampled FOUR openings. Tempting but false conjecture:
mixed seat frequency coloring prevents all fatal rank exhaustion. H639
constructs a genuine 8/8/7/7 counterexample (5,1,5,5) with rank5
irreversibly dead, and proves only seven of 28 rank/triple-seat patterns
remain feasible. H640 exact weighted physical-card allocation proves
alternating risk 1.098144e-6 vs uniform 3.926649e-3, about 3575.7
times lower, so zero sample events are unsurprising rather than a
guarantee. Information and conservation gains can oppose rapid counting
(FOUR H637 rank4 progress 1351 vs 5295/24000). Formal risk theorem
does not establish complete-game wins; corroborating independent
H639/H640 Actions jobs pending. Source: H640_FOUR_EXACT_RANK_DEATH_PROBABILITY.md.
'''

def put(name,value,prepend=False):
    p=ROOT/name
    old=p.read_text(encoding='utf-8')
    if MARK in old:
        print('ALREADY_PRESENT',name)
        return
    p.write_text((MARK+'\n'+value+'\n'+old) if prepend
                 else (old+'\n'+MARK+'\n'+value),encoding='utf-8')
    print('APPENDED',name)

def main():
    # Re-run H637 ensuring permanent 72k original physical literal flags,
    # canonical README, recurring research and the original H637 entry.
    ensure_h637()
    put('README.md',SUMMARY,True)
    put('RECURRING_RESEARCH.md',SUMMARY,True)
    put('RESEARCH_LOG.md',LOG)
    put('UNORTHODOX_HYPOTHESES_LEDGER.md',LEDGER)
if __name__=='__main__':main()
