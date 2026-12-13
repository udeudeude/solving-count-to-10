"""H637/H638 idempotent reproducible handoff writer, run on GitHub checkout only.

No private connector or user identity data. READ source docs, WRITE one bounded
entry each to canonical huge log files and preserve deterministic original flags.
"""
from pathlib import Path
import json
import subprocess
from h637_tiered_filler_information import analyze
from h637_original_opening_census import cohort,COHORTS

ROOT=Path(__file__).resolve().parent
MARKER='2026-12-13 H637/H638 verified opening atlas and prospective SIX protocol'
INTRO=('**DECEMBER 13 H637/H638 FOUR/FIVE/SIX STANDARD: exact original-deck '
       'future-stock information and 72,000 original first-row paired deals, '
       'H637 all eight independent GitHub jobs PASSED** '
       '[source verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/49121513560). '
       '[Verified H637 first-row report](H637_TIERED_FILLER_INFORMATION_AND_COLLISION_ATLAS.md) '
       '[H638 new preregistered legal SIX complete-game test](H638_FROZEN_COHERENT_ALTERNATING_SIX.md). '
       'Preagreed even-seat low/odd-seat high filler preserves first-row counting '
       'through rank3 EXACTLY on every paired deal yet cuts rank4..10 first-row '
       'triple extinction FOUR 92/99->0, FIVE 1137/1103->141, '
       'SIX 3893/3751->406 per 24,000 original deals (LOW/HIGH->MIXED). '
       'SIX through4 MIXED 2898 vs LOW 2513 vs HIGH 5; FOUR MIXED 1351 '
       'vs LOW 5295 (variant-specific counterexample). '
       'Exact marginal future rank4..7 info bits/seat/rank LOW/MIXED/HIGH: '
       'FOUR .044395/.026336/.019364, FIVE .062522/.048481/.023163, '
       'SIX .072752/.049823/.026894. The marginal observer measure is NOT '
       'receiver-own-hand/full-first-row posterior; openings are NOT '
       'actual victories. New H638 replays altered policy on original-deal '
       'hypothetical hands for correct Bayesian 4th-round SIX terminal; '
       '2 fresh 300-deal cohorts registered and virgin holds protected. '
       'Champions FOUR H384, FIVE H398, SIX H196 unchanged pending genuine '
       'qualified full-game evidence. THREE two-card reference only. '
       'The fixed Dec2–8 pilot is not rescored.\n\n')
LOG='''

## 2026-12-13 H637/H638 verified opening atlas and prospective SIX protocol

**Files read at start:** README.md, RECURRING_RESEARCH.md, RESEARCH_LOG.md,
the corrected STANDARD 4/5/6 one-card engine and its tests, recent H629–H635
exact posterior/selection studies and H196/H384/H398 champions.

H637 is a new **exact marginal information** experiment plus **empirical original
opening**, distinct from a game-winning experiment. Weighted original rank-count
multisets and an independent literal enumeration of all 142,506 five-card
physical slot subsets give matching seat2 rank4 ownership/action tables.
All eight jobs (6 separate 12k original-cohort physical audits, exact weighted
information and independent skeptical tests, including original full-game
replay and FOUR seven-round legality) passed on
https://github.com/udeudeude/solving-count-to-10/actions/runs/49121513560 .

Exact information per seat per rank averaged across ranks4..7, conditioning
on the public fact of whether that seat spent the rank, but NOT conditioning
on receiver's own hand or entire public first row:

| Players | Low | Alternating | High |
| --- | ---: | ---: | ---: |
| FOUR | .044395 | .026336 | .019364 |
| FIVE | .062522 | .048481 | .023163 |
| SIX | .072752 | .049823 | .026894 |

Empirical TWO genuinely disjoint 12,000-original-deal blocks per count
(72,000 distinct deals, three same-deal counterfactual first-row actions each):
FOUR future needed rank4..10 extinction low92, high99, mixed0; first-row
through4 low5295, high0, mixed1351. FIVE extinction low1137, high1103,
mixed141; through4 low3986, high0, mixed3624. SIX extinction low3893,
high3751, mixed406; through4 low2513, high5, mixed2898. Across every
paired deal, the three policies give identical rank1..3 actions and therefore
identical target progress through3; first-round rank extinction prevents
any later successful counting. Exactly TWO cards remain unused after seven
FOUR full rounds; FIVE/SIX have six/five full rounds. No THREE optimization.
All H637 original outcomes are **FIRST ROW ONLY**, so no champion promotion.

Unorthodox hypothesis: alternating seat colorings (spatial frequency
reuse) can diversify filler ranks sufficiently to reduce triple expenditure
without sacrificing local rank4 progress; it worked especially on SIX but
FOUR demonstrates large rank4-opportunity loss. Lower information
about marginal future-rank holdings can coexist with both improved immediate
count and improved physical resource conservation. These are matched empirical
opening effects and exact rank information, not an end-to-end theorem about
winning probabilities. Avoid treating this as policy-independent.

H638 prospectively registers SIX coherent whole-game follow-up, two entirely
new 300-deal cohorts, comparing H196/H314-low/H348-conserve/H638; its fourth
round uses an original-deal Bayesian likelihood RECONSTRUCTED by replaying
H638's own first three rows, not H196/H314 opening. Per-seed complete-game
outcomes and independent physical replay must pass before any claim.
H638 registration: H638_FROZEN_COHERENT_ALTERNATING_SIX.md. Separate
championship holdouts untouched. Next: inspect H638 prospective outcomes,
test full receiver-conditioned information against own hand and complete
attributed row, and design distinct all-count coherent protocols.
'''
LEDGER='''

### 2026-12-13 H637/H638: seat coloring as an error-dispersing resource code

Hypothesis: borrow frequency-reuse coloring from communication networks.
Predeal even seats spend low filler, odd seats high filler, rather than every
player spending from the same side. Exact local ownership-information ranks
LOW > MIXED > HIGH on all FOUR/FIVE/SIX, yet SIX first-row rank4 progress is
MIXED 2898 > LOW 2513 > HIGH 5, while fatal future-rank extinction falls
from LOW 3893 or HIGH 3751 to MIXED 406 out of 24,000 same-deal originals.
FOUR is an immediate counterexample to indiscriminate generalization:
through4 collapses LOW 5295 -> MIXED 1351, even though future extinction
falls 92 -> 0. **Status:** empirically promising SIX first-row mechanism,
not actual whole-game victory. Full correct-posterior H638 test preregistered
on fresh seeds, pending verified outcomes. Source: H637_TIERED_FILLER_INFORMATION_AND_COLLISION_ATLAS.md.
'''

