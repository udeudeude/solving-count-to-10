"""Exhaustive two-round omniscient feasibility check for FIVE/SIX.

Independent of integer programming. Enumerates first-round plays and
finds an exact distinct-seat assignment of the remaining consecutive
targets in round two, giving unused seats obsolete filler cards.
Never consult this oracle during legal play.
"""
from collections import Counter
from itertools import product
from random import Random
from game import deal


def replay_two_round(rows):
    target=1
    for row in rows:
        counts=Counter(v for _,v in row)
        while target<=10 and counts[target]==1:
            target+=1
    return target>10


def complete_second(remaining,target):
    count=len(remaining)
    needed=tuple(range(target,11))
    if not needed or len(needed)>count:
        return None
    holders={v:[p for p,h in enumerate(remaining) if v in h] for v in needed}
    if any(not ps for ps in holders.values()):
        return None
    filler={p:next((v for v in sorted(remaining[p]) if v<target),None)
            for p in range(count)}
    ordered=sorted(needed,key=lambda v:len(holders[v]))
    chosen=[None]*count
    def dfs(i):
        if i==len(ordered):
            if any(chosen[p] is None and filler[p] is None for p in range(count)):
                return None
            return tuple((p,chosen[p] if chosen[p] is not None else filler[p])
                         for p in range(count))
        v=ordered[i]
        for p in holders[v]:
            if chosen[p] is None:
                chosen[p]=v
                answer=dfs(i+1)
                if answer is not None:
                    return answer
                chosen[p]=None
        return None
    return dfs(0)


def exhaustive_two_round(hands):
    n=len(hands)
    if n not in (5,6) or any(len(h)<2 for h in hands):
        raise ValueError("requires five/six with two active rounds")
    choices=[tuple(sorted(set(hand))) for hand in hands]
    checked=candidates=0
    for first in product(*choices):
        checked+=1
        target=1
        counts=Counter(first)
        while target<=10 and counts[target]==1:
            target+=1
        if target<=10-n:
            continue
        candidates+=1
        remaining=[]
        for p,v in enumerate(first):
            h=list(hands[p])
            h.remove(v)
            remaining.append(h)
        second=complete_second(remaining,target)
        if second is not None:
            witness=(tuple(enumerate(first)),second)
            assert replay_two_round(witness)
            return True,witness,checked,candidates
    return False,None,checked,candidates


def cohort(players,start,count):
    yes=rows=candidates=0
    failed_no_eligible=failed_second_match=0
    examples={}
    for seed in range(start,start+count):
        ok,witness,number,candidate=exhaustive_two_round(
            deal(players,Random(seed)))
        yes+=ok
        rows+=number
        candidates+=candidate
        examples.setdefault(ok,seed)
        if not ok:
            if candidate == 0:
                failed_no_eligible += 1
                examples.setdefault("no_first", seed)
            else:
                failed_second_match += 1
                examples.setdefault("no_second", seed)
    print("TWO_ROUND_ORACLE",players,"start",start,"deals",count,
          "possible",yes,"impossible",count-yes,"first",examples,
          "first_rounds_explored",rows,
          "candidate_first_rounds",candidates,
          "fail_no_qualifying_first",failed_no_eligible,
          "fail_after_qualifying_first",failed_second_match,flush=True)
    return yes


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    args=parser.parse_args()
    cohort(args.players,args.start,args.count)
