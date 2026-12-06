"""H185: exact rank-one deadline of H183 rotating last-copy charter.

Independent 4,060-position enumeration models only the first rank-one success,
not complete-game victory. For each active seat, rank-one claim/suppression
under H183 depends on the publicly known charter, the public number of spent
rank-one cards, and whether one's own cards contain one. Collateral ranks do
not alter the projected rank-one decisions before the guaranteed deadline.
"""
from collections import Counter
from itertools import combinations
from math import comb

SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
CUT={4:6,5:4,6:3}
EXPECTED={4:(2520,1176,329,35),
          5:(2416,1228,416),
          6:(2320,1270,370,100)}


def first_success_round(players,owners):
    """First one-based round with exactly one rank-one play.

    owners lists the three rank-one card owner seats (including duplicates).
    The rule is H183 rotating_certificate, with cutoff fallback minimum.
    """
    if players not in SIZES or len(owners)!=3:
        raise ValueError("4/5/6 one-card rank-one ownership only")
    if any(not 0<=p<players for p in owners):
        raise ValueError("invalid rank-one owner seat")
    copies=Counter(owners)
    width=1 if players==4 else 2
    spent=0
    for r in range(players+2):
        if r>=CUT[players] or spent==2:
            # Public last-copy certificate (or min-card fallback after cutoff).
            claims=tuple(p for p in copies if copies[p]>0)
        else:
            members=((r*width+j)%players for j in range(width))
            claims=tuple(p for p in members if copies[p]>0)
        if len(claims)==1:
            return r+1
        for p in claims:
            copies[p]-=1
            spent+=1
    raise AssertionError("rank-one deadline supposedly violated")


def exact_distribution(players):
    seats=tuple(p for p,n in enumerate(SIZES[players]) for _ in range(n))
    counts=Counter(first_success_round(players,(seats[a],seats[b],seats[c]))
                   for a,b,c in combinations(range(30),3))
    assert sum(counts.values())==comb(30,3)==4060
    return tuple(counts[r] for r in range(1,max(counts)+1))


if __name__=="__main__":
    for p in (4,5,6):
        out=exact_distribution(p)
        assert out==EXPECTED[p]
        print("H185_EXACT",p,"first_rank_one_success_counts",out,
              "within_opening",sum(out[:CUT[p]]),"of",4060,flush=True)