def write_once(filename,entry,prepend=False):
    path=ROOT/filename
    old=path.read_text(encoding='utf-8')
    if MARKER in old:
        print('IDEMPOTENT_ALREADY_PRESENT',filename)
        return False
    new=(entry+'\n\n'+old) if prepend else (old+'\n'+entry)
    path.write_text(new,encoding='utf-8')
    print('UPDATED',filename,'chars',len(new))
    return True

def run():
    exact=[analyze(n,mode) for n in (4,5,6) for mode in ('low','high','alternating')]
    (ROOT/'H637_CAPTURED_VERIFIED_EXACT.jsonl').write_text(
        ''.join('H637_EXACT '+json.dumps(z,sort_keys=True)+'\n' for z in exact),
        encoding='utf-8')
    cohort_results=[cohort(n,start) for n in (4,5,6) for start in COHORTS]
    for z in cohort_results:
        assert z['stats']['alternating']['extinct'] < z['stats']['low']['extinct']
        assert z['stats']['alternating']['extinct'] < z['stats']['high']['extinct']
        assert z['stats']['low']['through3']==z['stats']['high']['through3']==z['stats']['alternating']['through3']
        assert all(len(bytes.fromhex(z['flags_hex'][mode][key]))==12000
                   for mode in ('low','high','alternating')
                   for key in ('through3','through4','extinct'))
    pooled={n:{m:{key:sum(z['stats'][m][key] for z in cohort_results if z['players']==n)
                   for key in ('through3','through4','extinct')}
              for m in ('low','high','alternating')}
            for n in (4,5,6)}
    assert pooled[4]['alternating']['extinct']==0
    assert pooled[5]['alternating']['extinct']==141
    assert pooled[6]['alternating']['extinct']==406
    assert pooled[6]['alternating']['through4']==2898
    (ROOT/'H637_CAPTURED_VERIFIED_ORIGINAL_FLAGS.jsonl').write_text(
        ''.join('H637_COHORT '+json.dumps(z,sort_keys=True)+'\n' for z in cohort_results),
        encoding='utf-8')
    print('VERIFIED_ALL_72000_ORIGINALS',pooled)
    write_once('README.md',MARKER+'\n'+INTRO,True)
    write_once('RECURRING_RESEARCH.md',MARKER+'\n'+INTRO,True)
    write_once('RESEARCH_LOG.md',LOG)
    write_once('UNORTHODOX_HYPOTHESES_LEDGER.md',LEDGER)
if __name__=='__main__':run()
