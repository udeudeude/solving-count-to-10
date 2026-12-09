"""H349: universal feasibility obstruction for private-multiplicity rank safety.

For an original K-card hand, a card of protected rank v is 'certified safe'
when privately duplicated or its singleton seat is on public list N_v.
Unprotected ranks are always legal fallbacks. Every protected rank has at most
two public singleton nominees, preventing a first-row triple collision.

To guarantee legal play for EVERY original private hand, each seat i must be
authorized for at least max(0,R-K_i+1) of R protected distinct ranks. If
rank1 has t nominees and all other R-1 ranks at most two, the total public
nominee budget is at most t+2(R-1). This yields exact obstruction thresholds
for the 4/5/6 physical initial-hand capacities. It is a structural NECESSARY
condition, NOT a completed-game optimality theorem or sufficient condition.
"""
import json
from collections import Counter
from itertools import combinations_with_replacement

CAPS={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
# Existing H316 charts, copied literally as local independent witnesses.
FOUR=(
    (0,), (0,1), (0,2), (0,3), (1,2),
    (1,3), (2,3), (1,2), (2,3), (1,3)
)
FIVE=(
    (0,), (0,1), (1,2), (2,3), (3,4),
    (4,0), (1,3), (2,4)
)
SIX_TWO=(
    (0,3), (1,4), (2,5), (3,0), (4,1), (5,2)
)
SIX_ONE=(
    (0,), (1,4), (2,5), (3,0), (4,1)
)
CHARTS={
    "FOUR_all_ten":(4,FOUR),
    "FIVE_eight":(5,FIVE),
    "SIX_six_two_rank1_nominees":(6,SIX_TWO),
    "SIX_five_one_rank1_nominee":(6,SIX_ONE),
}


def required_permissions(sizes,ranks):
    if ranks not in range(1,11):
        raise ValueError("one to ten protected ranks")
    return tuple(max(0,ranks-size+1) for size in sizes)


def capacity_obstruction(players,ranks,rank1_nominees=1):
    if players not in CAPS or not 1<=rank1_nominees<=2:
        raise ValueError("original count and one/two rank1 nominees")
    required=sum(required_permissions(CAPS[players],ranks))
    available=rank1_nominees+2*(ranks-1)
    return {"players":players,"protected_ranks":ranks,
            "rank1_nominees":rank1_nominees,
            "min_required_incidence":required,
            "max_available_incidence":available,
            "impossible_if_positive":required>available}


def safe_cards(hand,seat,chart):
    return tuple(v for v in sorted(set(hand)) if
                 v>len(chart) or hand.count(v)>=2 or seat in chart[v-1])


def witness_failure(players,chart):
    """Find a concrete valid private hand missing all certified actions."""
    caps=CAPS[players]
    R=len(chart)
    for seat,k in enumerate(caps):
        forbidden=tuple(v for v in range(1,R+1) if seat not in chart[v-1])
        if len(forbidden)>=k:
            hand=forbidden[:k]
            assert len(set(hand))==k
            assert not safe_cards(hand,seat,chart)
            return seat,hand
    return None


def audit_chart(players,chart):
    sizes=CAPS[players]
    if not chart or any(len(noms)<1 or len(noms)>2 or
                        len(noms)!=len(set(noms)) or
                        any(seat not in range(players) for seat in noms)
                        for noms in chart):
        raise ValueError("invalid certificate list")
    first=len(chart[0])
    assert first in (1,2)
    owned=tuple(sum(seat in nom for nom in chart) for seat in range(players))
    needed=required_permissions(sizes,len(chart))
    assert all(x>=y for x,y in zip(owned,needed)), (owned,needed)
    assert witness_failure(players,chart) is None
    tested=0
    for seat,size in enumerate(sizes):
        for hand in combinations_with_replacement(range(1,11),size):
            if any(hand.count(v)>3 for v in set(hand)):
                continue
            assert safe_cards(hand,seat,chart),(players,seat,hand)
            tested+=1
    return {"players":players,"ranks_protected":len(chart),
            "rank1_singleton_nominees":len(chart[0]),
            "authorized_rank_counts_per_seat":owned,
            "minimum_authorized_counts_per_seat":needed,
            "original_private_hand_types_exhaustively_covered":tested,
            "all_physical_hands_certified":True}


def run():
    results={}
    for n in CAPS:
        feasible_by_bound=[r for r in range(1,11)
                           if not capacity_obstruction(n,r,1)["impossible_if_positive"]]
        results["one_nominee_bound_"+str(n)]=max(feasible_by_bound)
    for label,(n,chart) in CHARTS.items():
        results[label]=audit_chart(n,chart)
    assert [results["one_nominee_bound_"+str(n)] for n in (4,5,6)]==[10,8,5]
    assert results["FIVE_eight"]["authorized_rank_counts_per_seat"]==(3,)*5
    assert results["SIX_six_two_rank1_nominees"]["authorized_rank_counts_per_seat"]==(2,)*6
    assert results["SIX_five_one_rank1_nominee"]["all_physical_hands_certified"]
    print("H349_EXACT "+json.dumps(results,sort_keys=True),flush=True)
    return results


if __name__=="__main__":
    run()
