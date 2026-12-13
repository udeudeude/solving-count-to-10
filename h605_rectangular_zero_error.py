"""H605: exact post-hoc safe rectangle cover in FOUR/FIVE/SIX original STANDARD.
Only the retrospective oracle sees all hands; not a legal player policy.
Registered before outcome in H605_FROZEN_RECTANGLE_COVER.md.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from itertools import product
from math import prod
from random import Random

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay

KEY={4:"four",5:"five",6:"six"}
CAP={4:7,5:6,6:5}
EXPECTED={4:(12,296,93),5:(15,400,67),6:(30,1144,186)}


def advance(target,row):
    c=Counter(row)
    while target<=10 and c[target]==1:
        target+=1
    return target


def remove(hands,row):
    h=[list(x) for x in hands]
    for s,v in enumerate(row):
        assert v in h[s]
        h[s].remove(v)
    return tuple(tuple(x) for x in h)


def components(w):
    pending=set(map(tuple,w))
    result=0
    while pending:
        result+=1
        stack=[pending.pop()]
        while stack:
            a=stack.pop()
            for b in list(pending):
                if sum(x!=y for x,y in zip(a,b))==1:
                    pending.remove(b)
                    stack.append(b)
    return result


def all_safe_boxes(options,winners):
    options=tuple(tuple(sorted(set(x))) for x in options)
    good=tuple(sorted(set(map(tuple,winners))))
    assert good and set(good)<=set(product(*options))
    index={row:i for i,row in enumerate(good)}
    subset_options=[[
        tuple(vals[i] for i in range(len(vals)) if mask&(1<<i))
        for mask in range(1,1<<len(vals))
    ] for vals in options]
    rectangles={}
    for box in product(*subset_options):
        rows=tuple(product(*box))
        if all(row in index for row in rows):
            mask=sum(1<<index[row] for row in rows)
            rectangles[mask]=box
    assert rectangles
    return good,rectangles


def minimal_cover(options,winners):
    good,all_boxes=all_safe_boxes(options,winners)
    maximal=[]
    for mask,box in sorted(all_boxes.items(),
                           key=lambda t:(-t[0].bit_count(),t[0])):
        if not any(mask & large==mask for large,_ in maximal):
            maximal.append((mask,box))
    full=(1<<len(good))-1
    membership=[tuple(i for i,(mask,_b) in enumerate(maximal)
                      if mask&(1<<j)) for j in range(len(good))]
    assert all(membership)
    @lru_cache(None)
    def exact(missing):
        if missing==0:
            return ()
        active=[j for j in range(len(good)) if missing&(1<<j)]
        pivot=min(active,key=lambda j:(len(membership[j]),j))
        candidate=sorted(membership[pivot],
            key=lambda i:(-(maximal[i][0]&missing).bit_count(),i))
        best=None
        for i in candidate:
            proposal=(i,)+exact(missing&~maximal[i][0])
            if best is None or len(proposal)<len(best):
                best=proposal
            if len(best)==1:
                break
        assert best is not None
        return best
    chosen=exact(full)
    assert len(chosen)>=1
    mask=0
    boxes=[]
    for i in chosen:
        mask|=maximal[i][0]
        boxes.append(maximal[i][1])
    assert mask==full
    assert all(set(product(*box))<=set(good) for box in boxes)
    return dict(k=len(boxes),bits=(len(boxes)-1).bit_length(),
                all_rectangles=len(all_boxes),maximal_rectangles=len(maximal),
                winning_rows=len(good),search_states=exact.cache_info().currsize,
                witness_boxes=[[list(vals) for vals in box] for box in boxes])


def original_winners(players,case):
    seed=case["seed"]
    hands=deal(players,Random(seed))
    sizes=(8,8,7,7) if players==4 else (30//players,)*players
    assert tuple(map(len,hands))==sizes
    assert Counter(v for h in hands for v in h)==Counter({v:3 for v in range(1,11)})
    won,history=play(hands,champion_standard(players),
                     Random(seed+10_000_000),trace=True,cards_per_turn=1)
    assert not won and len(history)==CAP[players]
    assert independent_replay(hands,history)<=10
    target=1
    for before,moves,after in history:
        assert tuple(s for s,v in moves)==tuple(range(players))
        assert before==target
        target=advance(target,[v for s,v in moves])
        assert target==after
    remain=tuple(tuple(h) for h in hands)
    for before,moves,after in history[:-2]:
        remain=remove(remain,[v for s,v in moves])
    target=history[-2][0]
    assert target==case["first_target"]
    assert [v for s,v in history[-2][1]]==case["champion_penultimate"]
    options=tuple(tuple(sorted(set(h))) for h in remain)
    assert prod(map(len,options))==case["legal_joint_rows"]
    good=[]
    first=None
    for pen in product(*options):
        mid=advance(target,pen)
        if mid==11:
            last=()
        else:
            left=remove(remain,pen)
            last=next((row for row in product(
                *(tuple(sorted(set(hand))) for hand in left))
                if advance(mid,row)==11),None)
        if last is not None:
            good.append(pen)
            if first is None:
                first=(pen,last,mid)
    assert len(good)==case["winning_joint_rows"] and first is not None
    pen,last,mid=first
    witness=list(history[:-2])+[(target,tuple(enumerate(pen)),mid)]
    if last:
        witness.append((mid,tuple(enumerate(last)),advance(mid,last)))
    assert independent_replay(hands,tuple(witness))>10
    return options,good


def original_case(players,case,previous):
    options,good=original_winners(players,case)
    c=components(good)
    assert case["seed"]==previous["seed"]
    assert c==previous["good_components"] and len(good)==previous["good_rows"]
    result=minimal_cover(options,good)
    assert c<=result["k"]<=len(good)
    return dict(players=players,seed=case["seed"],components=c,
                exceeds_component_bound=result["k"]>c,
                rank_silent=case["rank_silent"],
                original_total_rows=case["legal_joint_rows"],**result)


def study(players):
    with open("H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json") as f:
        previous=json.load(f)
    with open("H602_CAPTURED_VERIFIED_WINNING_BASIN_TOPOLOGY.json") as f:
        topology=json.load(f)
    cases=previous["results"][KEY[players]]["cases"]
    prior=topology["variants"][str(players)]["all_cases"]
    by_seed={x["seed"]:x for x in prior}
    assert len(cases)==len(prior)==EXPECTED[players][0]
    data=[original_case(players,case,by_seed[case["seed"]]) for case in cases]
    assert (len(data),sum(x["original_total_rows"] for x in data),
            sum(x["winning_rows"] for x in data))==EXPECTED[players]
    histogram=Counter(x["k"] for x in data)
    gap=[x for x in data if x["exceeds_component_bound"]]
    report=dict(players=players,cases=len(data),
        original_rows=sum(x["original_total_rows"] for x in data),
        winning_rows=sum(x["winning_rows"] for x in data),
        sum_components=sum(x["components"] for x in data),
        sum_minimum_modes=sum(x["k"] for x in data),
        minimum_mode_histogram=dict(sorted(histogram.items())),
        gap_cases=len(gap),
        single_mode_cases=sum(x["k"]==1 for x in data),
        at_least_two_bit_cases=sum(x["bits"]>=2 for x in data),
        gap_examples=gap[:8],
        maximal_mode_examples=sorted(data,key=lambda x:(-x["k"],x["seed"]))[:8],
        all_cases=data)
    print("H605_COMPLETE "+json.dumps(report,sort_keys=True),flush=True)
    return report


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,required=True,choices=(4,5,6))
    study(parser.parse_args().players)
