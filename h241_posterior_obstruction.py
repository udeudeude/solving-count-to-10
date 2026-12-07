"""H241: exact initial-deal posterior at H240's indistinguishable STANDARD cut.

OFFLINE analytical audit, not a playable strategy or population win rate.
Own hand and attributable history form the information set. Opponent residual
hands are SUMMED OVER, never supplied to an acting policy. The other-seat
script is public and fixed before dealing, and all prefix plays are verified.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial, prod
from fractions import Fraction

PREFIX = {
    4: ((1,2,3,4),(5,6,7,8),(9,9,10,1),(8,2,3,4),(4,5,5,6),(6,7,7,8)),
    5: ((1,2,3,4,5),(6,7,8,9,9),(10,1,2,3,4),(5,6,7,8,8)),
    6: ((1,2,3,4,5,6),(7,8,9,9,10,1),(2,3,4,5,6,7)),
}
SIZES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}


def advance(target, played):
    multiplicities=Counter(played)
    while target <= 10 and multiplicities[target] == 1:
        target += 1
    return target


def counterfactual(actor_card, residual):
    """Reimplement preagreed H240 other-seat choices and forced final turn."""
    if residual[0] != (9,10) or actor_card not in (9,10):
        raise ValueError("fixed actor's private final hand")
    picks=(actor_card,)+tuple(max(h) if seat == 2 else min(h)
                                    for seat,h in enumerate(residual) if seat)
    after=advance(9,picks)
    if after > 10:
        return True
    leftovers=[]
    for hand,card in zip(residual,picks):
        remain=list(hand);remain.remove(card)
        leftovers.extend(remain)
    return advance(after,leftovers)>10


def original_weight(prefix,residual):
    """Uniform original physical 30-card initial deals, integer rescaling."""
    divisor=1
    for seat, hand in enumerate(residual):
        initial=Counter(round_values[seat] for round_values in prefix)+Counter(hand)
        divisor*=prod(factorial(n) for n in initial.values())
    if 6**10 % divisor:
        raise AssertionError("nonintegral original-deal weight")
    return 6**10//divisor


def conditioned_worlds(players):
    """Enumerate all original physical worlds sharing full actor hand/public prefix."""
    if players not in SIZES:
        raise ValueError("only FOUR/FIVE/SIX STANDARD")
    prefix=PREFIX[players]
    spent=Counter(v for row in prefix for v in row)
    counts=tuple(3-spent[v]-(int(v==9)+int(v==10)) for v in range(1,11))
    if min(counts)<0 or sum(counts)!=sum(SIZES[players][1:])-(players-1)*len(prefix):
        raise AssertionError("physical card accounting")
    sizes=tuple(s-len(prefix) for s in SIZES[players])
    assert sizes[0]==2 and all(s in (1,2) for s in sizes[1:])
    @lru_cache(None)
    def options(left,n):
        return tuple(h for h in combinations_with_replacement(range(1,11),n)
                     if all(Counter(h)[v]<=left[v-1] for v in set(h)))
    def recurse(seat,left,hands):
        if seat==players:
            assert not any(left)
            yield ((9,10),)+hands
            return
        for hand in options(left,sizes[seat]):
            new=list(left)
            for card in hand:new[card-1]-=1
            yield from recurse(seat+1,tuple(new),hands+(hand,))
    return recurse(1,counts,())


def exact_conditional(players):
    prefix=PREFIX[players]
    target=1
    for row in prefix:
        target=advance(target,row)
    assert target==9, (players,target)
    tallies=Counter(); weighted=Counter(); examples={}
    for residual in conditioned_worlds(players):
        full=[tuple(row[s] for row in prefix)+residual[s] for s in range(players)]
        assert tuple(map(len,full))==SIZES[players]
        assert Counter(v for h in full for v in h)==Counter({v:3 for v in range(1,11)})
        # H240 preagreed public script chooses each specified value whenever
        # still privately held. The prefix is thus exactly physically reachable.
        for r,row in enumerate(prefix):
            for s,v in enumerate(row):
                assert v in full[s][r:]
        result=(int(counterfactual(9,residual)),int(counterfactual(10,residual)))
        # In this deliberately special information set, the other remaining
        # 10 is either played NOW (seat 2's maximum, or FOUR's singleton)
        # or saved for LAST (other seats' minimum). The correct actor action
        # is exactly the opposite scheduling choice.
        other_ten=next(s for s in range(1,players) if 10 in residual[s])
        ten_now=(other_ten==2 or (players==4 and other_ten==3))
        assert result == ((1,0) if ten_now else (0,1))
        weight=original_weight(prefix,residual)
        tallies[result]+=1
        weighted[result]+=weight
        examples.setdefault(result,residual)
    total=sum(weighted.values())
    assert total>0 and sum(tallies.values())>0
    win9=weighted[(1,0)]+weighted[(1,1)]
    win10=weighted[(0,1)]+weighted[(1,1)]
    oracle=total-weighted[(0,0)]
    best=max(win9,win10)
    # Exact *unconditional* rarity of this selected public prefix and
    # actor's entire original hand under H240's fixed scripted policy.
    # For a rank-world, the number of uniformly shuffled labeled decks is
    # weight * product(factorial(original_hand_size[seat])).
    selection_probability=Fraction(
        total*prod(factorial(sz) for sz in SIZES[players]),factorial(30))
    out=dict(players=players,worlds=sum(tallies.values()),mass=total,
             types={str(key):dict(rank_worlds=tallies[key],mass=weighted[key])
                    for key in ((0,0),(1,0),(0,1),(1,1))},
             win9=win9,win10=win10,best=best,oracle=oracle,
             Bayes_action=9 if win9>=win10 else 10,
             Bayes_rate=best/total,oracle_rate=oracle/total,
             selection_probability=str(selection_probability),
             selection_probability_decimal=float(selection_probability),
             perfect_information_gain=(oracle-best)/total,
             examples={str(k):v for k,v in examples.items()})
    return out


if __name__=='__main__':
    import json
    for n in (4,5,6):
        print(json.dumps(exact_conditional(n)),flush=True)
