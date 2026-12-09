"""H321: exact local-private-hand rank-one equivalence of champion and H316 chart.

An exhaustive, all-legal-original-hand proof check for STANDARD FOUR/FIVE,
plus a separate generating-function count of rank-one claim cases.
It proves only the first-round rank-one claim set; not full opening equality.
"""
import json
from collections import Counter
from functools import lru_cache
from random import Random
from h316_protected_rank_charters import HAND_SIZES
from h318_five_rank_firewall import H318Opening
from h319_four_rank_firewall import H319Opening
from standard_champions import champion_standard


def private_multisets(cards, rank=1, prefix=()):
    """Enumerate every rank multiset with <=3 copies of each rank."""
    if rank == 11:
        if cards == 0:
            yield prefix
        return
    for copies in range(min(cards,3)+1):
        yield from private_multisets(cards-copies,rank+1,prefix+(copies,))


@lru_cache(None)
def coefficient(power, size):
    """Independent polynomial coefficient of (1+x+x^2+x^3)^power."""
    if size < 0 or size > 3*power:
        return 0
    if power == 0:
        return int(size == 0)
    return sum(coefficient(power-1,size-k) for k in range(4))


def expected_claim_types(size, is_nominated):
    if is_nominated:
        return sum(coefficient(9,size-k) for k in (1,2,3))
    return sum(coefficient(9,size-k) for k in (2,3))


def exhaustive(players):
    if players not in (4,5):
        raise ValueError("H321 EXACT FOUR/FIVE only")
    charter={4:H319Opening, 5:H318Opening}[players]
    champion=champion_standard(players)
    tally=Counter()
    rows=[]
    for seat,size in enumerate(HAND_SIZES[players]):
        count=claim=zero=0
        for vector in private_multisets(size):
            hand=tuple(v for v,c in enumerate(vector,1) for _ in range(c))
            expected=vector[0]>=2 or (vector[0]==1 and seat==0)
            old=champion(hand,1,(),seat,Random(0))
            new_low=charter("low")(hand,1,(),seat,Random(0))
            new_dup=charter("duplicate_cyclic")(hand,1,(),seat,Random(0))
            if old not in hand or new_low not in hand or new_dup not in hand:
                raise AssertionError(("nonphysical policy action",players,seat,hand))
            if ((old==1)!=(expected)) or ((new_low==1)!=(expected)) or ((new_dup==1)!=(expected)):
                raise AssertionError(("rank1 equivalence counterexample",players,seat,hand,old,new_low,new_dup,expected))
            count+=1
            claim+=expected
            zero+=not vector[0]
        exp_count=coefficient(10,size)
        exp_claim=expected_claim_types(size,seat==0)
        if (count,claim)!=(exp_count,exp_claim):
            raise AssertionError(("independent polynomial disagreement",players,seat,count,claim,exp_count,exp_claim))
        rows.append({"seat":seat,"hand_size":size,
                     "legal_private_types":count,
                     "rank1_claim_types":claim,
                     "rank1_omit_types":count-claim,
                     "no_rank1_types":zero})
        tally["private_types"]+=count
        tally["rank1_claim_types"]+=claim
    return {"players":players,"all_legal_private_types_checked":tally["private_types"],
            "formula":"claim rank 1 iff own rank1 count >=2 OR (seat0 AND own rank1 count ==1)",
            "row_counts":rows, "independent_generating_function_agrees":True,
            "whole_game_claim":False}


def main():
    outcomes=[exhaustive(players) for players in (4,5)]
    print("H321_EXACT "+json.dumps(outcomes,sort_keys=True),flush=True)


if __name__ == "__main__":
    main()
