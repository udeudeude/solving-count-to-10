"""H582: independently verify a globally unclaimable rank in FIVE STANDARD.
This is omniscient OFFLINE mathematics, not a legal hidden-hand policy.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb

WITNESS=(
    (4,4,5,6,6,7),
    (2,3,4,5,8,10),
    (1,3,5,6,8,9),
    (7,8,9,9,10,10),
    (1,1,2,2,3,7),
)

def eligible_pairs(hand):
    count=Counter(hand)
    return tuple((a,b) for a,b in combinations(sorted(count),2)
                 if all(sum(count[r]-(r==a)-(r==b)
                            for r in range(t,t+3))<=3
                        for t in range(1,9)))

def colorful_matching(options):
    """Exact dynamic program: choose one disjoint two-rank pair per player."""
    states={0:()}
    for pairs in options:
        following={}
        for used,assignment in states.items():
            for a,b in pairs:
                bits=(1<<(a-1))|(1<<(b-1))
                if not (used&bits):
                    following.setdefault(used|bits,assignment+((a,b),))
        states=following
    return states.get((1<<10)-1)

def profile_census():
    """Exact physical weights of all 4,455 valid numerical six-card profiles."""
    out={r:Counter() for r in range(1,11)}
    physical=profiles=0
    for hand in combinations_with_replacement(range(1,11),6):
        count=Counter(hand)
        if max(count.values())>3:continue
        profiles+=1
        weight=1
        for copies in count.values():weight*=comb(3,copies)
        physical+=weight
        pairs=eligible_pairs(hand)
        covered={r for pair in pairs for r in pair}
        for r in count:
            out[r]['present']+=weight
            if not pairs:out[r]['no_local_pair']+=weight
            elif r in covered:out[r]['eligible_in_pair']+=weight
            else:out[r]['eligible_but_rank_invisible']+=weight
    assert profiles==4455 and physical==comb(30,6)
    return out

def replay(hands,rows):
    """Independent physical, simultaneous singleton-count original-game replay."""
    if len(rows)!=6 or any(len(row)!=5 for row in rows):return False
    remain=list(map(Counter,hands))
    target=1
    for row in rows:
        counts=Counter(row)
        for s,r in enumerate(row):
            if remain[s][r]<=0:return False
            remain[s][r]-=1
        while target<=10 and counts[target]==1:target+=1
        if target==11:return True
    return False

def _fill_rows(hands,owners,times):
    rows=[[None]*5 for _ in range(6)]
    for rank,seat in enumerate(owners,1):
        t=times[rank-1]
        if rows[t][seat] is not None:return None
        rows[t][seat]=rank
    for seat,hand in enumerate(hands):
        unused=Counter(hand)
        for row in rows:
            if row[seat] is not None:unused[row[seat]]-=1
        if any(v<0 for v in unused.values()):return None
        slots=[t for t,row in enumerate(rows) if row[seat] is None]
        if len(slots)!=4 or sum(unused.values())!=4:return None
        def fill(i):
            if i==len(slots):return True
            t=slots[i]
            for rank in sorted(unused):
                if unused[rank]>0 and times[rank-1]!=t:
                    unused[rank]-=1
                    rows[t][seat]=rank
                    if fill(i+1):return True
                    rows[t][seat]=None
                    unused[rank]+=1
            return False
        if not fill(0):return None
    return tuple(map(tuple,rows))

def open_hand_schedule(hands=WITNESS):
    """Exhaustively search balanced owners and six ordered counting groups."""
    assert len(hands)==5 and all(len(h)==6 for h in hands)
    assert Counter(x for hand in hands for x in hand)==Counter({r:3 for r in range(1,11)})
    rank_seats=[tuple(s for s,hand in enumerate(hands) if r in hand)
                for r in range(1,11)]
    order=sorted(range(10),key=lambda r:len(rank_seats[r]))
    cut_times=[tuple(sum(c<r for c in cuts) for r in range(1,11))
               for cuts in combinations(range(1,10),5)]
    owners=[None]*10
    quotas=[0]*5
    def search(i):
        if i==10:
            for times in cut_times:
                rows=_fill_rows(hands,owners,times)
                if rows is not None and replay(hands,rows):
                    return rows,tuple(owners),times
            return None
        rank=order[i]
        for seat in rank_seats[rank]:
            if quotas[seat]>=2:continue
            quotas[seat]+=1
            owners[rank]=seat
            if all(q+sum(s in rank_seats[k] for k in order[i+1:])>=2
                   for s,q in enumerate(quotas)):
                ans=search(i+1)
                if ans:return ans
            quotas[seat]-=1
            owners[rank]=None
        return None
    return search(0)

def verify_witness():
    options=tuple(eligible_pairs(hand) for hand in WITNESS)
    assert tuple(map(len,options))==(3,15,15,3,3)
    assert colorful_matching(options) is None
    cover={r for option in options for pair in option for r in pair}
    assert cover==set(range(1,11))-{7}
    assert sum(7 in h for h in WITNESS)==3
    schedule=open_hand_schedule()
    assert schedule is not None and replay(WITNESS,schedule[0])
    return {'pair_options':tuple(map(len,options)),
            'unclaimable_rank':7,'winning_rows':schedule[0],
            'counting_owners':schedule[1],'counting_times':schedule[2]}

if __name__=='__main__':
    print('H582',verify_witness())
    print('PHYSICAL_CENSUS', {r:dict(v) for r,v in profile_census().items()})
