"""H289 FIVE STANDARD: rank-phase and seat-gap codebooks, exact prior.

The modified terminal response is preagreed based on FOUR rounds of public
attributable cards and one's own pair. H216's exact original 30-card
posterior and all 12 prior optimization runs remain included. It does NOT
read opponents' actual unplayed cards. Frozen original-deal candidate.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import factorial,prod
from random import Random
import argparse,json

from exact_belief import candidate_pairs,prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from game import deal,play
from h186_count_certificate_standard import CountCertificateCharter
from h188_count_five import H188CountFive,h188_count_five_plan
from h216_five_portfolio import h216_five_plan,H216FivePortfolio,MODE,CAP
from h202_zero_claim_rescue_standard import paired_p

SEEDS=(2035891100,2035991100)
GAMES=400

@lru_cache(maxsize=96)
def h289_five_plan(public):
    """(five public tables, original posterior mass, diagnostics).

    Diagnostics: (worlds, old_score, best_score, winner-start, changed-types).
    Score is a physical initial-deal weighted integer, not a future outcome.
    """
    public = tuple(public)
    old_tables, old_mass, old_info = h188_count_five_plan(
        public, MODE, CAP, 2)
    if len(public) != 4 or any(tuple(p for p, _v in moves) != (0, 1, 2, 3, 4)
                                for _t, moves, _after in public):
        raise ValueError("H216 requires FOUR attributable FIVE rounds")
    if not old_tables:
        return (), 0, (old_info[0], 0, 0, "H188_fallback", 0)
    target = public[-1][2]
    shown = Counter(v for _t, moves, _a in public for _p, v in moves)
    remaining = tuple(3-shown[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 10:
        raise ValueError("invalid physical original residual deck")
    pool = [v for v in range(1, 11) for _ in range(remaining[v-1])]
    possibilities = candidate_pairs(pool)
    base = CountCertificateCharter(5, MODE)
    prior = [Counter(v for _t, moves, _a in public for p, v in moves
                     if p == seat) for seat in range(5)]
    options = []
    denominators = []
    for seat in range(5):
        local = []
        divisors = []
        for pair in possibilities:
            if not prior_play_compatible(base, pair, public, seat):
                continue
            action = base(pair, target, public, seat, Random(0))
            if action not in pair:
                raise AssertionError("illegal hypothetical H216 baseline action")
            local.append((pair, pair.index(action)))
            divisors.append(prod(factorial(prior[seat][v] + pair.count(v))
                                 for v in range(1, 11)))
        if not local:
            raise AssertionError("incompatible original-deal FIVE seat")
        options.append(tuple(local))
        denominators.append(tuple(divisors))
    @lru_cache(maxsize=None)
    def count_worlds(seat, left):
        if seat == 5:
            return int(not any(left))
        total = 0
        for pair, _pick in options[seat]:
            a, b = pair[0]-1, pair[1]-1
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            total += count_worlds(seat+1, tuple(nxt))
        return total
    nworlds = count_worlds(0, remaining)
    if nworlds != old_info[0] or nworlds > CAP or nworlds == 0:
        raise AssertionError(("H216 old world certificate mismatch",
                              nworlds, old_info))
    indexed = []
    picked = [0]*5
    def enumerate_worlds(seat, left, denominator):
        if seat == 5:
            if any(left):
                raise AssertionError("nonempty residual")
            numerator = 6**10
            if numerator % denominator:
                raise AssertionError("nonintegral physical world weight")
            indexed.append((tuple(picked), numerator//denominator))
            return
        for idx, (pair, _action) in enumerate(options[seat]):
            a, b = pair[0]-1, pair[1]-1
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            picked[seat] = idx
            enumerate_worlds(seat+1, tuple(nxt),
                             denominator*denominators[seat][idx])
    enumerate_worlds(0, remaining, 1)
    if len(indexed) != nworlds:
        raise AssertionError("enumerated world count mismatch")
    mass = sum(w for _idx, w in indexed)
    if mass != old_mass or not 0 < mass <= factorial(30)//factorial(6)**5:
        raise AssertionError("H216 old mass changed")

    @lru_cache(maxsize=65536)
    def winner(actions):
        counts = [0]*10
        for v in actions:
            counts[v-1] += 1
        return int(win_from_fourth(target, tuple(counts), remaining))
    baseline = [[pair.index(old_tables[seat][pair]) for pair, _act in options[seat]]
                for seat in range(5)]
    def world_actions(indexes, tables):
        return [options[s][indexes[s]][0][tables[s][indexes[s]]]
                for s in range(5)]
    def score(tables):
        return sum(w*winner(tuple(world_actions(idx, tables)))
                   for idx, w in indexed)
    def optimize(tables, order):
        for _sweep in range(4):
            flips = 0
            for seat in order:
                gains = [0]*len(options[seat])
                for idxs, wt in indexed:
                    ix = idxs[seat]
                    pair, _original = options[seat][ix]
                    if pair[0] == pair[1]:
                        continue
                    actions = world_actions(idxs, tables)
                    old_score = winner(tuple(actions))
                    actions[seat] = pair[1-tables[seat][ix]]
                    gains[ix] += wt*(winner(tuple(actions))-old_score)
                for ix, gain in enumerate(gains):
                    if gain > 0:
                        tables[seat][ix] = 1-tables[seat][ix]
                        flips += 1
            if not flips:
                break
        return tables
    def start_tables(start):
        if start == "baseline":
            return [list(row) for row in baseline]
        if start == "low":
            return [[0 for _ in opts] for opts in options]
        if start == "high":
            return [[1 for _ in opts] for opts in options]
        if start == "inverse":
            return [[1-x for x in row] for row in baseline]
        if start == "even_high":
            return [[int(seat%2 == 0) for _ in opts]
                    for seat, opts in enumerate(options)]
        if start == "odd_high":
            return [[int(seat%2 == 1) for _ in opts]
                    for seat, opts in enumerate(options)]
        if start == "sum_parity":
            return [[(sum(pair)+seat+target)%2 for pair,_ in opts]
                    for seat,opts in enumerate(options)]
        if start == "near_target":
            return [[int(abs(pair[1]-target)<abs(pair[0]-target))
                     for pair,_ in opts] for opts in options]
        if start == "seat_gap_code":
            return [[int(((pair[1]-pair[0]+seat+target)%3)==0)
                     for pair,_ in opts] for seat,opts in enumerate(options)]
        raise ValueError("unregistered H289 starts")
    old_score = score(baseline)
    if old_score != old_info[2]:
        raise AssertionError(("H216 expected score mismatch",old_score,old_info))
    best_score, best_tables, best_name = old_score, [list(row) for row in baseline], "H188"
    # Include H216's entire frozen 12-run search as a literal subset.
    # Add three unorthodox private-type codebook families and rotating seat
    # optimization orders. The changed *terminal* action is publicly
    # preagreed and preserves exactly the H216 opening/deck likelihood.
    starts=("baseline", "low", "high", "inverse", "even_high", "odd_high",
            "sum_parity", "near_target", "seat_gap_code")
    orders=((0,1,2,3,4),(4,3,2,1,0),(2,3,4,0,1),(1,3,0,4,2))
    for start in starts:
        for order in orders:
            trial = optimize(start_tables(start), order)
            candidate_score = score(trial)
            if candidate_score > best_score:
                best_score = candidate_score
                best_tables = trial
                best_name = start+"_"+str(order[0])
    if not 0 <= old_score <= best_score <= mass:
        raise AssertionError("H216 expected value dominance violated")
    changes = sum(best_tables[s][i] != baseline[s][i]
                  for s in range(5) for i, (pair, _act) in enumerate(options[s])
                  if pair[0] != pair[1])
    tables = tuple({pair: pair[best_tables[seat][ix]]
                    for ix, (pair, _old) in enumerate(opts)}
                   for seat, opts in enumerate(options))
    return tables, mass, (nworlds, old_score, best_score, best_name, changes)




@dataclass(frozen=True)
class H289FiveCodebook:
    def __call__(self, hand, target, history, seat, rng):
        baseline = CountCertificateCharter(5, MODE)(
            hand, target, history, seat, rng)
        if len(history) != 4 or len(hand) != 2:
            return baseline
        tables, _mass, _stats = h289_five_plan(tuple(history))
        if not tables:
            return baseline
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H216 true private pair excluded",seat,own))
        action = tables[seat][own]
        if action not in hand:
            raise AssertionError("nonphysical H216 action")
        return action


def cohort(start,n=GAMES):
    if start not in SEEDS or not 2<=n<=GAMES:
        raise ValueError("H289 accepts only preregistered FIVE development seeds")
    counts=Counter()
    witnesses={}
    base=H216FivePortfolio()
    contender=H289FiveCodebook()
    for j in range(n):
        seed=start+j
        physical=deal(5,Random(seed))
        assert tuple(map(len,physical))==(6,)*5
        old_win,old=play(physical,base,Random(seed+10000000),
                         trace=True,cards_per_turn=1)
        new_win,new=play(physical,contender,Random(seed+10000000),
                         trace=True,cards_per_turn=1)
        for outcome,trace in ((old_win,old),(new_win,new)):
            assert (independent_replay(physical,trace)>10)==outcome
            for _before,moves,_after in trace:
                assert tuple(p for p,_ in moves)==tuple(range(5))
        assert old[:4]==new[:4],("H289 illegal modified opening",seed)
        counts["games"]+=1
        counts["champion_wins"]+=int(old_win)
        counts["challenger_wins"]+=int(new_win)
        counts["rescues"]+=int(new_win and not old_win)
        counts["regressions"]+=int(old_win and not new_win)
        counts["changed_traces"]+=int(old!=new)
        if new_win and not old_win:witnesses.setdefault("rescue",seed)
        if old_win and not new_win:witnesses.setdefault("regression",seed)
        if len(old)>4:
            public=tuple(old[:4])
            _tables,_mass,info=h289_five_plan(public)
            _old_tables,_oldmass,ref_info=h216_five_plan(public)
            counts["eligible_prefixes"]+=1
            counts["strict_exact_gain"]+=int(info[2]>ref_info[2])
            counts["average_exact_gain_sum"]+=(info[2]-ref_info[2])/_oldmass if _oldmass else 0
        if j%100==99:print("H289_PROGRESS",start,j+1,flush=True)
    result={"players":5,"start":start,"games":n,
            "counts":dict(sorted(counts.items())),
            "witnesses":witnesses,
            "paired_exact_two_sided_p":paired_p(counts["rescues"],counts["regressions"])}
    print("H289_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=SEEDS)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    x=p.parse_args()
    cohort(x.start,x.games)
