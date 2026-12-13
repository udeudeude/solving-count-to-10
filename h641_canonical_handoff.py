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
H642_MARK='2026-12-13 H642 exact all-16 FOUR charter Pareto frontier'
H642_SHORT=('**DECEMBER 13 H642 NEW EXACT original FOUR 16-chart Pareto theorem '
            '(registered independent GitHub verification):** '
            '[complete mathematical and physically weighted original-card '
            'report](H642_FOUR_EXACT_COLOR_PARETO_FRONTIER.md), '
            '[all-16 reproducible exact code](h642_four_color_frontier.py), '
            '[skeptical tests](test_h642_four_color_frontier.py). '
            'Under the fixed H637 private role certificates, all 16 preagreed '
            'LOW/HIGH seat assignments were exhaustively measured for BOTH '
            'FIRST-ROW irreversible rank4..10 triple extinction and counting '
            'through rank4. Earlier alternating LOW seats(0,2) has fatal '
            'risk1.098144e-6 and through4 probability0.0554962. A NEW '
            'LOW-seat pair (0,3) STRICTLY improves both: fatal risk '
            '**9.72694568134e-7** and through4 probability **0.1648937759**. '
            'This lowers fatal risk **4036.9-fold** vs uniform LOW '
            '(risk0.003926649) while counting through4 on 16.49% rather '
            'than 5.55% of all original FOUR deals. Exact five-chart '
            'first-row Pareto frontier mask IDs 9/11/13/14/15, '
            'not full-game success. This is a rigorously bounded charter '
            'family, not proof of game optimality. No virgin championship '
            'holdouts consumed, FOUR H384/FIVE H398/SIX H196 unchanged.\n\n')
H642_LOG='''
## 2026-12-13 H642 all-16 original FOUR first-row Pareto frontier (independent CI registered)

After H639 confirmed first-row triple-extinction feasibility and H640 computed
its exact original-physical probability, H642 exhaustively evaluated ALL 16
preagreed LOW/HIGH fallback patterns across FOUR's original 8/8/7/7 hands
with unchanged private rank1..3 H637 nominations and two-copy certificates.
An integer dynamic program considers all original 30 labelled rank slots,
counting both (1) first-row fatal triple extinction for ranks4..10 and
(2) counting through rank4 in the first row (exactly one 1,2,3,4).
The latter sums 24 mutually exclusive public seat permutations of ranks1..4.
The former sums 28 disjoint rank and triple-seat extinction patterns.
Same denominator 30!/(3!)^10 as H640, all exact integers.

**Found a surprising strict TWO-OBJECTIVE marginal domination.** The original
H637 alternating chart LOW seats0+2 has p(death)=0.00000109814402274
and p(reach4)=0.0554962219540. Change ONLY the two LOW seats to 0+3:
p(death)=**0.000000972694568134**, p(reach4)=**0.164893775907**.
This is **2.971 times greater** rank4 progress at **11.42% less** risk
of fatal future-rank triple extinction, and **4036.9-fold** less extinction
than uniform LOW. Exact restricted Pareto frontier consists of masks
9,11,13,14,15 (bit s denotes LOW seat s).
A 50,000-shuffled-original-deal independent local diagnostic matched predicted
first-row trends (mask9 8236 through4 versus predicted8245; mask5 2689
versus predicted2775). These are new opening calculations, NOT actual
whole-game wins, nor a pointwise superiority guarantee across all hands.
H642 dedicated skeptical GitHub workflow is registered; do NOT report
independent Actions PASS until checked. Next: separate genuinely coherent
FOUR whole-game test with exact charter-conditioned posterior, not H262/H384
tables transplanted under a different opening.

Reproducible code: h642_four_color_frontier.py, skeptical physical engine
checks: test_h642_four_color_frontier.py, full report:
H642_FOUR_EXACT_COLOR_PARETO_FRONTIER.md. Strict legal seven FOUR rounds
preserved; no championship holds or historic pilot rescoring; THREE secondary.
'''
H642_LEDGER='''
### 2026-12-13 H642: re-color the communication graph, not its alphabet

Counterintuitive exact result: among all 16 first-row LOW/HIGH assignments
under H637 private rank1..3 charter, changing LOW seats from (0,2) to (0,3)
in FOUR improves immediate rank4 count probability by 2.971-fold AND
reduces first-row fatal needed-rank death by 11.42%; risk drops 4036.9-fold
relative to universal LOW. Why? Player roles and unequal 8/8/7/7 hand
sizes matter even when the action alphabet is unchanged. This is exact
limited-original-deal first-row Pareto dominance, NOT complete-game
dominance. Five marginally nondominated masks: 9,11,13,14,15.
The proposed next falsifier uses new original paired complete-game
FOUR deals, fully reconditioned original 30-card fourth/final row beliefs.
Source: H642_FOUR_EXACT_COLOR_PARETO_FRONTIER.md.
'''

def append_h642(name,content,prepend=False):
    p=ROOT/name
    old=p.read_text(encoding='utf-8')
    if H642_MARK in old:
        print('H642_ALREADY_PRESENT',name)
        return
    p.write_text((H642_MARK+'\n'+content+'\n'+old) if prepend
                 else (old+'\n'+H642_MARK+'\n'+content),encoding='utf-8')
    print('H642_APPENDED',name)

def main_all():
    main()
    append_h642('README.md',H642_SHORT,True)
    append_h642('RECURRING_RESEARCH.md',H642_SHORT,True)
    append_h642('RESEARCH_LOG.md',H642_LOG)
    append_h642('UNORTHODOX_HYPOTHESES_LEDGER.md',H642_LEDGER)
if __name__=='__main__':main_all()

