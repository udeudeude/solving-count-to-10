"""H124: Correct the original-deal physical posterior of FIVE's exact team.

FIVE's H75 champion used exact world support but incorrect residual-deck
likelihoods. This wrapper starts from the current H75 champion's entire
public contingent fifth-round team table; then improves its true,
original-deal conditional winning mass. Historic H75 code is untouched.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import factorial, prod, sqrt
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from game import deal,play
from last_copy_shield_standard import paired
from policy_conditioned_posterior import actual_shield
from public_team_five import public_team_plan_five
from standard_champions import champion_standard


@lru_cache(maxsize=128)
def corrected_public_team_five(history, passes=2):
    """Return (public seat tables, physical mass, (old,new,worlds,flips)).

    Unlike H75, weights come from the ORIGINAL 30-card uniformly shuffled
    deal, rather than a fictional redeal of ten residual cards.
    """
    history=tuple(history)
    if len(history)!=4 or passes not in (1,2,3):
        raise ValueError("requires public four-round FIVE cut")
    if any(tuple(p for p,v in moves)!=tuple(range(5))
           for before,moves,after in history):
        raise ValueError("requires attributable simultaneous one-card rounds")
    legacy,m_old,old_stats,old_flips=public_team_plan_five(
        history,"best",3,"shield")
    if not legacy:
        return ((),0,(0,0,0,0))
    target=history[-1][2]
    used=Counter(v for before,moves,after in history for p,v in moves)
    remaining=tuple(3-used[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=10:
        raise ValueError("not a physical FIVE terminal state")
    pool=[v for v in range(1,11) for _ in range(remaining[v-1])]
    candidates=candidate_pairs(pool)
    original=actual_shield(5)
    options=[]
    prior_counts=[Counter(v for before,moves,after in history
                          for p,v in moves if p==seat) for seat in range(5)]
    denominators=[]
    for seat in range(5):
        local=[]
        divs=[]
        for pair in candidates:
            if not prior_play_compatible(original,pair,history,seat):
                continue
            if pair not in legacy[seat]:
                raise AssertionError(("H124 legacy missing locally eligible pair",
                                      seat,pair))
            action=legacy[seat][pair]
            if action not in pair:
                raise AssertionError("reference played absent card")
            local.append((pair,pair.index(action)))
            divs.append(prod(factorial(prior_counts[seat][v]+pair.count(v))
                            for v in range(1,11)))
        if not local:
            raise AssertionError(("no initial FIVE world",seat))
        options.append(tuple(local))
        denominators.append(tuple(divs))
    current=[[original_index for pair,original_index in opts]
             for opts in options]
    worlds=[]
    pick=[0]*5
    def visit(seat,left,denominator):
        if seat==5:
            if any(left):return
            numerator=6**10
            if numerator%denominator:
                raise AssertionError("noninteger initial deal multiplicity")
            worlds.append((tuple(pick),numerator//denominator))
            return
        for i,(pair,_action) in enumerate(options[seat]):
            a,b=pair[0]-1,pair[1]-1
            if left[a] < (2 if a==b else 1) or left[b]<1:
                continue
            next_left=list(left)
            next_left[a]-=1;next_left[b]-=1
            pick[seat]=i
            visit(seat+1,tuple(next_left),denominator*denominators[seat][i])
    visit(0,remaining,1)
    if not worlds:
        raise AssertionError("no jointly feasible FIVE initial worlds")
    mass=sum(weight for _,weight in worlds)
    if not 0<mass<=factorial(30)//factorial(6)**5:
        raise AssertionError(("five original mass invalid",mass))
    @lru_cache(maxsize=65536)
    def win(actions):
        counts=[0]*10
        for v in actions:counts[v-1]+=1
        return int(win_from_fourth(target,tuple(counts),remaining))
    def selected(indices):
        return tuple(options[s][indices[s]][0][current[s][indices[s]]]
                     for s in range(5))
    def expected():
        return sum(weight*win(selected(indices)) for indices,weight in worlds)
    before=expected()
    flips=0
    for _ in range(passes):
        changed=0
        for seat in range(5):
            gains=[0]*len(options[seat])
            for indices,weight in worlds:
                idx=indices[seat]
                pair,_reference=options[seat][idx]
                if pair[0]==pair[1]:
                    continue
                actions=list(selected(indices))
                reference_score=win(tuple(actions))
                actions[seat]=pair[1-current[seat][idx]]
                gains[idx]+=weight*(win(tuple(actions))-reference_score)
            for idx,gain in enumerate(gains):
                if gain>0:
                    current[seat][idx]=1-current[seat][idx]
                    changed+=1
        flips+=changed
        if not changed:break
    after=expected()
    if after<before:
        raise AssertionError(("corrected FIVE exact mass decreased",before,after))
    return (tuple({pair:pair[current[seat][idx]]
                   for idx,(pair,_old) in enumerate(opts)}
                  for seat,opts in enumerate(options)),
            mass,(before,after,len(worlds),flips))


@dataclass(frozen=True)
class CorrectedChampionFive:
    passes:int=2
    def __post_init__(self):
        if self.passes not in (1,2,3):
            raise ValueError("unsupported public FIVE passes")
    def __call__(self,hand,target,history,player,rng):
        reference=champion_standard(5)(hand,target,history,player,rng)
        if len(history)!=4 or len(hand)!=2:
            return reference
        tables,mass,stats=corrected_public_team_five(tuple(history),self.passes)
        if not tables:return reference
        pair=tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("H124 real pair outside public plan",player,pair))
        selected=tables[player][pair]
        if selected not in hand:raise AssertionError("H124 absent card")
        return selected


def cohort(start,n,audit=24):
    if n<2:raise ValueError("at least two source deals")
    controls={
        "h75":champion_standard(5),
        "corrected_five_1pass":CorrectedChampionFive(1),
        "corrected_five_2pass":CorrectedChampionFive(2),
    }
    out={name:bytearray(n) for name in controls}
    stats=Counter()
    first={}
    rb=[]
    for i in range(n):
        seed=start+i
        physical=deal(5,Random(seed))
        histories={}
        for name,policy in controls.items():
            won,history=play(physical,policy,Random(seed+10_000_000),
                             trace=True,cards_per_turn=1)
            out[name][i]=won
            histories[name]=history
            if i<audit or (name!="h75" and history!=histories["h75"]):
                assert (independent_replay(physical,history)>10)==won,(seed,name)
                assert all(tuple(p for p,v in moves)==tuple(range(5))
                           for before,moves,after in history),(seed,name)
        old=histories["h75"]
        for name in ("corrected_five_1pass","corrected_five_2pass"):
            assert histories[name][:4]==old[:4],(seed,name)
            if out[name][i] and not out["h75"][i]:
                first.setdefault((name,"rescue"),seed)
            if out["h75"][i] and not out[name][i]:
                first.setdefault((name,"regression"),seed)
        gain=0.0
        if len(old)>4:
            tables,mass,info=corrected_public_team_five(old[:4],2)
            if tables:
                stats["eligible"]+=1
                stats["worlds_sum"]+=info[2]
                stats["flips"]+=info[3]
                stats["strict_prefixes"]+=(info[1]>info[0])
                gain=(info[1]-info[0])/mass
                if gain>0:first.setdefault("first_true_conditional_gain",seed)
                assert 0<=gain<=1,(seed,gain)
                if i<audit:
                    left=[list(h) for h in physical]
                    for before,moves,after in old[:4]:
                        for seat,v in moves:left[seat].remove(v)
                    for seat,hand in enumerate(left):
                        pair=tuple(sorted(hand))
                        assert len(pair)==2
                        assert prior_play_compatible(
                            actual_shield(5),pair,old[:4],seat)
                        assert pair in tables[seat]
                        action=dict(histories["corrected_five_2pass"][4][1])[seat]
                        assert action==tables[seat][pair]
        rb.append(gain)
        if (i+1)%100==0:
            print("H124_PROGRESS",start,i+1,
                  {key:sum(w) for key,w in out.items()},flush=True)
    print("H124_FIVE",start,n,"wins",{k:sum(v) for k,v in out.items()},
          "stats",dict(stats),
          "witnesses",{str(k):v for k,v in first.items()},flush=True)
    for name in ("corrected_five_1pass","corrected_five_2pass"):
        r,l,d,h=paired(out[name],out["h75"])
        print("H124_PAIRED",start,name,"rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    avg=sum(rb)/n
    var=sum((x-avg)**2 for x in rb)/(n-1)
    print("H124_TRUE_EXPECTATION",start,"mean_gain_pp",
          round(100*avg,8),"half95_pp",round(100*1.96*sqrt(var/n),8),
          "strict_prefixes",sum(x>0 for x in rb),flush=True)
    return out


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=24)
    args=p.parse_args()
    cohort(args.start,args.count,args.audit)
