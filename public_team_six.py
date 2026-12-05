"""SIX STANDARD: public-belief team coordination via exact posterior sampling.

One common action table is constructed from attributed public plays, not
opponents' real hidden hands. The public posterior is counted exactly by a
physical-card dynamic program. Worlds used for *optimization* are samples,
so unlike FIVE's full enumeration the resulting policy has NO mathematical
noninferiority guarantee. A separate public posterior validation sample and
a strict positive margin gate reduce, but cannot eliminate, overfitting.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
from math import comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from policy_conditioned_posterior import actual_shield


@lru_cache(maxsize=64)
def public_team_plan_six(history, training=192, validation=512,
                         passes=2, margin=8):
    """Return (public tables, exact physical posterior mass, stats).

    'stats' = (baseline validation wins, challenger validation wins,
               changed table entries, accepted), all using an independent
    held-back *public hypothetical* world sample. Neither sample contains
    the actual hidden deal except by ordinary chance.
    """
    if len(history) != 3 or training not in (96, 192, 384) or validation not in (256,512,1024):
        raise ValueError("requires standard six-player history and declared sizes")
    if passes not in (1,2,3) or margin not in (0,4,8,16):
        raise ValueError("unrecognized predeal planning convention")
    if any(len(moves)!=6 or tuple(p for p,_ in moves)!=tuple(range(6))
           for _before,moves,_after in history):
        raise ValueError("requires one attributable play per player")
    seen=Counter(v for _before,moves,_after in history for _p,v in moves)
    surviving=tuple(3-seen[v] for v in range(1,11))
    if min(surviving)<0 or sum(surviving)!=12:
        raise ValueError("invalid public physical-card counts")
    target=history[-1][2]
    if target>10 or any(surviving[v-1]==0 for v in range(target,11)):
        return ((),0,(0,0,0,False))
    reference=actual_shield(6)
    pool=[v for v in range(1,11) for _ in range(surviving[v-1])]
    pairs=candidate_pairs(pool)
    options=[]
    for seat in range(6):
        admissible=[]
        for pair in pairs:
            if prior_play_compatible(reference,pair,history,seat):
                action=reference(pair,target,history,seat,Random(0))
                if action not in pair:raise AssertionError("illegal public baseline forecast")
                admissible.append((pair,pair.index(action)))
        if not admissible:
            raise AssertionError(("no physical candidate for seat",seat))
        options.append(tuple(admissible))

    @lru_cache(maxsize=None)
    def count(seat,left):
        if seat==6:
            return int(not any(left))
        s=0
        for pair,_ in options[seat]:
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            ways=comb(left[a],2) if a==b else left[a]*left[b]
            following=list(left);following[a]-=1;following[b]-=1
            s+=ways*count(seat+1,tuple(following))
        return s
    mass=count(0,surviving)
    if not 0<mass<=7484400:
        raise AssertionError(("invalid global physical posterior mass",mass))

    # Every seat derives precisely the same pseudorandom sample stream from
    # the complete public transcript and fixed pre-deal parameters.
    material=repr((history,training,validation,passes,margin)).encode("utf-8")
    seed=int.from_bytes(sha256(material).digest()[:8],"big")
    random=Random(seed)

    def draw():
        left=surviving
        assignment=[]
        for seat in range(6):
            full=count(seat,left)
            ticket=random.randrange(full)
            selected=None
            running=0
            for idx,(pair,_) in enumerate(options[seat]):
                a,b=pair[0]-1,pair[1]-1
                if left[a]<(2 if a==b else 1) or left[b]<1:
                    continue
                ways=comb(left[a],2) if a==b else left[a]*left[b]
                following=list(left);following[a]-=1;following[b]-=1
                nxt=tuple(following)
                weight=ways*count(seat+1,nxt)
                running+=weight
                if ticket<running:
                    selected=(idx,nxt)
                    break
            if selected is None or running>full:
                raise AssertionError(("posterior draw failed",seat,full,running))
            idx,left=selected
            assignment.append(idx)
        if any(left):
            raise AssertionError("sample left physical cards unassigned")
        return tuple(assignment)

    training_worlds=tuple(draw() for _ in range(training))
    validation_worlds=tuple(draw() for _ in range(validation))
    original=[[choice for _pair,choice in p] for p in options]
    current=[list(p) for p in original]

    @lru_cache(maxsize=32768)
    def wins(actions):
        played=[0]*10
        for value in actions:played[value-1]+=1
        return int(win_from_fourth(target,tuple(played),surviving))

    def action_tuple(world,tables):
        return tuple(options[seat][world[seat]][0][tables[seat][world[seat]]]
                     for seat in range(6))

    before=sum(wins(action_tuple(w,original)) for w in validation_worlds)
    changed=0
    for _pass in range(passes):
        moves_this_pass=0
        for seat in range(6):
            gains=[0]*len(options[seat])
            for world in training_worlds:
                idx=world[seat]
                pair,_old=options[seat][idx]
                if pair[0]==pair[1]:
                    continue
                moves=list(action_tuple(world,current))
                old_w=wins(tuple(moves))
                moves[seat]=pair[1-current[seat][idx]]
                gains[idx]+=wins(tuple(moves))-old_w
            for idx,gain in enumerate(gains):
                if gain>0:
                    current[seat][idx]=1-current[seat][idx]
                    moves_this_pass+=1
        changed+=moves_this_pass
        if moves_this_pass==0:break
    after=sum(wins(action_tuple(w,current)) for w in validation_worlds)
    accepted=bool(changed and after>=before+margin)
    if not accepted:current=original
    tables=tuple({pair:pair[actions[idx]]
                  for idx,(pair,_initial) in enumerate(options[seat])}
                 for seat,actions in enumerate(current))
    return tables,mass,(before,after,changed,accepted)


@dataclass(frozen=True)
class SampledPublicTeamSix:
    training:int=192
    validation:int=512
    passes:int=2
    margin:int=8

    def __call__(self,hand,target,history,player,rng):
        base=actual_shield(6)
        old=base(hand,target,history,player,rng)
        if len(history)!=3 or len(hand)!=2:
            return old
        tables,_mass,_stats=public_team_plan_six(
            tuple(history),self.training,self.validation,self.passes,self.margin)
        if not tables:return old
        pair=tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("true private SIX pair excluded",player,pair))
        action=tables[player][pair]
        if action not in hand:raise AssertionError("illegal SIX public-team action")
        return action


def cohort(start,count,audit=16):
    from final_round_reservation import independent_replay
    from game import deal,play
    from last_copy_shield_standard import paired
    from collections import Counter
    base=actual_shield(6)
    new=SampledPublicTeamSix()
    old_wins,new_wins=bytearray(count),bytearray(count)
    accepted=Counter()
    witnesses={}
    for i in range(count):
        seed=start+i
        physical=deal(6,Random(seed))
        a,trace_a=play(physical,base,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
        b,trace_b=play(physical,new,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
        old_wins[i],new_wins[i]=a,b
        assert trace_a[:3]==trace_b[:3],("modified opening",seed)
        if len(trace_a)>3:
            tables,mass,stats=public_team_plan_six(tuple(trace_a[:3]))
            accepted["public_prefixes"]+=1
            if tables:
                accepted["eligible"]+=1
                accepted["accepted"]+=int(stats[3])
                accepted["physical_mass_total"]+=mass
            else:
                accepted["irreversible"]+=1
        if i<audit:
            assert (independent_replay(physical,trace_a)>10)==a,("old replay",seed)
            assert (independent_replay(physical,trace_b)>10)==b,("new replay",seed)
            assert all(tuple(p for p,_ in moves)==tuple(range(6))
                       for _t,moves,_n in trace_b),("attribution",seed)
            if len(trace_a)>3 and tables:
                remaining=[list(h) for h in physical]
                for _before,moves,_after in trace_a[:3]:
                    for seat,v in moves:remaining[seat].remove(v)
                for seat,hand in enumerate(remaining):
                    pair=tuple(sorted(hand))
                    assert len(hand)==2 and pair in tables[seat],("support",seed,seat)
                    assert tables[seat][pair] in hand,("private legality",seed,seat)
        if b and not a:witnesses.setdefault("rescue",seed)
        if a and not b:witnesses.setdefault("regression",seed)
    r,l,d,h=paired(new_wins,old_wins)
    print("SIX_SAMPLED_PUBLIC_TEAM",start,count,
          "shield",sum(old_wins),"new",sum(new_wins),
          "rescues",r,"regressions",l,"delta_pp",round(d,6),
          "half95_pp",round(h,6),"acceptance",dict(accepted),
          "witnesses",witnesses,flush=True)
    return old_wins,new_wins


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=16)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
