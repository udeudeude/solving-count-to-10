"""H287: omniscient physical all-round rainbow calendar. NOT A LIVE POLICY."""
from collections import Counter
from random import Random
from game import deal,play
import argparse,json
SIZES={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
def check_deal(hands):
    n=len(hands)
    if n not in SIZES or tuple(map(len,hands))!=SIZES[n] or Counter(v for h in hands for v in h)!=Counter({v:3 for v in range(1,11)}):
        raise ValueError("not original 4/5/6 STANDARD")
    return n
def first_rainbow(hands,anchors=None):
    n=check_deal(hands)
    choices=((a,b) for a in range(n) for b in range(n) if a!=b and 1 in hands[a] and 2 in hands[b])
    if anchors is not None:
        a,b=anchors
        if not (0<=a<n and 0<=b<n and a!=b and 1 in hands[a] and 2 in hands[b]):raise ValueError("invalid anchors")
        choices=((a,b),)
    for a,b in choices:
        owners={}
        def augment(s,seen):
            for v in sorted(set(hands[s])):
                if v<=2 or v in seen:continue
                seen.add(v)
                if v not in owners or augment(owners[v],seen):
                    owners[v]=s
                    return True
            return False
        if not all(augment(s,set()) for s in range(n) if s not in (a,b)):
            raise AssertionError(("Hall obstruction",n,hands,a,b))
        row=[None]*n
        row[a],row[b]=1,2
        for v,s in owners.items():row[s]=v
        assert None not in row and len(set(row))==n
        return tuple(row)
    return None
def first_one_rainbow(hands):
    n=check_deal(hands)
    a=next(s for s in range(n) if 1 in hands[s])
    owners={}
    def augment(s,seen):
        for v in sorted(set(hands[s])):
            if v==1 or v in seen:continue
            seen.add(v)
            if v not in owners or augment(owners[v],seen):
                owners[v]=s
                return True
        return False
    if not all(augment(s,set()) for s in range(n) if s!=a):
        raise AssertionError("single anchor Hall obstruction")
    row=[None]*n
    row[a]=1
    for v,s in owners.items():row[s]=v
    assert None not in row and len(set(row))==n
    return tuple(row)
def _regular_factor(residual):
    n=len(residual)
    d=len(residual[0])
    if d not in (4,5,6) or not all(len(h)==d for h in residual):raise ValueError("unbalanced residual")
    rows=[Counter(h) for h in residual]
    dummy=[Counter() for _ in range(10-n)]
    counts=Counter(v for h in residual for v in h)
    for v in range(1,11):
        if counts[v]>d:raise AssertionError("too many copies")
        for _ in range(d-counts[v]):
            s=min(range(len(dummy)),key=lambda i:(sum(dummy[i].values()),i))
            dummy[s][v]+=1
    assert all(sum(h.values())==d for h in dummy)
    rows+=dummy
    rounds=[]
    for _ in range(d):
        owners={}
        def augment(s,seen):
            for v in sorted(rows[s]):
                if v in seen:continue
                seen.add(v)
                if v not in owners or augment(owners[v],seen):
                    owners[v]=s
                    return True
            return False
        if not all(augment(s,set()) for s in range(10)):
            raise AssertionError("regular bipartite graph has no matching")
        selected=[None]*10
        for v,s in owners.items():selected[s]=v
        assert None not in selected
        for s,v in enumerate(selected):
            rows[s][v]-=1
            if rows[s][v]==0:del rows[s][v]
        rounds.append(tuple(selected[:n]))
    assert not any(rows)
    return tuple(rounds)
def calendar(hands,force_two=True):
    n=check_deal(hands)
    first=first_rainbow(hands) if force_two else first_one_rainbow(hands)
    if first is None:return None
    residual=[list(h) for h in hands]
    for s,v in enumerate(first):residual[s].remove(v)
    last=None
    if n==4:
        a,b=next((x,y) for x in sorted(set(residual[0])) for y in sorted(set(residual[1])) if x!=y)
        residual[0].remove(a);residual[1].remove(b)
        last=(a,b)
    balanced=_regular_factor(residual)
    result=tuple(tuple([first[s]]+[row[s] for row in balanced]+([last[s]] if last is not None and s<2 else [])) for s in range(n))
    assert tuple(map(len,result))==SIZES[n]
    assert all(Counter(result[s])==Counter(hands[s]) for s in range(n))
    for t in range(max(SIZES[n])):
        v=[row[t] for row in result if t<len(row)]
        assert len(v)==len(set(v))
    assert sum(row[0]==1 for row in result)==1
    if force_two:assert sum(row[0]==2 for row in result)==1
    return result
def cohort(players,start,games):
    counts=Counter()
    for k in range(games):
        h=deal(players,Random(start+k))
        plan=calendar(h)
        counts["deals"]+=1
        if plan is None:
            assert any(row.count(1)==3 and row.count(2)==3 for row in h)
            counts["concentrated"]+=1
            continue
        counts["full_rainbow"]+=1
        def oracle(hand,target,history,s,rng):return plan[s][len(history)]
        won,trace=play(h,oracle,Random(17),trace=True,cards_per_turn=1)
        assert trace[0][2]>=3
        counts["offline_calendar_wins"]+=int(won)
    out={"tag":"H287_HINDSIGHT_NOT_PLAYABLE","players":players,"start":start,"games":games,"counts":dict(counts)}
    print("H287_RESULT "+json.dumps(out,sort_keys=True),flush=True)
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=SIZES)
    p.add_argument("start",type=int)
    p.add_argument("games",type=int)
    a=p.parse_args()
    cohort(a.players,a.start,a.games)
