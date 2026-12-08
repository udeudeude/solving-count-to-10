"""H262 public SINGLE-ROUND mutex for FOUR's penultimate ten collision,
introduced at THIRD-LAST round with a coherent changed-policy original-deal
terminal posterior. No hidden opponents' hands or postdeal signaling.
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
from h256_terminal_ten_public_lottery import paired_exact_p

SEEDS = (1801400000, 1802400000)
GAMES = 1200
PRIORITY_SEAT = 3
EARLY = 5
TERMINAL = 6
MODE = "obsolete_only"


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
class H262Opening:
    def __call__(self, hand, target, history, seat, rng):
        intended=LastCopyGuard(4,MODE)(hand,target,history,seat,rng)
        if (len(history)==EARLY and target==10
            and sum(v==10 for _,moves,_ in history for _,v in moves)==1):
            return ten_mutex_decision(hand,seat,intended)
        return intended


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
def h262_plan(public):
    """Original physical initial-deal posterior under the H262 opening.

    The public prefix under H262 MUST be modeled using H262Opening rather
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
    reference=H262Opening()
    pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                if subtract(remaining,h) is not None)
    singles=tuple((v,) for v in range(1,11) if remaining[v-1])
    supports=tuple(tuple(h for h in (pairs if s<2 else singles)
                         if compatible(public,s,h,reference))
                   for s in range(4))
    if any(not hs for hs in supports):
        raise AssertionError("H262 empty original-deck private support")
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
                        raise AssertionError("H262 invalid world physical multiplicity")
                    worlds.append((h0,h1,weight,payoff))
    if not worlds:
        raise AssertionError("H262 no possible original dealt hands")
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
        raise AssertionError("invalid H262 Bayesian expected payoff")
    return ({s:{h:h[best_actions[s][h]] for h in types[s]} for s in (0,1)},
            (len(worlds),mass,best_score))


@dataclass(frozen=True)
class H262CoherentFour:
    def __call__(self, hand, target, history, seat, rng):
        if len(hand)==1:
            return hand[0]
        if len(history)<TERMINAL:
            return H262Opening()(hand,target,history,seat,rng)
        if len(history)==TERMINAL and seat in (0,1) and len(hand)==2:
            tables,_info=h262_plan(tuple(history))
            own=tuple(sorted(hand))
            if own not in tables[seat]:
                raise AssertionError(("H262 physical own hand absent from its posterior",seat,own))
            chosen=tables[seat][own]
            if chosen not in hand:
                raise AssertionError("H262 nonphysical action")
            return chosen
        return H262Opening()(hand,target,history,seat,rng)


def cohort(start,games=GAMES):
    if start not in SEEDS or not 2<=games<=GAMES:
        raise ValueError("unregistered original 4-seat cohort")
    from standard_champions import champion_standard
    n=Counter()
    witnesses={}
    for j in range(games):
        seed=start+j
        hands=deal(4,Random(seed))
        if tuple(map(len,hands))!=(8,8,7,7):
            raise AssertionError("original FOUR unequal hand invariant")
        baseline,old=play(hands,champion_standard(4),Random(seed+10_000_000),
                          cards_per_turn=1,trace=True)
        contender,new=play(hands,H262CoherentFour(),Random(seed+10_000_000),
                            cards_per_turn=1,trace=True)
        if (independent_replay(hands,old)>10)!=baseline or (
            (independent_replay(hands,new)>10)!=contender):
            raise AssertionError("independent original physical replay mismatch")
        if old[:EARLY]!=new[:EARLY]:
            raise AssertionError("H262 changed before the registered index5")
        n["games"]+=1
        n["champion_wins"]+=int(baseline)
        n["candidate_wins"]+=int(contender)
        n["openings_changed"]+=int(old[:TERMINAL]!=new[:TERMINAL])
        n["full_traces_changed"]+=int(old!=new)
        n["rescues"]+=int(contender and not baseline)
        n["regressions"]+=int(baseline and not contender)
        if contender and not baseline:witnesses.setdefault("rescue",seed)
        if baseline and not contender:witnesses.setdefault("regression",seed)
        if old[:TERMINAL]!=new[:TERMINAL]:witnesses.setdefault("opening_changed",seed)
        if (j+1)%100==0:
            print("H262_PROGRESS",start,j+1,flush=True)
    result={"players":4,"start":start,"games":games,
            "counts":dict(sorted(n.items())),
            "paired_two_sided_p":paired_exact_p(n["rescues"],n["regressions"]),
            "witnesses":witnesses}
    print("H262_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("games",nargs="?",type=int,default=GAMES)
    a=ap.parse_args()
    cohort(a.start,a.games)
