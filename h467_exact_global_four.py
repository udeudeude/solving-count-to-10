"""H467: exact GLOBAL (not coordinate-local) final FOUR STANDARD common plan.

Original 30-card prior, public six-round attributable transcript, original
H384 opening compatibility and initial-deal likelihood. Opponents' true cards
never enter the live policy. A bipartite binary objective permits enumerating
one seat's possible action table, then taking the other seat's exact best reply.

This is a prospective research challenger to the qualified H384. Every
conditional posterior score is at least H384's, but individual realized
original-game victories can still regress. No FIVE/SIX behavior is changed.
"""
import argparse
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible, subtract, weight_of_world, winner
from h384_early_slot_coherent_four import H384Opening, h384_plan, H384CoherentFour
from standard_champions import champion_standard

STARTS = (20407840000, 20407841000)
GAMES = 300


def optimize_edges(types0, types1, edges, baseline):
    """Globally maximize weighted binary pairwise rewards, enumerating seat 1.

    edges[(hand0,hand1)] is a four-entry nonnegative reward tuple indexed
    2*action0+action1. Identical pairs have a single legal action index 0.
    Tie-breaking retains the champion plan unless strict improvement exists.
    """
    h0s, h1s = tuple(types0), tuple(types1)
    assert h0s and h1s and edges
    assert all(len(x) == 2 for x in h0s+h1s)
    idx0 = {h:i for i,h in enumerate(h0s)}
    variable1 = [h for h in h1s if h[0] != h[1]]
    pos1 = {h:j for j,h in enumerate(variable1)}
    k = len(variable1)
    assert k <= 15, "only six original residual cards: at most 15 distinct pairs"
    v0 = [0] * len(h0s)
    v1 = [0] * len(h0s)
    d0 = [[0] * len(h0s) for _ in variable1]
    d1 = [[0] * len(h0s) for _ in variable1]
    for (h0,h1), p in edges.items():
        assert h0 in idx0 and h1 in h1s and len(p) == 4
        i = idx0[h0]
        v0[i] += p[0]
        v1[i] += p[2]
        if h1 in pos1:
            j = pos1[h1]
            d0[j][i] += p[1] - p[0]
            d1[j][i] += p[3] - p[2]
    initial0 = tuple(v0)
    initial1 = tuple(v1)
    old = {seat:{h:h.index(baseline[seat][h])
                 for h in (h0s if seat == 0 else h1s)}
           for seat in (0,1)}
    incumbent_score = sum(
        p[2*old[0][h0]+old[1][h1]]
        for (h0,h1),p in edges.items())
    best_score = incumbent_score
    bestmask = None
    best0 = None
    previous = 0
    for z in range(1 << k):
        mask = z ^ (z >> 1)
        if z:
            changed = (mask ^ previous).bit_length() - 1
            sign = 1 if mask & (1 << changed) else -1
            a, b = d0[changed], d1[changed]
            for i in range(len(h0s)):
                v0[i] += sign*a[i]
                v1[i] += sign*b[i]
        previous = mask
        total = sum(
            v0[i] if h[0] == h[1] else max(v0[i],v1[i])
            for i,h in enumerate(h0s))
        if total > best_score:
            best_score = total
            bestmask = mask
            best0 = tuple(
                0 if h[0] == h[1] else
                (1 if v1[i] > v0[i] else
                 0 if v0[i] > v1[i] else old[0][h])
                for i,h in enumerate(h0s))
    if bestmask is None:
        chosen = {seat:dict(baseline[seat]) for seat in (0,1)}
    else:
        chosen = {
            0:{h:h[best0[i]] for i,h in enumerate(h0s)},
            1:{h:h[0 if h[0] == h[1] else (bestmask >> pos1[h]) & 1]
               for h in h1s}
        }
    verified = sum(
        p[2*h0.index(chosen[0][h0])+h1.index(chosen[1][h1])]
        for (h0,h1),p in edges.items())
    assert verified == best_score and best_score >= incumbent_score
    return chosen, dict(incumbent=incumbent_score,global_best=best_score,
                        possible_seat1_tables=(1 << k))


