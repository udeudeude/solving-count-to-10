"""Independent public-target stratum audit of successor-prefetch first actions.

A physical auditor determines whether a revealed target+1 differs from the
same player's ordinary choice; the policy never accesses this auditor.
Separates stratum c=0,1,2 publicly spent target copies and already impossible
c=3. Tests exact hit-or-extinction and paired outcomes on frozen seeds.
"""
from collections import Counter,defaultdict
from random import Random
from game import deal,play
from prefetch_aware_standard import candidate,reference,paired
from final_round_reservation import independent_replay


def first_forced_prefetch(hands, transcript, policy):
    remain=[list(hand) for hand in hands]
    for round_no,(target,moves,after) in enumerate(transcript):
        past=transcript[:round_no]
        shown=Counter(v for _, row, _ in past for _,v in row)
        for p,v in moves:
            if (v == target+1 and shown[v] == 2 and target not in remain[p]
                    and policy.base(tuple(remain[p]),target,past,p,Random(0)) != v):
                n_target=sum(value == target for _,value in moves)
                was_unique=(n_target == 1)
                # The public singleton successor is physically unique,
                # so advancement through both values iff target is unique.
                assert (after >= target+2) == was_unique, (
                    target,round_no,moves,after)
                return shown[target],was_unique,round_no,target
        for p,v in moves:
            remain[p].remove(v)
    return None


def cohort(players,start,count,audit=80):
    if players not in (4,5,6):
        raise ValueError("STANDARD only")
    champion=reference(players)
    challenger=candidate(players)
    strata=defaultdict(lambda:Counter())
    results_old,results_new=bytearray(count),bytearray(count)
    first={}
    for k in range(count):
        seed=start+k
        hands=deal(players,Random(seed))
        old=play(hands,champion,Random(seed+10_000_000),
                 cards_per_turn=1)
        new,trace=play(hands,challenger,Random(seed+10_000_000),
                       cards_per_turn=1,trace=True)
        results_old[k],results_new[k]=old,new
        if old!=new:
            first.setdefault("rescue" if new else "regression",seed)
        if k<audit:
            assert (independent_replay(hands,trace)>10)==new
        event=first_forced_prefetch(hands,trace,challenger)
        if event is not None:
            c,hit,r,t=event
            row=strata[c]
            row["events"]+=1
            row["hit" if hit else "miss"]+=1
            row["challenger_wins"]+=int(new)
            row["old_wins"]+=int(old)
            if c<=2 and not hit:
                assert not new,("last successor destroyed",players,seed,r,t)
            if not hit:
                first.setdefault(("miss",c),seed)
            if hit:
                first.setdefault(("hit",c),seed)
    print("PREFETCH_TARGET_STRATA",players,start,count,
          "ref",sum(results_old),"prefetch",sum(results_new),
          "paired",paired(results_new,results_old),flush=True)
    for c in range(4):
        print("TARGET_STRATUM",players,c,dict(strata[c]),
              "hit_seed",first.get(("hit",c)),
              "miss_seed",first.get(("miss",c)),flush=True)
    print("WITNESSES",first,flush=True)
    return strata


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    a=p.parse_args()
    cohort(a.players,a.start,a.count)
