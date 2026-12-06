"""H188: FIVE's exact ORIGINAL-deal posterior after an altered H139 opening.

Conditional world support is filtered with the ACTUAL changed public
opening convention, rather than recycling the old H127 Bayesian support.
On large world sets the entire team publicly falls back to the same legal
anonymous terminal. Never inspect actual opponents' hands in live play.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import factorial,prod
from random import Random

from exact_belief import candidate_pairs,prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from game import deal,play
from h186_count_certificate_standard import CountCertificateCharter
from last_copy_shield_standard import paired
from standard_champions import champion_standard

MODES=("count_rotate_certificate",)


@lru_cache(maxsize=96)
def h188_count_five_plan(history,mode="count_rotate_certificate",cap=5000,passes=2):
    """Return (five public tables, mass, (worlds, before, after, flips))."""
    history=tuple(history)
    if len(history)!=4 or mode not in MODES or cap not in (1000,5000,10000) or passes not in (1,2):
        raise ValueError("FIVE four-round attributable cut and registered modes")
    if any(tuple(p for p,_v in moves)!=(0,1,2,3,4)
           for _t,moves,_a in history):
        raise ValueError("attributable one-card FIVE required")
    target=history[-1][2]
    shown=Counter(v for _t,moves,_a in history for _p,v in moves)
    remaining=tuple(3-shown[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=10:
        raise ValueError("invalid physical residual FIVE deck")
    if target>10 or any(remaining[v-1]==0 for v in range(target,11)):
        return (),0,(0,0,0,0)
    pool=[v for v in range(1,11) for _ in range(remaining[v-1])]
    possibilities=candidate_pairs(pool)
    base=CountCertificateCharter(5,mode)
    prior=[Counter(v for _t,moves,_a in history for p,v in moves if p==seat)
           for seat in range(5)]
    options=[]
    denominators=[]
    for seat in range(5):
        local=[]
        divisor=[]
        for pair in possibilities:
            if not prior_play_compatible(base,pair,history,seat):
                continue
            action=base(pair,target,history,seat,Random(0))
            if action not in pair:
                raise AssertionError("illegal hypothetical baseline action")
            local.append((pair,pair.index(action)))
            divisor.append(prod(factorial(prior[seat][v]+pair.count(v))
                                for v in range(1,11)))
        if not local:
            raise AssertionError("no privately compatible FIVE pair")
        options.append(tuple(local))
        denominators.append(tuple(divisor))

    @lru_cache(maxsize=None)
    def world_count(seat,left):
        if seat==5:return int(not any(left))
        total=0
        for pair,_idx in options[seat]:
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:continue
            next_left=list(left)
            next_left[a]-=1;next_left[b]-=1
            total+=world_count(seat+1,tuple(next_left))
        return total
    worlds=world_count(0,remaining)
    if worlds==0:
        raise AssertionError("globally impossible FIVE prefix")
    if worlds>cap:
        return (),0,(worlds,0,0,0)

    indexed=[]
    pick=[0]*5
    def enumerate_worlds(seat,left,denominator):
        if seat==5:
            if any(left):raise AssertionError("world leaves unallocated cards")
            n=6**10
            if n%denominator:raise AssertionError("nonintegral true physical weight")
            indexed.append((tuple(pick),n//denominator))
            return
        for idx,(pair,_action) in enumerate(options[seat]):
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:continue
            next_left=list(left);next_left[a]-=1;next_left[b]-=1
            pick[seat]=idx
            enumerate_worlds(seat+1,tuple(next_left),
                denominator*denominators[seat][idx])
    enumerate_worlds(0,remaining,1)
    if len(indexed)!=worlds:raise AssertionError("world count discrepancy")
    mass=sum(w for _index,w in indexed)
    if not 0<mass<=factorial(30)//factorial(6)**5:
        raise AssertionError("invalid labeled initial-world mass")

    @lru_cache(maxsize=65536)
    def winner(actions):
        counts=[0]*10
        for v in actions:counts[v-1]+=1
        return int(win_from_fourth(target,tuple(counts),remaining))
    tables=[[idx for _pair,idx in opts] for opts in options]
    def actions(indices):
        return tuple(options[s][indices[s]][0][tables[s][indices[s]]]
                     for s in range(5))
    def expected():
        return sum(w*winner(actions(indices)) for indices,w in indexed)
    before=expected()
    flips=0
    for _ in range(passes):
        for seat in range(5):
            gains=[0]*len(options[seat])
            for indices,w in indexed:
                idx=indices[seat]
                pair,_old=options[seat][idx]
                if pair[0]==pair[1]:continue
                now=list(actions(indices))
                base_score=winner(tuple(now))
                now[seat]=pair[1-tables[seat][idx]]
                gains[idx]+=w*(winner(tuple(now))-base_score)
            for idx,gain in enumerate(gains):
                if gain>0:
                    tables[seat][idx]=1-tables[seat][idx]
                    flips+=1
    after=expected()
    assert 0<=before<=after<=mass
    return (tuple({pair:pair[tables[seat][idx]]
                   for idx,(pair,_old) in enumerate(opts)}
                  for seat,opts in enumerate(options)),
            mass,(worlds,before,after,flips))


@dataclass(frozen=True)
class H188CountFive:
    mode:str="count_rotate_certificate"
    cap:int=5000
    passes:int=2
    def __post_init__(self):
        if self.mode not in MODES or self.cap not in (1000,5000,10000) or self.passes not in (1,2):
            raise ValueError("registered FIVE experiments only")
    def __call__(self,hand,target,history,player,rng):
        original=CountCertificateCharter(5,self.mode)(
            hand,target,history,player,rng)
        if len(history)!=4 or len(hand)!=2:
            return original
        table,mass,info=h188_count_five_plan(tuple(history),
                                         self.mode,self.cap,self.passes)
        if not table:return original
        pair=tuple(sorted(hand))
        if pair not in table[player]:
            raise AssertionError(("real FIVE pair excluded by changed prior",
                                  player,pair,self.mode))
        move=table[player][pair]
        if move not in hand:raise AssertionError("invalid FIVE public-team move")
        return move


def cohort(start,n,audit=5):
    if n<2 or not 0<=audit<=n:raise ValueError("n>=2")
    arms={"champion":champion_standard(5)}
    for mode in MODES:
        arms[mode+"_anonymous"]=CountCertificateCharter(5,mode)
        arms[mode+"_corrected"]=H188CountFive(mode)
    out={k:bytearray(n) for k in arms}
    stats=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(5,Random(seed))
        traces={}
        for name,policy in arms.items():
            won,trace=play(hands,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            out[name][i]=won;traces[name]=trace
            if i<audit or (name!="champion" and trace!=traces["champion"]):
                assert (independent_replay(hands,trace)>10)==won
                assert all(tuple(p for p,_v in moves)==(0,1,2,3,4)
                           for _t,moves,_a in trace)
        for mode in MODES:
            original=traces[mode+"_anonymous"]
            new=traces[mode+"_corrected"]
            assert original[:4]==new[:4]
            if len(original)>4:
                table,mass,info=h188_count_five_plan(original[:4],mode,5000,2)
                stats[(mode,"eligible")]+=int(bool(table))
                stats[(mode,"skipped")]+=int(not bool(table))
                if table:
                    worlds,before,after,flips=info
                    assert 0<=before<=after<=mass
                    stats[(mode,"strict_expected_gain")]+=int(after>before)
                    stats[(mode,"flips")]+=flips
                    if i<audit:
                        left=[list(h) for h in hands]
                        for _t,moves,_a in original[:4]:
                            for seat,v in moves:left[seat].remove(v)
                        for seat in range(5):
                            pair=tuple(sorted(left[seat]))
                            assert prior_play_compatible(
                                CountCertificateCharter(5,mode),
                                pair,original[:4],seat)
                            assert pair in table[seat]
                            assert dict(new[4][1])[seat]==table[seat][pair]
            if out[mode+"_corrected"][i] and not out["champion"][i]:
                witnesses.setdefault(mode+"_rescue_vs_champion",seed)
            if out["champion"][i] and not out[mode+"_corrected"][i]:
                witnesses.setdefault(mode+"_regression_vs_champion",seed)
        if (i+1)%50==0:
            print("H188_PROGRESS",start,i+1,
                  {k:sum(v) for k,v in out.items()},flush=True)
    print("H188_FIVE",start,n,"wins",
          {k:sum(v) for k,v in out.items()},
          "stats",{str(k):v for k,v in stats.items()},
          "witnesses",witnesses,flush=True)
    for mode in MODES:
        for other in (mode+"_anonymous","champion"):
            r,l,d,h=paired(out[mode+"_corrected"],out[other])
            print("H188_PAIRED",start,n,mode,"vs",other,
                  "rescues",r,"regressions",l,
                  "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=5)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