@lru_cache(maxsize=256)
def exact_global_four(public):
    """Public-only optimizer: exact H384-conditioned distribution and objective."""
    public = tuple(public)
    if len(public) != 6 or any(
            tuple(s for s,_ in moves) != (0,1,2,3)
            for _t,moves,_u in public):
        raise ValueError("six complete public FOUR rows required")
    initial, h384_info = h384_plan(public)
    shown = Counter(rank for _t,moves,_u in public for _s,rank in moves)
    remaining = tuple(3 - shown[r] for r in range(1,11))
    assert min(remaining) >= 0 and sum(remaining) == 6
    opening = H384Opening()
    pairs = tuple(h for h in combinations_with_replacement(range(1,11),2)
                  if subtract(remaining,h) is not None)
    singles = tuple((r,) for r in range(1,11) if remaining[r-1])
    support = tuple(tuple(h for h in (pairs if seat < 2 else singles)
                          if compatible(public,seat,h,opening))
                    for seat in range(4))
    assert all(support)
    edge = defaultdict(lambda:[0,0,0,0])
    mass = 0
    worlds = 0
    target = public[-1][2]
    for h0 in support[0]:
        rem0 = subtract(remaining,h0)
        for h1 in support[1]:
            rem1 = subtract(rem0,h1)
            if rem1 is None:
                continue
            for h2 in support[2]:
                rem2 = subtract(rem1,h2)
                if rem2 is None:
                    continue
                for h3 in support[3]:
                    rem3 = subtract(rem2,h3)
                    if rem3 is None or any(rem3):
                        continue
                    hands = (h0,h1,h2,h3)
                    wt = weight_of_world(public,hands,remaining,"initial")
                    pay = tuple(winner(target,*hands,a,b)
                                for a in h0 for b in h1)
                    for i in range(4):
                        edge[(h0,h1)][i] += wt*pay[i]
                    mass += wt
                    worlds += 1
    assert worlds and mass > 0
    assert (worlds,mass) == tuple(h384_info[:2]), "world mass differs from original H384 posterior"
    types0 = sorted({h0 for h0,_ in edge})
    types1 = sorted({h1 for _,h1 in edge})
    assert set(types0) == set(initial[0])
    assert set(types1) == set(initial[1])
    chosen, info = optimize_edges(types0,types1,edge,initial)
    assert info["incumbent"] == h384_info[2], "H384 baseline objective mismatch"
    info.update(worlds=worlds,mass=mass,
                exact_expected_gain=(info["global_best"]-info["incumbent"])/mass)
    return chosen, info


class H467ExactFour:
    def __init__(self):
        self.reference = H384CoherentFour("bayes")

    def __call__(self,hand,target,history,seat,rng):
        original = self.reference(hand,target,history,seat,rng)
        if len(history) != 6 or len(hand) != 2 or seat not in (0,1):
            return original
        chart, info = exact_global_four(tuple(history))
        own = tuple(sorted(hand))
        assert own in chart[seat]
        result = chart[seat][own]
        assert result in hand and info["global_best"] >= info["incumbent"]
        return result


def paired(a,b):
    r=sum(bool(x) and not bool(y) for x,y in zip(a,b))
    l=sum(bool(y) and not bool(x) for x,y in zip(a,b))
    n=r+l
    p=min(1.,2*sum(comb(n,i) for i in range(min(r,l)+1))/2**n) if n else 1.
    return dict(rescues=r,regressions=l,net=r-l,exact_two_sided_p=p)


def cohort(start,games=GAMES):
    if start not in STARTS or not 2<=games<=GAMES:
        raise ValueError("only frozen disjoint original-development blocks")
    flags={name:bytearray(games) for name in ("H384","H467")}
    changed=bytearray(games)
    improvements=0
    expected=0.
    max_table=0
    witnesses={}
    for i in range(games):
        seed=start+i
        hands=deal(4,Random(seed))
        assert tuple(map(len,hands))==(8,8,7,7)
        assert Counter(c for h in hands for c in h)==Counter({
            r:3 for r in range(1,11)})
        histories={}
        for name,policy in (("H384",champion_standard(4)),
                            ("H467",H467ExactFour())):
            won,trace=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            assert (independent_replay(hands,trace)>10)==won
            assert len(trace)<=7 and (won or len(trace)==7)
            assert all(tuple(s for s,_ in moves)==(0,1,2,3)
                       for _t,moves,_a in trace)
            flags[name][i]=int(won)
            histories[name]=trace
        old,new=histories["H384"],histories["H467"]
        assert old[:6]==new[:6]
        changed[i]=int(old!=new)
        if len(old)==7:
            _,stats=exact_global_four(old[:6])
            gain=stats["exact_expected_gain"]
            assert gain>=0
            improvements+=int(gain>0)
            expected+=gain
            max_table=max(max_table,stats["possible_seat1_tables"])
            if gain>0:
                witnesses.setdefault("strict_posterior_gain",seed)
        if flags["H467"][i] and not flags["H384"][i]:
            witnesses.setdefault("rescue",seed)
        if flags["H384"][i] and not flags["H467"][i]:
            witnesses.setdefault("regression",seed)
        if i%50==49:
            print("H467_PROGRESS",start,i+1,flush=True)
    out=dict(experiment="H467",players=4,start=start,games=games,
             standard_original=True,full_independent_physical_replay=True,
             wins={name:sum(flags[name]) for name in flags},
             changed_games=sum(changed),strict_posterior_improvement_positions=improvements,
             expected_additional_wins=expected,max_enumerated_seat1_tables=max_table,
             paired=paired(flags["H467"],flags["H384"]),
             witnesses=witnesses,
             flags_hex={name:bytes(v).hex() for name,v in flags.items()},
             changed_hex=bytes(changed).hex(),
             caution="FOUR development only, posterior dominance is not per-deal nonregression")
    print("H467_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=GAMES)
    x=ap.parse_args()
    cohort(x.start,x.games)
