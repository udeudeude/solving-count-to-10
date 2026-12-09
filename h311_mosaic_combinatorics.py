"""H311 exact H310 private two-low-rank codebook partition census.

Original STANDARD deck: three 1s, three 2s, ranks 3..10 fill the
remaining slots. Four: 8/8/7/7, Five: six per seat, Six: five per seat.

Two INDEPENDENT integer enumerations: (a) all seat multiplicity vectors
weighted by original physical slot counts; (b) all 4060 rank-one slot
triples, then independently weighted rank-two placements. Every
particular ordered pair of disjoint three-slot sets is equally likely.
No simulations or hidden-hand-dependent live choices.
"""
from collections import defaultdict
from itertools import combinations
from math import comb

SIZES = {4: (8,8,7,7), 5: (6,)*5, 6: (5,)*6}
TOTAL = comb(30,3) * comb(27,3)
EXPECTED = {
    4: {0: 2047808, 1: 6402984, 2: 3424708},
    5: {0: 3380400, 1: 6138100, 2: 2357000},
    6: {0: 4522500, 1: 5691000, 2: 1662000},
}


def compositions(total,n):
    if n==1:
        yield (total,)
    else:
        for first in range(total+1):
            for suffix in compositions(total-first,n-1):
                yield (first,)+suffix


def dense_count(a,b):
    return sum(x>=2 or y>=2 for x,y in zip(a,b))


def by_seat_multiplicity(players):
    """Exact hypergeometric multinomial count (a first proof)."""
    seats=SIZES[players]
    vectors=list(compositions(3,players))
    counts=defaultdict(int)
    for a in vectors:
        for b in vectors:
            weight=1
            for size,x,y in zip(seats,a,b):
                if x+y>size:
                    weight=0
                    break
                weight*=comb(size,x)*comb(size-x,y)
            if weight:
                counts[dense_count(a,b)]+=weight
    assert sum(counts.values())==TOTAL
    return dict(counts)


def by_concrete_rank_one_slots(players):
    """Independent 4060-slot-triple construction, no first proof weights."""
    seats=SIZES[players]
    owner=tuple(s for s,size in enumerate(seats) for _ in range(size))
    b_vectors=list(compositions(3,players))
    counts=defaultdict(int)
    for triple in combinations(range(30),3):
        a=tuple(sum(owner[i]==s for i in triple) for s in range(players))
        for b in b_vectors:
            choices=1
            for capacity,x,y in zip(seats,a,b):
                if capacity-x<y:
                    choices=0
                    break
                choices*=comb(capacity-x,y)
            if choices:
                counts[dense_count(a,b)]+=choices
    assert sum(counts.values())==TOTAL
    return dict(counts)


def verify():
    outcomes={}
    for players in SIZES:
        a=by_seat_multiplicity(players)
        b=by_concrete_rank_one_slots(players)
        assert a==b==EXPECTED[players],(players,a,b)
        total_dense=sum(k*mass for k,mass in a.items())
        outcomes[players]={
            "physical_low_rank_placement_count":TOTAL,
            "concentrated_seats_distribution":a,
            "at_least_one_concentrated_numerator":TOTAL-a[0],
            "expected_concentrated_seats_numerator":total_dense,
            "expected_seats_denominator":TOTAL,
            "expected_dispersed_seats_numerator":players*TOTAL-total_dense,
            "independent_30_slot_check":True}
    return outcomes


if __name__=="__main__":
    import json
    print("H311_EXACT "+json.dumps(verify(),sort_keys=True))
