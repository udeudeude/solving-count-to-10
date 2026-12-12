"""H579: offline constructive target-backbone certificate for 4/5/6 STANDARD.

Real legal game policies cannot access other players' hands. This routine
uses full information only as an after-deal mathematical existence oracle.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random


@lru_cache(None)
def cuts_for(players):
    return tuple(combinations(range(1,10), 10-players))


def legal_sizes(players):
    return {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[players]


def deal(players,seed):
    deck=[r for r in range(1,11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return tuple(tuple(deck[i::players]) for i in range(players))


def possible_representatives(hands):
    n=len(hands)
    assert tuple(map(len,hands))==legal_sizes(n)
    assert Counter(r for hand in hands for r in hand) == Counter({r:3 for r in range(1,11)})
    options=[tuple(s for s in range(n) if r in hands[s]) for r in range(1,11)]
    order=sorted(range(10),key=lambda rank:(len(options[rank]),rank))
    seats=[-1]*10
    lo=[size//3 for size in map(len,hands)]
    hi=[(size+2)//3 for size in map(len,hands)]
    quota=[0]*n
    def dfs(pos):
        if pos==10:
            if all(lo[s]<=quota[s]<=hi[s] for s in range(n)):
                yield tuple(seats)
            return
        r=order[pos]
        remaining=9-pos
        for s in options[r]:
            if quota[s]>=hi[s]:continue
            quota[s]+=1;seats[r]=s
            if all(quota[k]<=hi[k] and quota[k]+remaining>=lo[k] for k in range(n)):
                yield from dfs(pos+1)
            quota[s]-=1
    yield from dfs(0)


@lru_cache(None)
def times_for_cuts(cuts):
    out=[]
    group=0;ci=0
    for r in range(1,11):
        while ci<len(cuts) and cuts[ci]<r:
            ci+=1;group+=1
        out.append(group)
    return tuple(out)


def admissible(hands,assigned,times):
    n=len(hands)
    reserved=[set() for _ in range(n)]
    for r,s in enumerate(assigned):
        if times[r] in reserved[s]:return False
        reserved[s].add(times[r])
    for s in range(n):
        own=[r+1 for r,ss in enumerate(assigned) if ss==s]
        remain=Counter(hands[s]);remain.subtract(own)
        rest=list(remain.elements())
        assert len(rest)==len(hands[s])-len(own)
        assert all(v>=0 for v in remain.values())
        assert len(rest)>=2
        forbidden={times[r-1] for r in rest}
        if len(forbidden)==1 and next(iter(forbidden)) not in reserved[s]:
            return False
    return True


def find_times(hands,assigned):
    for cuts in cuts_for(len(hands)):
        times=times_for_cuts(cuts)
        if admissible(hands,assigned,times):return times
    return None


def schedule_residual(hands,assigned,times):
    n=len(hands);R=11-n
    rows=[[None]*n for _ in range(R)]
    for r,s in enumerate(assigned,1):
        assert rows[times[r-1]][s] is None
        rows[times[r-1]][s]=r
    for s in range(n):
        remain=Counter(hands[s])
        for row in rows:
            if row[s] is not None:remain[row[s]]-=1
        rest=list(remain.elements())
        slots=[t for t in range(R) if rows[t][s] is None]
        # Long FOUR hands have one surplus physical card, left permanently unused.
        def place(idx,used):
            if len(used)==len(slots):return True
            if idx==len(rest):return False
            r=rest[idx]
            for t in slots:
                if t not in used and t!=times[r-1]:
                    rows[t][s]=r
                    if place(idx+1,used|{t}):return True
                    rows[t][s]=None
            if len(rest)-idx-1 >= len(slots)-len(used) and place(idx+1,used):
                return True
            return False
        assert place(0,set())
    rows=tuple(tuple(row) for row in rows)
    verify(hands,rows,assigned,times)
    return rows


def verify(hands,rows,assigned,times):
    n=len(hands);R=11-n
    assert len(rows)==R and all(len(row)==n for row in rows)
    for s in range(n):
        original=Counter(hands[s]);used=Counter(row[s] for row in rows)
        assert not (used-original) and sum((original-used).values())==len(hands[s])-R
    assert all(Counter(rows[times[r-1]])[r]==1 for r in range(1,11))
    assert all(rows[times[r]][assigned[r]]==r+1 for r in range(10))
    target=1
    for row in rows:
        counts=Counter(row)
        while target<=10 and counts[target]==1:target+=1
    assert target==11
    return True


def construct(hands,try_all=True):
    for checked,assigned in enumerate(possible_representatives(hands),1):
        times=find_times(hands,assigned)
        if times is not None:
            rows=schedule_residual(hands,assigned,times)
            return {'rows':rows,'assigned':assigned,'times':times,
                    'assignments_checked':checked}
        if not try_all:break
    return None


def study(players, trials=10000, seed=20579000000):
    first=rescues=0;fails=[];visited=0
    for i in range(trials):
        hands=deal(players,seed+i)
        out=construct(hands)
        if out:
            visited+=out['assignments_checked']
            if out['assignments_checked']==1:first+=1
            else:rescues+=1
        elif len(fails)<5:
            fails.append((seed+i,hands))
    return {'players':players,'trials':trials,'certified':first+rescues,
            'first_assignment':first,'alternate_assignment_rescues':rescues,
            'not_certified':trials-first-rescues,'failed_example_seeds':fails,
            'assignments_per_certified_deal':round(visited/max(1,first+rescues),5)}


if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser()
    p.add_argument('--players',type=int,choices=[4,5,6],required=True)
    p.add_argument('--trials',type=int,default=10000)
    p.add_argument('--seed',type=int,default=20579000000)
    args=p.parse_args()
    print('H579',json.dumps(study(args.players,args.trials,args.seed),sort_keys=True))
