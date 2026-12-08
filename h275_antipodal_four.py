"""H275: test FOUR's antipodal PUBLIC target pair, coherent original-deal posterior.

FROZEN experiment. Preserve promoted H262's special sole-seat TEN mutex.
At third-last FOUR round, targets 2..9 with exactly one spent copy get two
antipodal public claimant seats plus sound outsider private-double claim.
The downstream Bayesian optimizer is rebuilt under H275Opening, NEVER
reusing H262's incompatible action-conditioned posterior. Only own hand,
seat and attributed public history are visible to live strategies.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random
import argparse
import json
from game import deal,play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible,subtract,weight_of_world,winner
from h262_public_ten_mutex import H262Opening, EARLY,TERMINAL
from h272_two_seat_certified import mutex_action
from h273_public_pair_risk_census import public_pairs
from h256_terminal_ten_public_lottery import paired_exact_p

SEEDS=(1961400000,1962400000)
GAMES=600


def h275_trigger(target,history):
    return (len(history)==EARLY and 2<=target<=9 and
            sum(v==target for _,moves,_ in history for _,v in moves)==1)


@dataclass(frozen=True)
class H275Opening:
    def __call__(self,hand,target,history,seat,rng):
        intended=H262Opening()(hand,target,history,seat,rng)
        if not h275_trigger(target,history):
            return intended
        # The nominees derive entirely from target, round, and attributed
        # prior public plays. No true hidden deal or oracle query here.
        owners=public_pairs(4,target,history)["antipodal"]
        return mutex_action(hand,intended,seat,owners,target)


@lru_cache(maxsize=256)
def h275_plan(public):
    """Original physical initial-deal posterior under the H275 opening.

    The public prefix under H275 MUST be modeled using H275Opening rather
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
    reference=H275Opening()
    pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                if subtract(remaining,h) is not None)
    singles=tuple((v,) for v in range(1,11) if remaining[v-1])
    supports=tuple(tuple(h for h in (pairs if s<2 else singles)
                         if compatible(public,s,h,reference))
                   for s in range(4))
    if any(not hs for hs in supports):
        raise AssertionError("H275 empty original-deck private support")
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
                        raise AssertionError("H275 invalid world physical multiplicity")
                    worlds.append((h0,h1,weight,payoff))
    if not worlds:
        raise AssertionError("H275 no possible original dealt hands")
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
        raise AssertionError("invalid H275 Bayesian expected payoff")
    return ({s:{h:h[best_actions[s][h]] for h in types[s]} for s in (0,1)},
            (len(worlds),mass,best_score))


@dataclass(frozen=True)
class H275CoherentFour:
    def __call__(self,hand,target,history,seat,rng):
        if len(hand)==1:
            return hand[0]
        if len(history)<TERMINAL:
            return H275Opening()(hand,target,history,seat,rng)
        if len(history)==TERMINAL and seat in (0,1) and len(hand)==2:
            tables,_info=h275_plan(tuple(history))
            own=tuple(sorted(hand))
            if own not in tables[seat]:
                raise AssertionError(("H275 own cards excluded from source-conditioned posterior",seat,own))
            choice=tables[seat][own]
            if choice not in hand: raise AssertionError("nonphysical H275 action")
            return choice
        return H275Opening()(hand,target,history,seat,rng)


def cohort(start,games=GAMES):
    from standard_champions import champion_standard
    if start not in SEEDS or not 2<=games<=GAMES:
        raise ValueError("must use untouched preregistered H275 FOUR seeds")
    counts=Counter()
    witnesses={}
    for k in range(games):
        seed=start+k
        hands=deal(4,Random(seed))
        if tuple(map(len,hands))!=(8,8,7,7):
            raise AssertionError("FOUR source cards wrong")
        old,ctl=play(hands,champion_standard(4),Random(seed+10000000),
                     cards_per_turn=1,trace=True)
        won,hist=play(hands,H275CoherentFour(),Random(seed+10000000),
                      cards_per_turn=1,trace=True)
        if (independent_replay(hands,ctl)>10)!=old or (
                independent_replay(hands,hist)>10)!=won:
            raise AssertionError(("H275 full original physical replay mismatch",seed))
        if ctl[:EARLY]!=hist[:EARLY]:
            raise AssertionError("H275 changed H262 protected early prefix")
        if any(tuple(s for s,_ in moves)!=tuple(range(4))
               for _,moves,_ in hist[:EARLY+1]):
            raise AssertionError("missing FOUR attributable active one-card play")
        counts["games"]+=1
        counts["H262_wins"]+=int(old)
        counts["H275_wins"]+=int(won)
        counts["rescues"]+=int(won and not old)
        counts["regressions"]+=int(old and not won)
        counts["h275_interventions"]+=int(hist[:TERMINAL]!=ctl[:TERMINAL])
        if won and not old:witnesses.setdefault("rescue",seed)
        if old and not won:witnesses.setdefault("regression",seed)
        if hist[:TERMINAL]!=ctl[:TERMINAL]:
            witnesses.setdefault("changed_opening",seed)
        if (k+1)%100==0:print("H275_PROGRESS",start,k+1,flush=True)
    result={"players":4,"start":start,"games":games,
            "counts":dict(sorted(counts.items())),
            "paired_p":paired_exact_p(counts["rescues"],counts["regressions"]),
            "witnesses":witnesses}
    print("H275_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("n",nargs="?",type=int,default=GAMES)
    x=p.parse_args()
    cohort(x.start,x.n)
