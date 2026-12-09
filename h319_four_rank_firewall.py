"""H319 original FOUR first-round all-rank public-private rank firewall,
with H262 unchanged subsequent opening and rebuilt original physical posterior.
Only public history and private own cards are available to any live player.
"""
import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible, subtract, weight_of_world, winner
from h219_last_copy_guard import LastCopyGuard
from h262_public_ten_mutex import H262Opening as FrozenH262Opening
from h256_terminal_ten_public_lottery import paired_exact_p
from standard_champions import champion_standard

SEEDS = (3201190400, 3202190400)
GAMES = 300
PRIORITY_SEAT = 3
EARLY = 5
TERMINAL = 6
MODE = "obsolete_only"
MODES = ("duplicate_cyclic","low")


def ten_mutex_decision(own, seat, intended):
    """Only own cards and fixed PUBLIC seat priority: a 10-owner monopoly.

    With current target 10, every other non10 rank is obsolete. A public
    prior 10 has been spent, so if seat3 has ten, all other ten-holders
    have some non10 alternative (except no-one else if seat3 has both).
    """
    if intended not in own or not own:
        raise ValueError("proposed play must be physical")
    if seat == PRIORITY_SEAT and 10 in own:
        return 10
    if seat != PRIORITY_SEAT and intended == 10:
        non_ten = [v for v in own if v != 10]
        if non_ten:
            return min(non_ten)
    return intended


@dataclass(frozen=True)
class H319Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H319 FOUR charter mode not frozen")

    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0 <= seat < 4:
            raise ValueError("H319 physical own hand and active FOUR seat")
        if not history:
            if target != 1: raise AssertionError("first original target must be 1")
            from h316_protected_rank_charters import charter_action
            return charter_action(hand,seat,4,self.mode)
        return FrozenH262Opening()(hand,target,history,seat,rng)


def exact_mutex_geometry():
    """Exhaustive rank-ten allocations across legitimate third-last FOUR hands.

    Conditional on public target10, one 10 already discarded, and priority
    seat 3 HOLDING a ten, the public protocol MUST uniquely play 10 this
    round, hence wins immediately. It doesn't predict how often owner has10.
    """
    from itertools import product
    caps=(3,3,2,2) # FOUR after FIVE rounds
    cells=[]
    for ranks in product(*(range(c+1) for c in caps)):
        if sum(ranks)!=2 or ranks[PRIORITY_SEAT]==0:
            continue
        # Reconstruct hand shape with placeholders strictly below target10.
        hands=[tuple([10]*m + [1]*(caps[s]-m))
               for s,m in enumerate(ranks)]
        played=[ten_mutex_decision(h,s,10 if 10 in h else 1)
                for s,h in enumerate(hands)]
        copies=Counter(played)[10]
        if copies!=1:
            raise AssertionError(("mutex collision despite priority ten",ranks,played))
        cells.append({"allocation":ranks,"ten_count":copies})
    return cells


