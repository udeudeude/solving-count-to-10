"""H480 standalone exhaustive rank10 ownership check of actual H479 response.

Not a simulation of the original deal; this is an ALL-ALLOCATIONS proof
of the *conditional* penultimate target10 theorem for 5/6 STANDARD.
"""
from itertools import product
from collections import Counter
from random import Random

from h479_private_ten_beacon import H479PrivateTenBeacon, START, decode


def synthetic_certificate(n):
    """Public attributed rows giving a certified positive signal from seat0."""
    start=START[n]
    def row(before,sender_rank):
        played=tuple((j,sender_rank if j==0 else 1) for j in range(n))
        return (before,played,before)
    return tuple([row(10,1)]*start+[row(10,1),row(10,2)])


def score_response_and_forced(n, hands, public):
    t=10
    assert decode(public,n) is True
    policy=H479PrivateTenBeacon(n,baseline=lambda h,*args: min(h))
    chosen=tuple(policy(tuple(h),t,public,j,Random(0))
                 for j,h in enumerate(hands))
    assert all(value in h for value,h in zip(chosen,hands))
    counts=Counter(chosen)
    if counts[10]==1:
        return True, chosen, None
    if n==4:
        return False, chosen, None
    remainder=[list(h) for h in hands]
    for j,v in enumerate(chosen):
        remainder[j].remove(v)
    assert all(len(h)==1 for h in remainder)
    forced=tuple(h[0] for h in remainder)
    return Counter(forced)[10]==1, chosen, forced


def exhaustive_five_six(n):
    assert n in (5,6)
    public=synthetic_certificate(n)
    tested=0
    immediate=0
    forced=0
    for tens in product(range(3),repeat=n):
        if not(1<=tens[0]<=2) or sum(tens)>3:
            continue
        hands=tuple(tuple([10]*copies + [1]*(2-copies))
                    for copies in tens)
        success,played,last=score_response_and_forced(n,hands,public)
        assert success,(n,tens,played,last)
        tested+=1
        if Counter(played)[10]==1:
            immediate+=1
        else:
            forced+=1
            assert sum(tens)==3
            assert tens[0]==1 and any(tens[j]==2 for j in range(1,n))
            assert Counter(last)[10]==1
    assert tested>0 and immediate>0 and forced>0
    return {"players":n,"tested_allocation_classes":tested,
            "immediate_success_classes":immediate,
            "forced_final_success_classes":forced}


def four_counterexample():
    public=synthetic_certificate(4)
    hands=((10,1),(1,1),(10,),(1,))
    success,actions,_=score_response_and_forced(4,hands,public)
    assert not success and Counter(actions)[10]==2
    return {"players":4,"hands":hands,"response":actions,
            "immediate_victory":success}


if __name__=="__main__":
    for n in (5,6):
        print("H480_EXHAUSTIVE_PASS",exhaustive_five_six(n),flush=True)
    print("H480_FOUR_SHARP_FAILURE",four_counterexample(),flush=True)
