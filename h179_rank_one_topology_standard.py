"""H179 exact first-rank occupancy and optimal *local* stochastic claim rates.

This is a PROVED one-round combinatorial benchmark, not a playable complete-game
champion, not a hidden-hand oracle, and not a tested posterior-conditioned
protocol. It shows how the number of rank-1 claimants changes with player count.
"""
from itertools import combinations
from math import comb, sqrt

HANDS={4:(8,8,7,7), 5:(6,6,6,6,6), 6:(5,5,5,5,5,5)}


def occupancy_counts(sizes):
    if sum(sizes)!=30 or not all(x>=3 for x in sizes):
        raise ValueError("one-card 30-card STANDARD hand sizes only")
    one=sum(comb(x,3) for x in sizes)
    two=sum(comb(x,2)*(30-x) for x in sizes)
    three=comb(30,3)-one-two
    assert one+two+three==4060
    return one,two,three


def enumerate_occupancy(sizes):
    """Independent complete enumeration of three marked positions in 30."""
    if sum(sizes)!=30:
        raise ValueError("bad physical deal shape")
    seats=tuple(i for i,size in enumerate(sizes) for _ in range(size))
    totals=[0,0,0]
    for a,b,c in combinations(range(30),3):
        owners=len({seats[a],seats[b],seats[c]})
        totals[owners-1]+=1
    return tuple(totals)


def exact_stochastic_claim(players):
    """Optimize exactly-one-rank-1 claimant for independent Bernoulli p.

    Only seats holding one or more rank-1 cards are candidates; all such
    seats independently claim their rank-1 with probability p. Other
    cards/rounds are outside this deliberately limited benchmark.
    """
    one,two,three=occupancy_counts(HANDS[players])
    a=one+2*two+3*three
    b=-4*two-12*three
    c=9*three
    p=(-b-sqrt(b*b-4*c*a))/(2*c)
    assert 0 < p < 1
    def success(q):
        return (one*q+two*2*q*(1-q)+three*3*q*(1-q)**2)/4060
    # First-order derivative zero, with locally negative second derivative.
    assert abs(a+b*p+c*p*p)<1e-8
    assert b+2*c*p<0
    return {
        "players":players, "sizes":HANDS[players],
        "occupancy_counts":(one,two,three),
        "all_claim_once_probability":one/4060,
        "all_claim_immediately_fatal_probability":three/4060,
        "optimal_local_claim_probability":p,
        "optimal_local_exactly_one_probability":success(p),
        "optimal_local_immediately_fatal_probability":three/4060*p**3,
        "one_third_claim_success_probability":success(1/3),
    }


if __name__=="__main__":
    for players in (4,5,6):
        result=exact_stochastic_claim(players)
        assert result["occupancy_counts"]==enumerate_occupancy(HANDS[players])
        print("H179_EXACT",result,flush=True)
