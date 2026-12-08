"""H282 exact original first-round geometry and no-discussion information bound.

One-card STANDARD FOUR/FIVE/SIX. Retrospective certificates are NOT live policies.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial

SIZES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}


def first_round_12_possible(hands):
    """Brute force choices counting precisely one 1 and precisely one 2."""
    for moves in product(*(tuple(sorted(set(h))) for h in hands)):
        counts=Counter(moves)
        if counts[1]==counts[2]==1:
            return moves
    return None


def pair_count_profiles(players):
    """All rank-1/rank-2 seat occupancies, exact physical-slot weights."""
    sizes=SIZES[players]
    def vectors(n, left):
        if n==1:
            yield (left,)
        else:
            for i in range(left+1):
                for rest in vectors(n-1,left-i):
                    yield (i,)+rest
    total=bad=profiles=0
    for ones in vectors(players,3):
        for twos in vectors(players,3):
            if any(x+y>size for x,y,size in zip(ones,twos,sizes)):
                continue
            profiles+=1
            weight=1
            for size,x,y in zip(sizes,ones,twos):
                weight*=factorial(size)//(factorial(x)*factorial(y)*factorial(size-x-y))
            total+=weight
            hands=[[1]*x+[2]*y+[0]*(size-x-y) for size,x,y in zip(sizes,ones,twos)]
            feasible=first_round_12_possible(hands) is not None
            concentrated=any(x+y==6 for x,y in zip(ones,twos))
            assert feasible != concentrated,(players,ones,twos)
            if not feasible:
                bad+=weight
    assert total==comb(30,3)*comb(27,3)
    assert bad==sum(comb(size,6) for size in sizes if size>=6)*comb(6,3)
    return dict(players=players,distinct_rank_occupancy_profiles=profiles,
                all_colored_slot_placements=total,
                unfeasible_colored_slot_placements=bad,
                unfeasible_probability=bad/total)


def no_communication_family(players):
    """C(n,3) original deals. Each seat's own hand when holding 1 is fixed."""
    sizes=SIZES[players]
    deck=[v for v in range(2,11) for _ in range(3)]
    fixed=[]
    for size in sizes:
        fixed.append(tuple(deck[:size-1]))
        deck=deck[size-1:]
    assert len(deck)==players-3
    worlds=[]
    for holders in combinations(range(players),3):
        spare=iter(deck)
        hands=tuple(fixed[s]+((1,) if s in holders else (next(spare),))
                    for s in range(players))
        assert Counter(v for h in hands for v in h)==Counter({v:3 for v in range(1,11)})
        worlds.append((holders,hands))
    return worlds


def opening_impossibility(players):
    """Pointwise impossibility and randomized worst-deal upper bound."""
    worlds=no_communication_family(players)
    assert len(worlds)==comb(players,3)
    best=-1
    best_sizes=[]
    for bits in product((0,1),repeat=players):
        successes=sum(sum(bits[s] for s in holders)==1 for holders,_ in worlds)
        k=sum(bits)
        expected=k*comb(players-k,2) if players-k>=2 else 0
        assert successes==expected
        assert successes<len(worlds)
        if successes>best:
            best=successes
            best_sizes=[k]
        elif successes==best and k not in best_sizes:
            best_sizes.append(k)
    return dict(players=players,adversarial_original_deals=len(worlds),
                exact_best_uniform_family_success=(best,len(worlds)),
                optimal_number_of_fixed_first_round_claimants=sorted(best_sizes),
                randomized_worst_case_upper_bound=best/len(worlds))


def physical_pair_counterexample(players):
    """FOUR/FIVE: all six 1s/2s in a single long hand."""
    if players not in (4,5):
        raise ValueError(players)
    deck=[v for v in range(3,11) for _ in range(3)]
    hands=[]
    for seat,size in enumerate(SIZES[players]):
        own=[1,1,1,2,2,2] if seat==0 else []
        n=size-len(own)
        own+=deck[:n]
        deck=deck[n:]
        hands.append(own)
    assert not deck and first_round_12_possible(hands) is None
    return hands


def physical_triple_counterexample_six():
    """SIX cannot guarantee simultaneous 1,2,3: nine cards in two hands."""
    deck=[v for v in range(1,11) for _ in range(3)]
    a=[1,1,1,2,2]
    b=[2,3,3,3,4]
    for v in a+b:
        deck.remove(v)
    hands=[a,b]+[deck[5*i:5*(i+1)] for i in range(4)]
    assert Counter(v for h in hands for v in h)==Counter({v:3 for v in range(1,11)})
    assert first_round_12_possible(hands) is not None
    for moves in product(*(tuple(sorted(set(h))) for h in hands)):
        counts=Counter(moves)
        assert not all(counts[v]==1 for v in (1,2,3))
    return hands


if __name__=="__main__":
    import json
    physical_triple_counterexample_six()
    for p in (4,5,6):
        print(json.dumps({**pair_count_profiles(p),**opening_impossibility(p)},sort_keys=True))
