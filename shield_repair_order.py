"""Private-hand omniscient auditor: minimum simultaneous seat repairs.

This is NOT a playable policy; every full-hand access stays in an
offline diagnostic. It identifies whether a failed penultimate decision
can be saved by one seat's change or requires several *coordinated*
simultaneous changes under the public one-card rules.
"""
from collections import Counter
from itertools import product
from random import Random
from game import deal,play
from final_round_reservation import advance,independent_replay
from last_copy_shield_standard import champion,LastCopyShield,PENULTIMATE_ROUND


def minimum_repairs(remains,target,original_actions):
    best=None
    witness=None
    for chosen in product(*[tuple(sorted(set(h))) for h in remains]):
        left=[list(h) for h in remains]
        for seat,value in enumerate(chosen):
            left[seat].remove(value)
        after=advance(target,chosen)
        if after<=10:
            after=advance(after,[h[0] for h in left if h])
        if after<=10:continue
        distance=sum(value!=original_actions[seat]
                     for seat,value in enumerate(chosen))
        if best is None or distance<best:
            best=distance
            witness=chosen
    return best,witness


def cohort(players,start,n,audit=30):
    base=champion(players)
    shield=LastCopyShield(players,base)
    stats=Counter()
    first={}
    cut=PENULTIMATE_ROUND[players]
    for k in range(n):
        seed=start+k
        hands=deal(players,Random(seed))
        bw,bhist=play(hands,base,Random(seed+10_000_000),
                      trace=True,cards_per_turn=1)
        sw,shist=play(hands,shield,Random(seed+10_000_000),
                      trace=True,cards_per_turn=1)
        stats["deals"]+=1
        assert not (bw and not sw)
        if k<audit:
            assert (independent_replay(hands,bhist)>10)==bw
            assert (independent_replay(hands,shist)>10)==sw
        if bhist==shist:continue
        stats["shield_trigger"]+=1
        assert bhist[:cut]==shist[:cut]
        target,original,_=bhist[cut]
        remaining=[list(h) for h in hands]
        spent=Counter()
        for _,moves,_ in bhist[:cut]:
            for seat,value in moves:
                remaining[seat].remove(value)
                spent[value]+=1
        assert all(remaining) and all(len(h)<=2 for h in remaining)
        base_moves=dict(original)
        changed=sum(dict(shist[cut][1])[seat]!=v for seat,v in original)
        stats["shield_changed_"+str(changed)]+=1
        best,plan=minimum_repairs(remaining,target,base_moves)
        if best is None:
            stats["no_omniscient_repair"]+=1
        else:
            stats["minimum_changes_"+str(best)]+=1
            first.setdefault("oracle_repair",(seed,target,best,plan,
                         tuple(tuple(h) for h in remaining)))
            if best==1:
                first.setdefault("single_seat_repair",(seed,target,plan))
            elif best>=2:
                first.setdefault("requires_joint_repair",(seed,target,best,plan))
    print("MINIMUM_JOINT_REPAIRS",players,start,n,
          dict(stats),"first",first,flush=True)
    return stats


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    a=p.parse_args()
    cohort(a.players,a.start,a.count)
