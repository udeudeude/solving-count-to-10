"""H324: EXACT uniform-residual two-copy target ownership geometry.

This is a prior/null, not the policy-conditioned posterior after public plays.
Compares explicit combinatorial formula against an unrelated all-pairs
enumeration of seat-labelled physical slots for FOUR/FIVE/SIX STANDARD.
"""
from math import comb

AFTER_ONE={4:(7,7,6,6),5:(5,)*5,6:(4,)*6}
AFTER_TWO={4:(6,6,5,5),5:(4,)*5,6:(3,)*6}

def formula(sizes, nominated):
    """(no claimant, exactly one claimant, fatal collision, denominator).

    Uniformly choose TWO distinct slots for the two surviving copies of
    a still-needed target rank, CONDITIONALLY ONLY on their number.
    Nominated seats play the target if they have it; others abstain.
    """
    if len(sizes) not in (4,5,6): raise ValueError("STANDARD only")
    if not nominated or len(set(nominated))!=len(nominated):
        raise ValueError("nonempty distinct nominee seats required")
    if not all(0<=s<len(sizes) for s in nominated):
        raise ValueError("out of range nominee")
    total=sum(sizes)
    denom=comb(total,2)
    shown=[sizes[s] for s in nominated]
    designated=sum(shown)
    no=comb(total-designated,2)
    one=designated*(total-designated)+sum(comb(s,2) for s in shown)
    two=sum(a*b for i,a in enumerate(shown) for b in shown[i+1:])
    assert no+one+two==denom
    return no,one,two,denom

def independent_slots(sizes, nominated):
    seats=[seat for seat,count in enumerate(sizes) for _ in range(count)]
    nominated=set(nominated)
    found=[0,0,0]
    for a in range(len(seats)):
        for b in range(a+1,len(seats)):
            count=len({seat for seat in (seats[a],seats[b])
                       if seat in nominated})
            found[count]+=1
    return (*found,sum(found))

def verify():
    result={}
    for stage,sizes_by_count in (("after_one",AFTER_ONE),
                                 ("after_two",AFTER_TWO)):
        for players,sizes in sizes_by_count.items():
            rows={}
            for nominees in range(1,players+1):
                nominated=tuple(range(nominees))
                exact=formula(sizes,nominated)
                independent=independent_slots(sizes,nominated)
                assert exact==independent,(stage,players,nominees,exact,independent)
                rows[nominees]={"no":exact[0],"unique":exact[1],
                                "collision":exact[2],"denominator":exact[3]}
            result[(stage,players)]=rows
    # Frozen independent precomputed checks.
    assert result[("after_one",4)][1]=={
        "no":171,"unique":154,"collision":0,"denominator":325}
    assert result[("after_one",4)][2]=={
        "no":66,"unique":210,"collision":49,"denominator":325}
    assert result[("after_one",5)][3]=={
        "no":45,"unique":180,"collision":75,"denominator":300}
    assert result[("after_one",6)][1]=={
        "no":190,"unique":86,"collision":0,"denominator":276}
    assert result[("after_one",6)][3]=={
        "no":66,"unique":162,"collision":48,"denominator":276}
    assert result[("after_two",6)][1]=={
        "no":105,"unique":48,"collision":0,"denominator":153}
    return result

if __name__=="__main__":
    for (stage,players),rows in verify().items():
        print("H324_VERIFIED",stage,players,rows,flush=True)
