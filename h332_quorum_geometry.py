"""H332 exact zero-error THREE-copy rank charters for STANDARD FOUR/FIVE/SIX.

Uniform residual-slot formula is NOT original-policy-conditioned posterior.
Optional 2 x n original FIRST-ROUND ownership census per count; NO full games.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb
import json
import sys

SIZES={4:(7,7,6,6),5:(5,)*5,6:(4,)*6}

def formula(sizes,owner=0,next_owner=1):
    n=sum(sizes); s=sizes[owner]; d=comb(n,3)
    nominee=d-comb(n-s,3)+sum(comb(v,3) for j,v in enumerate(sizes) if j!=owner)
    distinct=sum(sizes[i]*sizes[j]*sizes[k]
                 for i,j,k in combinations(range(len(sizes)),3))
    silent=d-nominee
    no_owner_no_next=(comb(n-s-sizes[next_owner],3)
                      -sum(comb(v,3) for j,v in enumerate(sizes)
                           if j not in (owner,next_owner)))
    return dict(denominator=d,nominee_claims=nominee,majority_claims=d-distinct,
                nominee_silent=silent,majority_silent=distinct,
                followup_nominee_claims_given_nominee_silent=silent-no_owner_no_next)

def brute(sizes,owner=0,next_owner=1):
    slots=tuple(j for j,v in enumerate(sizes) for _ in range(v)); z=Counter()
    for ids in combinations(range(len(slots)),3):
        c=Counter(slots[i] for i in ids)
        nomination=[j for j in range(len(sizes)) if
                    (j==owner and c[j]>=1) or (j!=owner and c[j]==3)]
        majority=[j for j in range(len(sizes)) if c[j]>=2]
        assert len(nomination)<=1 and len(majority)<=1
        z["denominator"]+=1
        z["nominee_claims"]+=bool(nomination)
        z["majority_claims"]+=bool(majority)
        z["nominee_silent"]+=not nomination
        z["majority_silent"]+=not majority
        z["followup_nominee_claims_given_nominee_silent"]+=(
            not nomination and c[next_owner]>=1)
        if not majority:assert len(c)==3 and set(c.values())=={1}
        if not nomination:assert c[owner]==0 and max(c.values())<3
    return dict(z)

def thresholds_exhaustive():
    """Independent allocation exhaustive vs all pairwise threshold checks."""
    for n in (4,5,6):
        for thresholds in product((1,2,3,4),repeat=n):
            safe=all(thresholds[i]+thresholds[j]>3
                     for i,j in combinations(range(n),2))
            brute_safe=True
            for copy_seats in combinations_with_replacement(range(n),3):
                c=Counter(copy_seats)
                if sum(c[j]>=thresholds[j] for j in range(n))>1:
                    brute_safe=False;break
            assert safe==brute_safe,(n,thresholds)
    return True

@lru_cache(maxsize=3)
def initial_policy(players):
    from standard_champions import champion_standard
    from h317_six_rank_firewall import H317Opening
    return H317Opening("duplicate_cyclic") if players==6 else champion_standard(players)

def first_row(players,seed,physical):
    from random import Random
    policy=initial_policy(players); rng=Random(seed+10000000)
    row=tuple((seat,policy(tuple(hand),1,(),seat,rng))
              for seat,hand in enumerate(physical))
    assert all(v in physical[seat] for seat,v in row)
    c=Counter(v for _seat,v in row); t=1
    while t<=10 and c[t]==1:t+=1
    return row,t

def original_census(players,start,games):
    from random import Random
    from game import deal
    totals=Counter(); witness={}
    for seed in range(start,start+games):
        physical=deal(players,Random(seed))
        assert Counter(v for h in physical for v in h)==Counter({v:3 for v in range(1,11)})
        row,t=first_row(players,seed,physical)
        if t>10:
            totals["already_won"]+=1;continue
        spent=Counter(v for _s,v in row); exposure=spent[t]
        assert exposure in (0,2,3)
        totals["phase_"+str(exposure)]+=1
        if exposure!=0:continue
        left=[list(h) for h in physical]
        for seat,v in row:left[seat].remove(v)
        c=[h.count(t) for h in left]
        assert sum(c)==3
        owner=t%players   # (t-1 + completed_round_count 1) % players
        nominated=[s for s,k in enumerate(c)
                   if (s==owner and k>0) or (s!=owner and k==3)]
        majority=[s for s,k in enumerate(c) if k>=2]
        assert len(nominated)<=1 and len(majority)<=1
        n=bool(nominated);m=bool(majority)
        for label,flag in (("nominee_claims",n),("majority_claims",m),
                           ("both",n and m),("nominee_only",n and not m),
                           ("majority_only",m and not n),
                           ("neither",not n and not m)):
            totals[label]+=bool(flag)
        if n and not m:witness.setdefault("nominee_only",seed)
        if m and not n:witness.setdefault("majority_only",seed)
    return dict(players=players,start=start,games=games,
                first_row=("H317_duplicate_cyclic" if players==6 else "qualified_champion"),
                totals=dict(sorted(totals.items())),witness_seeds=witness,
                original_deck=True,one_card_standard=True,full_game_wins=False)

def main():
    assert thresholds_exhaustive()
    for players,sizes in SIZES.items():
        assert min(sizes)>3
        for owner in range(players):
            other=(owner+1)%players
            assert formula(sizes,owner,other)==brute(sizes,owner,other)
        print("H332_EXACT",players,json.dumps(formula(sizes),sort_keys=True),flush=True)
    print("H332_ALL_OWNER_THRESHOLD_EXHAUSTIVE_PASS",flush=True)
    if len(sys.argv)>1:
        games=int(sys.argv[1])
        if not 1<=games<=20000:raise ValueError("1..20000")
        for players in SIZES:
            for block in (1,2):
                seed=4320000000+players*1000000+block*100000
                print("H332_ORIGINAL_CENSUS "+json.dumps(
                    original_census(players,seed,games),sort_keys=True),flush=True)

if __name__=="__main__":main()
