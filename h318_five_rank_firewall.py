"""H318: FIVE all-rank-partial first-turn numerical collision firewall,
original-deal reconditioned second-stage team posterior, full-game test.
Prospectively frozen before outcome; no champion change without holdouts.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from math import factorial, prod, comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from game import deal, play
from final_round_reservation import independent_replay
from h186_count_certificate_standard import CountCertificateCharter
from h302_reconditioned_five import H302ReconditionedFive
from standard_champions import champion_standard

CAP=5000
GAMES=300
STARTS=(3101150500, 3102150500)
MODES=("duplicate_cyclic","low")

class H318Opening:
    """First-round H316 rank-charter and thereafter frozen H216 opening.

    Public chart, own private cards and attributable history only.
    """
    def __init__(self,mode):
        if mode not in MODES: raise ValueError("H318 mode")
        self.mode=mode

    def __call__(self,hand,target,history,seat,rng):
        if not hand or not 0<=seat<5:
            raise ValueError("H318 original FIVE own hand/seat")
        if not history:
            if target!=1: raise AssertionError("Opening target must be 1")
            from h316_protected_rank_charters import charter_action
            return charter_action(hand,seat,5,self.mode)
        return CountCertificateCharter(5,"count_rotate_certificate")(
            hand,target,history,seat,rng)

@lru_cache(maxsize=192)
def h318_five_plan(public, mode):
    """(tables, physical original-deal weight, exact diagnostics).

    Baseline terminal choices come from H318. All compatible hypothetical
    current private pairs are reconstructed back to six original cards.
    Strict posterior conditioned on the FULL four-round public H318 history.
    """
    if mode not in MODES:
        raise ValueError('Unregistered H318 mode')
    public = tuple(public)
    if len(public) != 4 or any(tuple(p for p, _ in moves) !=
                              (0, 1, 2, 3, 4) for _, moves, _ in public):
        raise ValueError("FIVE exact four-round attributable public history required")
    target = public[-1][2]
    spent = Counter(v for _, moves, _ in public for _, v in moves)
    remaining = tuple(3 - spent[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 10:
        raise ValueError("Not a physically legal remaining original 30-card deck")
    if target > 10 or any(remaining[v - 1] == 0 for v in range(target, 11)):
        return (), 0, (0, 0, 0, "physically_unwinnable", 0)
    reference = H318Opening(mode)
    pool = [v for v in range(1, 11) for _ in range(remaining[v - 1])]
    possibilities = candidate_pairs(pool)
    played = [Counter(v for _, moves, _ in public for p, v in moves if p == seat)
              for seat in range(5)]
    options, divisors = [], []
    for seat in range(5):
        loc, div = [], []
        for pair in possibilities:
            if not prior_play_compatible(reference, pair, public, seat):
                continue
            action = reference(pair, target, public, seat, Random(0))
            if action not in pair:
                raise AssertionError("Illegal H318 hypothetical fallback")
            loc.append((pair, pair.index(action)))
            div.append(prod(factorial(played[seat][v] + pair.count(v))
                            for v in range(1, 11)))
        if not loc:
            raise AssertionError(("No compatible H318 five-player private pair", seat))
        options.append(tuple(loc))
        divisors.append(tuple(div))

    @lru_cache(maxsize=None)
    def count_worlds(seat, left):
        if seat == 5:
            return int(not any(left))
        total = 0
        for pair, _ in options[seat]:
            a, b = pair[0] - 1, pair[1] - 1
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            total += count_worlds(seat + 1, tuple(nxt))
        return total

    nworlds = count_worlds(0, remaining)
    if nworlds == 0:
        raise AssertionError("Actual H318 public history has zero coherent worlds")
    if nworlds > CAP:
        return (), 0, (nworlds, 0, 0, "capped_fallback", 0)

    index_worlds = []
    chosen = [0] * 5
    def enumerate_worlds(seat, left, divisor):
        if seat == 5:
            if any(left):
                raise AssertionError("leftover cards after complete original world")
            numerator = 6**10
            if numerator % divisor:
                raise AssertionError("Nonintegral original physical posterior weight")
            index_worlds.append((tuple(chosen), numerator // divisor))
            return
        for ix, (pair, _) in enumerate(options[seat]):
            a, b = pair[0] - 1, pair[1] - 1
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            chosen[seat] = ix
            enumerate_worlds(seat + 1, tuple(nxt),
                             divisor * divisors[seat][ix])

    enumerate_worlds(0, remaining, 1)
    if len(index_worlds) != nworlds:
        raise AssertionError("World count did not match enumeration")
    mass = sum(w for _, w in index_worlds)
    if not 0 < mass <= factorial(30) // factorial(6)**5:
        raise AssertionError("Impossible original physical posterior mass")

    @lru_cache(maxsize=65536)
    def winner(actions):
        counts = [0] * 10
        for value in actions:
            counts[value - 1] += 1
        return int(win_from_fourth(target, tuple(counts), remaining))

    original = [[action for _, action in opts] for opts in options]
    def world_actions(indexes, tables):
        return tuple(options[seat][indexes[seat]][0][tables[seat][indexes[seat]]]
                     for seat in range(5))
    def score(tables):
        return sum(weight * winner(world_actions(idxs, tables))
                   for idxs, weight in index_worlds)
    def improve(tables, order):
        for _ in range(4):
            flips = 0
            for seat in order:
                gains = [0] * len(options[seat])
                for idxs, weight in index_worlds:
                    ix = idxs[seat]
                    pair, _ = options[seat][ix]
                    if pair[0] == pair[1]:
                        continue
                    now = list(world_actions(idxs, tables))
                    old = winner(tuple(now))
                    now[seat] = pair[1 - tables[seat][ix]]
                    gains[ix] += weight * (winner(tuple(now)) - old)
                for ix, gain in enumerate(gains):
                    if gain > 0:
                        tables[seat][ix] = 1 - tables[seat][ix]
                        flips += 1
            if not flips:
                break
        return tables

    def starting(label):
        if label == "baseline":
            return [row[:] for row in original]
        if label == "low":
            return [[0] * len(opts) for opts in options]
        if label == "high":
            return [[1] * len(opts) for opts in options]
        if label == "inverse":
            return [[1 - x for x in row] for row in original]
        if label == "even_high":
            return [[int(seat % 2 == 0)] * len(opts)
                    for seat, opts in enumerate(options)]
        if label == "odd_high":
            return [[int(seat % 2 == 1)] * len(opts)
                    for seat, opts in enumerate(options)]
        raise ValueError("Invalid frozen portfolio start")

    old_score = score(original)
    best_score, best_tables, best_label = (
        old_score, [row[:] for row in original], "H318")
    for name in ("baseline", "low", "high", "inverse", "even_high", "odd_high"):
        for order in (tuple(range(5)), tuple(reversed(range(5)))):
            trial = improve(starting(name), order)
            got = score(trial)
            if got > best_score:
                best_score, best_tables, best_label = got, trial, name

    if not 0 <= old_score <= best_score <= mass:
        raise AssertionError("Exact posterior optimization regressed")
    changes = sum(best_tables[s][ix] != original[s][ix]
                  for s in range(5) for ix, (pair, _) in enumerate(options[s])
                  if pair[0] != pair[1])
    tables = tuple({pair: pair[best_tables[s][ix]]
                    for ix, (pair, _) in enumerate(options[s])}
                   for s in range(5))
    return tables, mass, (nworlds, old_score, best_score, best_label, changes)


class H318CoherentFive:
    def __init__(self,mode):
        if mode not in MODES:
            raise ValueError("H318 fixed mode")
        self.mode=mode
        self.opening=H318Opening(mode)

    def __call__(self,hand,target,history,seat,rng):
        fallback=self.opening(hand,target,history,seat,rng)
        if len(history)!=4 or len(hand)!=2:
            return fallback
        tables,mass,info=h318_five_plan(tuple(history),self.mode)
        if not tables:
            return fallback
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("TRUE H318 own pair excluded",seat,own))
        if not 0<=info[1]<=info[2]<=mass:
            raise AssertionError("H318 posterior objective regressed")
        action=tables[seat][own]
        assert action in hand
        return action

def paired_p(a,b):
    n=a+b
    return min(1.0,2*sum(comb(n,k) for k in
                         range(min(a,b)+1))/2**n) if n else 1.0

def cohort(start,mode,games=GAMES,audit=GAMES):
    if mode not in MODES or start not in STARTS or not 2<=games<=GAMES:
        raise ValueError("H318 preregistered cohort")
    if not 0<=audit<=games:
        raise ValueError("H318 invalid audit")
    policies={"H216":champion_standard(5),
              "H302":H302ReconditionedFive(),
              "same_opening_weak":H318Opening(mode),
              "H318":H318CoherentFive(mode)}
    total=Counter()
    witness={}
    for i in range(games):
        seed=start+i
        hands=deal(5,Random(seed))
        assert tuple(map(len,hands))==(6,)*5
        assert Counter(v for hand in hands for v in hand)==Counter(
            {v:3 for v in range(1,11)})
        wins,histories={},{}
        for name,policy in policies.items():
            won,hist=play(hands,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            wins[name]=won
            histories[name]=hist
            total[name+"_wins"]+=int(won)
            if i<audit:
                assert (independent_replay(hands,hist)>10)==won
                for before,moves,after in hist:
                    assert tuple(seat for seat,_ in moves)==tuple(range(5))
        assert histories["H318"][:4]==histories["same_opening_weak"][:4]
        total["first_changed_from_H216"]+=int(
            histories["H318"][0]!=histories["H216"][0])
        total["opening_changed_from_H216"]+=int(
            histories["H318"][:4]!=histories["H216"][:4])
        first_counts=Counter(v for _,v in histories["H318"][0][1])
        if any(first_counts[r]==3 for r in range(1,9)):
            raise AssertionError("H318 forbidden protected rank triple")
        total["opening_protected_rank_triples"]+=int(any(first_counts[r]==3
                                                        for r in range(1,9)))
        total["opening_unprotected_rank_triples"]+=int(any(first_counts[r]==3
                                                          for r in (9,10)))
        total["opening_uniquely_count_one"]+=int(first_counts[1]==1)
        total["first_stalled"]+=int(histories["H318"][0][2]==1)
        if len(histories["H318"])>4:
            public=histories["H318"][:4]
            tables,mass,info=h318_five_plan(public,mode)
            total["eligible_plan"]+=int(bool(tables))
            total["complexity_capped"]+=int(not tables and info[3]=="capped_fallback")
            if tables:
                assert 0<=info[1]<=info[2]<=mass
                total["strict_expected_gain"]+=int(info[2]>info[1])
                if i<audit:
                    residual=[list(h) for h in hands]
                    for _before,moves,_after in public:
                        for seat,card in moves:
                            residual[seat].remove(card)
                    for seat,hand in enumerate(residual):
                        pair=tuple(sorted(hand))
                        assert prior_play_compatible(H318Opening(mode),pair,
                                                      public,seat)
                        assert pair in tables[seat]
        for base in ("H216","H302","same_opening_weak"):
            if wins["H318"] and not wins[base]:
                total["rescue_vs_"+base]+=1
                witness.setdefault("rescue_vs_"+base,seed)
            if wins[base] and not wins["H318"]:
                total["regression_vs_"+base]+=1
                witness.setdefault("regression_vs_"+base,seed)
        if (i+1)%50==0:
            print("H318_PROGRESS",mode,start,i+1,flush=True)
    report={"players":5,"start":start,"mode":mode,"games":games,
            "counts":dict(sorted(total.items())),
            "paired_p":{base:paired_p(total["rescue_vs_"+base],
                                      total["regression_vs_"+base])
                        for base in ("H216","H302","same_opening_weak")},
            "witness_seeds":witness,
            "independent_original_physical_replay":True,
            "correct_original_deal_opening_posterior":True,
            "untouched_holdouts_used":False}
    print("H318_COMPLETE "+json.dumps(report,sort_keys=True),flush=True)
    return report

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=MODES)
    p.add_argument("start",type=int,choices=STARTS)
    p.add_argument("games",nargs="?",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.mode,a.games,a.audit)
