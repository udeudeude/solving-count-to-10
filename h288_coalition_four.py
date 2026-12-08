"""H288 FOUR STANDARD: cooperative private-response flips atop H262.

Preagreed two-person response tables at the last decision are optimized on
the exact ORIGINAL-deck H262-conditioned posterior. Runtime decisions see
only own remaining hand and attributable public transcript; the list of
hypothetical worlds is used to design a PUBLIC codebook, not to inspect a
live opponent's hand. This is a new candidate, NOT a champion.
"""
from collections import Counter,defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random
import argparse,json

from h128_four_true_prior import compatible,subtract,weight_of_world,winner
from h262_public_ten_mutex import H262Opening,h262_plan,EARLY,TERMINAL
from game import deal,play
from final_round_reservation import independent_replay
from h256_terminal_ten_public_lottery import paired_exact_p
from standard_champions import champion_standard

SEEDS=(2034888100,2034988100)
GAMES=600

@lru_cache(maxsize=256)
def h288_plan(public):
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
    # H288: two-seat *coalitional* reversals followed by ordinary coordinate
    # polishing. Only PRIVATE pair-type response table entries change.
    # The two flipped types must actually co-occur in an original-deck world.
    # This strict-score gate preserves the incumbent H262 Bayesian expected payoff.
    incumbent_score=best_score
    joint_steps=0
    edges=sorted({(h0,h1) for h0,h1,_wt,_pay in worlds
                  if h0[0]!=h0[1] and h1[0]!=h1[1]})
    for _wave in range(3):
        champion_trial=None
        champion_score=best_score
        for h0,h1 in edges:
            candidate={0:dict(best_actions[0]),1:dict(best_actions[1])}
            candidate[0][h0]=1-candidate[0][h0]
            candidate[1][h1]=1-candidate[1][h1]
            candidate=improve(candidate,(0,1))
            score=evaluate(candidate)
            if score>champion_score:
                champion_score=score
                champion_trial=candidate
        if champion_trial is None:
            break
        best_actions=champion_trial
        best_score=champion_score
        joint_steps+=1
    mass=sum(w[2] for w in worlds)
    if not 0<=best_score<=mass:
        raise AssertionError("invalid H262 Bayesian expected payoff")
    return ({s:{h:h[best_actions[s][h]] for h in types[s]} for s in (0,1)},
            (len(worlds),mass,best_score,incumbent_score,joint_steps))


@dataclass(frozen=True)
class H288CoalitionFour:
    def __call__(self, hand, target, history, seat, rng):
        if len(hand)==1:
            return hand[0]
        if len(history)<TERMINAL:
            return H262Opening()(hand,target,history,seat,rng)
        if len(history)==TERMINAL and seat in (0,1) and len(hand)==2:
            tables,_info=h288_plan(tuple(history))
            own=tuple(sorted(hand))
            if own not in tables[seat]:
                raise AssertionError(("H262 physical own hand absent from its posterior",seat,own))
            chosen=tables[seat][own]
            if chosen not in hand:
                raise AssertionError("H262 nonphysical action")
            return chosen
        return H262Opening()(hand,target,history,seat,rng)


def cohort(start,n=GAMES):
    if start not in SEEDS or not 2<=n<=GAMES:
        raise ValueError("H288 only frozen original-deck FOUR development seeds")
    counts=Counter()
    witnesses={}
    old_policy=champion_standard(4)
    new_policy=H288CoalitionFour()
    for j in range(n):
        seed=start+j
        original=deal(4,Random(seed))
        assert tuple(map(len,original))==(8,8,7,7)
        old_win,old=play(original,old_policy,Random(seed+10000000),
                         trace=True,cards_per_turn=1)
        new_win,new=play(original,new_policy,Random(seed+10000000),
                         trace=True,cards_per_turn=1)
        for victory,trace in ((old_win,old),(new_win,new)):
            assert (independent_replay(original,trace)>10)==victory
            for ix,(_before,moves,_after) in enumerate(trace):
                active=tuple(s for s in range(4) if len(original[s])>ix)
                assert tuple(p for p,_ in moves)==active
        assert old[:TERMINAL]==new[:TERMINAL],("opening changed",seed)
        counts["deals"]+=1
        counts["champion_wins"]+=int(old_win)
        counts["challenger_wins"]+=int(new_win)
        counts["rescues"]+=int(new_win and not old_win)
        counts["regressions"]+=int(old_win and not new_win)
        counts["traces_changed"]+=int(old!=new)
        if new_win and not old_win:witnesses.setdefault("rescue",seed)
        if old_win and not new_win:witnesses.setdefault("regression",seed)
        if len(old)>TERMINAL:
            tab,info=h288_plan(tuple(old[:TERMINAL]))
            counts["eligible_terminal_prefix"]+=1
            counts["strict_posterior_gains"]+=int(info[2]>info[3])
            counts["joint_flip_waves"]+=info[4]
            counts["total_mass_adjusted_exact_gain"]+=(info[2]-info[3])/info[1]
        if j%100==99:
            print("H288_PROGRESS",start,j+1,flush=True)
    result={"players":4,"start":start,"games":n,
            "counts":dict(sorted(counts.items())),
            "first_witnesses":witnesses,
            "exact_p":paired_exact_p(counts["rescues"],counts["regressions"])}
    print("H288_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("start",type=int,choices=SEEDS)
    a.add_argument("games",type=int,nargs="?",default=GAMES)
    args=a.parse_args()
    cohort(args.start,args.games)
