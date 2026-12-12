"""H580: exact a-posteriori FOUR/FIVE STANDARD window-cap certificate.

This is an OFFLINE full-information existence test, NOT a legal strategy.
Balanced rank representatives are searched with additional local triple-rank
capacity restrictions; a finite 10-letter word lemma then guarantees six/seven
chronological rows, and H579 independently fills physical residual hands.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations

from h579_balanced_backbone import (legal_sizes, deal, cuts_for, times_for_cuts,
                                     schedule_residual, verify)


def original_ok(hands):
    n=len(hands)
    return n in (4,5) and tuple(map(len,hands))==legal_sizes(n) and \
        Counter(v for hand in hands for v in hand)==Counter({r:3 for r in range(1,11)})


def residual_window_load(hands, assigned):
    """Maximum remaining count held by any seat in any 3-consecutive-rank window."""
    return max(sum(Counter(hand)[r] - (assigned[r-1]==s)
                   for r in range(t,t+3))
               for s,hand in enumerate(hands) for t in range(1,9))


def find_cap3_representatives(hands):
    """Complete finite constraint search: quotas, rank ownership, residual cap 3."""
    if not original_ok(hands):
        raise ValueError('requires an original 30-card FOUR/FIVE STANDARD deal')
    n=len(hands)
    counts=[Counter(hand) for hand in hands]
    options=[tuple(s for s in range(n) if counts[s][r]) for r in range(1,11)]
    demand=[[max(0,sum(counts[s][r] for r in range(t+1,t+4))-3)
             for t in range(8)] for s in range(n)]
    lo=[len(h)//3 for h in hands]
    hi=[(len(h)+2)//3 for h in hands]
    order=sorted(range(10),key=lambda r:(len(options[r]),
        -sum(demand[s][t] for s in options[r]
             for t in range(max(0,r-2),min(8,r+1)))))
    q=[0]*n; covered=[[0]*8 for _ in range(n)]; assigned=[-1]*10
    remaining_quota=[[sum(s in options[r] for r in order[k:])
                      for s in range(n)] for k in range(11)]
    remaining_cover=[[[sum(s in options[r] and t<=r<=t+2
                            for r in order[k:]) for t in range(8)]
                      for s in range(n)] for k in range(11)]
    def dfs(i):
        if i==10:
            return (all(lo[s]<=q[s]<=hi[s] for s in range(n)) and
                    all(covered[s][t]>=demand[s][t]
                        for s in range(n) for t in range(8)))
        rank=order[i]
        for s in options[rank]:
            if q[s]>=hi[s]:continue
            q[s]+=1;assigned[rank]=s
            ts=range(max(0,rank-2),min(8,rank+1))
            for t in ts:covered[s][t]+=1
            if (all(q[k]+remaining_quota[i+1][k]>=lo[k] for k in range(n))
                and all(covered[k][t]+remaining_cover[i+1][k][t]>=demand[k][t]
                        for k in range(n) for t in range(8))
                and dfs(i+1)):
                return True
            for t in ts:covered[s][t]-=1
            q[s]-=1;assigned[rank]=-1
        return False
    if not dfs(0):return None
    result=tuple(assigned)
    assert all(result[r-1] in options[r-1] for r in range(1,11))
    assert all(lo[s]<=result.count(s)<=hi[s] for s in range(n))
    assert residual_window_load(hands,result)<=3
    return result


def find_short_blocks(assigned,players):
    """Six/seven contiguous blocks, each <=3 different owner labels."""
    for cuts in cuts_for(players):
        starts=(0,)+cuts
        ends=cuts+(10,)
        if all(b-a<=3 and len(set(assigned[a:b]))==b-a
               for a,b in zip(starts,ends)):
            return times_for_cuts(cuts)
    return None


def construct(hands):
    """Return original physical full winning witness if cap-3 proof applies."""
    assigned=find_cap3_representatives(hands)
    if assigned is None:return None
    times=find_short_blocks(assigned,len(hands))
    assert times is not None, 'Contradiction of exhaustive word lemma'
    rows=schedule_residual(hands,assigned,times)
    assert verify(hands,rows,assigned,times)
    return {'rows':rows,'assigned':assigned,'times':times}


def greedy_min_blocks(word,maxlen=3):
    """Optimal minimum number of contiguous distinct-label, length<=maxlen blocks."""
    pos=0;blocks=0
    while pos<len(word):
        seen=set(); end=pos
        while end<len(word) and end-pos<maxlen and word[end] not in seen:
            seen.add(word[end]);end+=1
        pos=end;blocks+=1
    return blocks


def enumerate_words(counts):
    """Unique labeled seat words. Case counts: FIVE 113400; FOUR 25200."""
    left=list(counts);word=[0]*sum(counts)
    def walk(i):
        if i==len(word):
            yield tuple(word)
            return
        for s in range(len(left)):
            if left[s]:
                left[s]-=1;word[i]=s
                yield from walk(i+1)
                left[s]+=1
    yield from walk(0)


def exhaustive_word_lemma():
    """Exhaustive finite certificate for all balanced FOUR/FIVE rank-seat words."""
    out={}
    for n,counts,R,expected in [(4,(3,3,2,2),7,25200),
                                (5,(2,2,2,2,2),6,113400)]:
        hist=Counter()
        for word in enumerate_words(counts):
            b=greedy_min_blocks(word)
            assert b<=R,(n,word,b)
            hist[b]+=1
        assert sum(hist.values())==expected
        out[n]=dict(sorted(hist.items()))
    return out


def study(n,trials=50000,seed=20580000000):
    totals=Counter();failures=[];first_winners=[]
    for i in range(trials):
        hands=deal(n,seed+i)
        occ=[Counter(h) for h in hands]
        if all(occ[s][t]+occ[s][t+1]+occ[s][t+2]<=3
               for s in range(n) for t in range(1,9)):
            totals['original_cap3']+=1
        assigned=find_cap3_representatives(hands)
        if assigned is None:
            if len(failures)<3:failures.append({'seed':seed+i,'hands':hands})
            continue
        totals['cap3_certified']+=1
        if i<1000 or i%1000==0:
            win=construct(hands)
            assert win is not None
            if len(first_winners)<3:
                first_winners.append({'seed':seed+i,'rows':win['rows']})
            totals['constructed_and_replayed']+=1
    return dict(players=n,trials=trials,seed=seed,**totals,
                failures=failures,example_winning_schedules=first_winners)

if __name__=='__main__':
    import argparse,json
    parser=argparse.ArgumentParser()
    parser.add_argument('--word-proof',action='store_true')
    parser.add_argument('--players',type=int,choices=(4,5))
    parser.add_argument('--trials',type=int,default=50000)
    parser.add_argument('--seed',type=int,default=20580000000)
    args=parser.parse_args()
    if args.word_proof:
        print(json.dumps(exhaustive_word_lemma(),sort_keys=True))
    elif args.players:
        print(json.dumps(study(args.players,args.trials,args.seed),sort_keys=True))
    else:parser.error('select --word-proof or --players')
