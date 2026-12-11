"""H528 exact original-physical STANDARD 4/5/6 first-row rank1..3 role multiplexing.

A seat has a predeal public three-bit eligibility mask. It plays the lowest
eligible privately held rank; otherwise it chooses a rank >=4 if possible;
otherwise the lowest privately held 1..3. The precise high filler does not
affect through-rank-3 success. No postdeal communication or private leakage.
Mathematical OPENING probabilities, NOT full-game wins or a global optimum.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb

CHARTS = {
 4: {
  "disjoint_best": (1,4,2,2),
  "multiplex_no_triple": (6,1,6,0),
  "multiplex_exploratory": (6,5,0,7),
 },
 5: {
  "disjoint_best": (1,2,2,4,4),
  "multiplex_no_triple": (4,1,1,6,2),
  "multiplex_exploratory": (4,3,3,4,2),
 },
 6: {
  "disjoint_best": (1,1,2,2,4,4),
  "multiplex_no_triple": (4,4,1,1,2,2),
  "multiplex_exploratory": (4,6,7,7,0,0),
 },
}

def sizes(n):
    if n not in (4,5,6):
        raise ValueError("one-card STANDARD 4/5/6 only")
    return (8,8,7,7) if n==4 else (30//n,)*n

def allocations(n):
    for trio in combinations_with_replacement(range(n),3):
        counts=Counter(trio)
        yield tuple(counts[i] for i in range(n))

def choose_action(role, own, high):
    """0 means choose any private >=4 filler; other choices are ranks1..3."""
    if not isinstance(role,int) or not 0<=role<8 or len(own)!=3 or any(v<0 for v in own) or high<0:
        raise ValueError("invalid private role or residual")
    for rank in (1,2,3):
        if (role & (1<<(rank-1))) and own[rank-1]:
            return rank
    if high:
        return 0
    for rank in (1,2,3):
        if own[rank-1]:
            return rank
    raise ValueError("nonempty private hand required")

def score(chart, seat_sizes, per_rank):
    picked=Counter(choose_action(chart[s],tuple(a[s] for a in per_rank),
                  seat_sizes[s]-sum(a[s] for a in per_rank)) for s in range(len(chart)))
    return (int(picked[1]==1 and picked[2]==1),
            int(all(picked[r]==1 for r in (1,2,3))),
            int(any(picked[r]==3 for r in (1,2,3))))

def enumerate_physical(n, charts=None):
    """Method A: ordered physical-slot hypergeometric allocation."""
    seat_sizes=sizes(n)
    charts=CHARTS[n] if charts is None else charts
    if any(len(c)!=n or any(not isinstance(x,int) or not 0<=x<8 for x in c)
           for c in charts.values()):
        raise ValueError("invalid role chart")
    denominator=comb(30,3)*comb(27,3)*comb(24,3)
    total=0
    tallies={name:[0,0,0] for name in charts}
    alloc=list(allocations(n))
    for a in alloc:
        w1=1
        for h,v in zip(seat_sizes,a):
            w1*=comb(h,v)
        rem1=tuple(h-v for h,v in zip(seat_sizes,a))
        for b in alloc:
            if any(v>h for v,h in zip(b,rem1)):
                continue
            w2=w1
            for h,v in zip(rem1,b):
                w2*=comb(h,v)
            rem2=tuple(h-v for h,v in zip(rem1,b))
            for c in alloc:
                if any(v>h for v,h in zip(c,rem2)):
                    continue
                w=w2
                for h,v in zip(rem2,c):
                    w*=comb(h,v)
                total+=w
                for name,chart in charts.items():
                    flags=score(chart,seat_sizes,(a,b,c))
                    for k,flag in enumerate(flags):
                        tallies[name][k]+=w*flag
    assert total==denominator,(n,total,denominator)
    return {name:tuple(Fraction(num,denominator) for num in v)
            for name,v in tallies.items()}

def enumerate_seat_multinomial(n,chart):
    """Independent method B: seatwise generating-function coefficients."""
    seat_sizes=sizes(n)
    if len(chart)!=n or any(not isinstance(x,int) or not 0<=x<8 for x in chart):
        raise ValueError("invalid chart")
    dp={(0,0,0,0,0,0):1}
    for seat,h in enumerate(seat_sizes):
        nxt=defaultdict(int)
        for state,count in dp.items():
            used=state[:3]
            played=state[3:]
            for a in range(min(h,3)+1):
                for b in range(min(h-a,3)+1):
                    for c in range(min(h-a-b,3)+1):
                        if a+used[0]>3 or b+used[1]>3 or c+used[2]>3:
                            continue
                        rem=h-a-b-c
                        ways=comb(h,a)*comb(h-a,b)*comb(h-a-b,c)
                        act=choose_action(chart[seat],(a,b,c),rem)
                        out=tuple(played[i]+int(act==i+1) for i in range(3))
                        nxt[(a+used[0],b+used[1],c+used[2])+out]+=count*ways
        dp=nxt
    denominator=comb(30,3)*comb(27,3)*comb(24,3)
    total=sum(w for state,w in dp.items() if state[:3]==(3,3,3))
    assert total==denominator,(n,total,denominator)
    sums=[0,0,0]
    for state,w in dp.items():
        if state[:3]!=(3,3,3):
            continue
        p=state[3:]
        sums[0]+=w*(p[0]==1 and p[1]==1)
        sums[1]+=w*(p==(1,1,1))
        sums[2]+=w*(3 in p)
    return tuple(Fraction(num,denominator) for num in sums)

def exact_report():
    for n in (4,5,6):
        first=enumerate_physical(n)
        print("STANDARD",n)
        for name,chart in CHARTS[n].items():
            second=enumerate_seat_multinomial(n,chart)
            assert first[name]==second,(n,name)
            print(name,chart,[(str(f),round(float(f),8)) for f in second])

if __name__=="__main__":
    exact_report()
