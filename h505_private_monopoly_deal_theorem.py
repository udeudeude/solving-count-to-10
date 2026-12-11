"""H505 exact physical-deal private rank monopolies: original FOUR/FIVE/SIX.

Counts how often all three copies of one named rank are in the same hand,
and how often at least two are together. These are DEAL probabilities
only, not H503 veto frequencies or estimated winning probabilities.
"""
from fractions import Fraction
from itertools import combinations
from math import comb

CAPACITY={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}


def closed_form(players):
    hands=CAPACITY[players]
    denom=comb(30,3)
    full=sum(comb(s,3) for s in hands)
    two_only=sum(comb(s,2)*(30-s) for s in hands)
    return {
        "all_three":Fraction(full,denom),
        "at_least_two":Fraction(full+two_only,denom),
        "expected_monopolized_ranks":Fraction(10*full,denom),
        "expected_collocated_pair_ranks":Fraction(10*(full+two_only),denom),
    }


def independent_exact_enumerator(players):
    hands=CAPACITY[players]
    location=tuple(j for j,s in enumerate(hands) for _ in range(s))
    assert len(location)==30
    full=twoplus=total=0
    for pos in combinations(range(30),3):
        owners=(location[pos[0]],location[pos[1]],location[pos[2]])
        freq=[owners.count(s) for s in range(players)]
        if 3 in freq:full+=1
        if max(freq)>=2:twoplus+=1
        total+=1
    assert total==comb(30,3)
    return {"all_three":Fraction(full,total),
            "at_least_two":Fraction(twoplus,total)}


if __name__=="__main__":
    for n in (4,5,6):
        formula=closed_form(n)
        checked=independent_exact_enumerator(n)
        assert formula["all_three"]==checked["all_three"]
        assert formula["at_least_two"]==checked["at_least_two"]
        print(n,formula)