@lru_cache(maxsize=256)
def h319_plan(public, mode):
    """Original physical initial-deal posterior under the H319 opening.

    The public prefix under H319 MUST be modeled using H319Opening rather
    than H220's or H260's earlier-reference likelihood. This enumerates
    original 30-card weighted deals; no live true opponent card is queried.
    """
    public=tuple(public)
    if len(public)!=6 or any(tuple(p for p,_ in moves)!=(0,1,2,3)
                             for _,moves,_ in public):
        raise ValueError("original FOUR public 6-round actions required")
    shown=Counter(v for _,moves,_ in public for _,v in moves)
    remaining=tuple(3-shown[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=6:
        raise ValueError("physical remaining rank counts invalid")
    reference=H319Opening(mode)
    pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                if subtract(remaining,h) is not None)
    singles=tuple((v,) for v in range(1,11) if remaining[v-1])
    supports=tuple(tuple(h for h in (pairs if s<2 else singles)
                         if compatible(public,s,h,reference))
                   for s in range(4))
    if any(not hs for hs in supports):
        raise AssertionError("H319 empty original-deck private support")
    worlds=[]
    for h0 in supports[0]:
        l0=subtract(remaining,h0)
        for h1 in supports[1]:
            l1=subtract(l0,h1)
            if l1 is None:continue
            for h2 in supports[2]:
                l2=subtract(l1,h2)
                if l2 is None:continue
                for h3 in supports[3]:
                    l3=subtract(l2,h3)
                    if l3 is None or any(l3):continue
                    hands=(h0,h1,h2,h3)
                    weight=weight_of_world(public,hands,remaining,"initial")
                    payoff=tuple(winner(public[-1][2],*hands,a,b)
                                 for a in h0 for b in h1)
                    if weight<=0 or len(payoff)!=4:
                        raise AssertionError("H319 invalid world physical multiplicity")
                    worlds.append((h0,h1,weight,payoff))
    if not worlds:
        raise AssertionError("H319 no possible original dealt hands")
    types={s:sorted({w[s] for w in worlds}) for s in (0,1)}
    grouped={s:defaultdict(list) for s in (0,1)}
    for w in worlds:
        grouped[0][w[0]].append(w)
        grouped[1][w[1]].append(w)
    def start(label):
        pair={"low":(0,0),"high":(1,1),"low_high":(0,1),"high_low":(1,0)}[label]
        return {s:{h:pair[s] for h in types[s]} for s in (0,1)}
    def evaluate(actions):
        return sum(weight*pay[2*actions[0][h0]+actions[1][h1]]
                   for h0,h1,weight,pay in worlds)
    def improve(actions,order):
        for _ in range(4):
            swaps=0
            for s in order:
                for hand in types[s]:
                    if hand[0]==hand[1]:continue
                    values=[0,0]
                    for h0,h1,weight,payoff in grouped[s][hand]:
                        other=actions[1-s][h1 if s==0 else h0]
                        for action in (0,1):
                            key=2*action+other if s==0 else 2*other+action
                            values[action]+=weight*payoff[key]
                    if values[0]!=values[1]:
                        new=int(values[1]>values[0])
                        swaps+=int(actions[s][hand]!=new)
                        actions[s][hand]=new
            if swaps==0:break
        return actions
    best_actions=start("low")
    best_score=evaluate(best_actions)
    for name in ("low","high","low_high","high_low"):
        for order in ((0,1),(1,0)):
            trial=improve(start(name),order)
            score=evaluate(trial)
            if score>best_score:
                best_score=score
                best_actions=trial
    mass=sum(w[2] for w in worlds)
    if not 0<=best_score<=mass:
        raise AssertionError("invalid H319 Bayesian expected payoff")
    return ({s:{h:h[best_actions[s][h]] for h in types[s]} for s in (0,1)},
            (len(worlds),mass,best_score))


@dataclass(frozen=True)
class H319CoherentFour:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H319 frozen mode only")

    def __call__(self, hand, target, history, seat, rng):
        if len(hand)==1:
            return hand[0]
        if len(history)<TERMINAL:
            return H319Opening(self.mode)(hand,target,history,seat,rng)
        if len(history)==TERMINAL and seat in (0,1) and len(hand)==2:
            tables,_info=h319_plan(tuple(history),self.mode)
            own=tuple(sorted(hand))
            if own not in tables[seat]:
                raise AssertionError(("H319 actual own FOUR pair excluded",seat,own))
            chosen=tables[seat][own]
            if chosen not in hand:
                raise AssertionError("H319 nonphysical optimized card")
            return chosen
        return H319Opening(self.mode)(hand,target,history,seat,rng)


def cohort(start, mode, games=GAMES, audit=GAMES):
    if start not in SEEDS or mode not in MODES or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("H319 frozen original FOUR development blocks")
    policies={"H262": champion_standard(4),
              "same_opening_weak": H319Opening(mode),
              "H319": H319CoherentFour(mode)}
    n=Counter()
    witnesses={}
    for j in range(games):
        seed=start+j
        hands=deal(4,Random(seed))
        assert tuple(map(len,hands))==(8,8,7,7)
        assert Counter(v for h in hands for v in h)==Counter(
            {v:3 for v in range(1,11)})
        wins={}
        traces={}
        for label,policy in policies.items():
            won,hist=play(hands,policy,Random(seed+10000000),
                          cards_per_turn=1,trace=True)
            wins[label],traces[label]=won,hist
            n[label+"_wins"]+=int(won)
            if j<audit:
                assert (independent_replay(hands,hist)>10)==won
                for ridx,(_t,moves,_a) in enumerate(hist):
                    active=(0,1,2,3) if ridx<7 else (0,1)
                    assert tuple(s for s,_ in moves)==active
        assert traces["H319"][:6]==traces["same_opening_weak"][:6]
        first=Counter(v for _,v in traces["H319"][0][1])
        if any(first[r]>=3 for r in range(1,11)):
            raise AssertionError("H319 all rank triple firewall violated")
        n["count1_unique_H319"]+=int(first[1]==1)
        prior=Counter(v for _,v in traces["H262"][0][1])
        n["count1_unique_H262"]+=int(prior[1]==1)
        n["triples_H262"]+=int(any(prior[r]==3 for r in range(1,11)))
        n["first_changed"]+=int(traces["H319"][0]!=traces["H262"][0])
        n["first_six_changed"]+=int(traces["H319"][:6]!=traces["H262"][:6])
        if len(traces["H319"])>6:
            public=traces["H319"][:6]
            tables,_meta=h319_plan(public,mode)
            n["terminal_plans"]+=1
            if j<audit:
                rest=[list(h) for h in hands]
                for _t,moves,_a in public:
                    for seat,value in moves:rest[seat].remove(value)
                assert tuple(map(len,rest))==(2,2,1,1)
                for seat in (0,1):
                    own=tuple(sorted(rest[seat]))
                    assert own in tables[seat]
                    assert tables[seat][own] in own
        for reference in ("H262","same_opening_weak"):
            if wins["H319"] and not wins[reference]:
                n["rescue_vs_"+reference]+=1
                witnesses.setdefault("rescue_vs_"+reference,seed)
            if wins[reference] and not wins["H319"]:
                n["regression_vs_"+reference]+=1
                witnesses.setdefault("regression_vs_"+reference,seed)
        if (j+1)%50==0:
            print("H319_PROGRESS",mode,start,j+1,flush=True)
    p={k:paired_exact_p(n["rescue_vs_"+k],n["regression_vs_"+k])
       for k in ("H262","same_opening_weak")}
    report={"players":4,"mode":mode,"start":start,"games":games,
            "counts":dict(sorted(n.items())),
            "paired_exact_p":p,"witness_seeds":witnesses,
            "original_policy_conditioned_posterior":True,
            "independently_replayed_every_original_game":audit==games,
            "all_rank_first_round_triple_firewall":True,
            "untouched_championship_holdouts_used":False}
    print("H319_COMPLETE "+json.dumps(report,sort_keys=True),flush=True)
    return report


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("mode",choices=MODES)
    ap.add_argument("start",type=int,choices=SEEDS)
    ap.add_argument("games",nargs="?",type=int,default=GAMES)
    ap.add_argument("--audit",type=int,default=GAMES)
    a=ap.parse_args()
    cohort(a.start,a.mode,a.games,a.audit)
