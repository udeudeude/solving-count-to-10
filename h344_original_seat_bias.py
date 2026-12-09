"""H344: exact physical-deck claimant probability with an unequal hand.

This is an UNCONDITIONAL before-first-reveal theorem, not a policy-conditioned
post-first-round result and NOT a complete-game victory probability.
All 4060 equally possible rank-triple placements among 30 physical slots
are exhaustively checked independently of the hypergeometric closed form.
"""
from itertools import combinations
from math import comb
from fractions import Fraction
import json

CAPS={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}


def closed_form(players,seat):
    sizes=CAPS[players]
    h=sizes[seat]
    numerator=comb(30,3)-comb(30-h,3)+sum(
        comb(cap,3) for p,cap in enumerate(sizes) if p!=seat)
    return Fraction(numerator,comb(30,3))


def independent_physical_slots(players):
    sizes=CAPS[players]
    slot_seat=tuple(seat for seat,cap in enumerate(sizes)
                    for _ in range(cap))
    assert len(slot_seat)==30
    successes=[0]*players
    total=0
    for slots in combinations(range(30),3):
        total+=1
        owners={slot_seat[s] for s in slots}
        for nominee in range(players):
            if nominee in owners or len(owners)==1:
                successes[nominee]+=1
    assert total==4060
    result=tuple(Fraction(v,total) for v in successes)
    assert result==tuple(closed_form(players,s)
                         for s in range(players))
    return result


def run():
    summary={}
    for players in CAPS:
        results=independent_physical_slots(players)
        summary[players]={
            "hand_sizes":CAPS[players],
            "success_numerators":tuple(x.numerator for x in results),
            "success_denominators":tuple(x.denominator for x in results),
            "success_percents":tuple(round(100*float(x),6) for x in results),
        }
    assert closed_form(4,0)-closed_form(4,2)==Fraction(210,4060)
    assert closed_form(5,0)==Fraction(2116,4060)
    assert closed_form(6,0)==Fraction(1810,4060)
    print("H344_EXACT",json.dumps(summary,sort_keys=True),flush=True)
    return summary


if __name__=="__main__":
    run()
