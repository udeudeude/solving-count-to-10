"""H232: public two-seat contingent flips atop frozen H216 FIVE champion.

All worlds are HYPOTHETICAL and weighted by original 30-card initial-deal
multiplicities. The only live private input is the actor's own residual pair.
Two simultaneous changes in a fixed public strategy table may improve the
collective objective even when neither individual change does.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import factorial, prod
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from game import deal, play
from h186_count_certificate_standard import CountCertificateCharter
from h216_five_portfolio import H216FivePortfolio, h216_five_plan, MODE
from h196_bidirectional_six import exact_paired_p

STARTS = (1641500000, 1642500000)
COUNT = 400
MAX_PAIR_MOVES = 2


def best_two_flip(worlds, options, current, winner):
    """Find strictly best two-type change at DIFFERENT seats.

    Let U_i be the expected gain if information type i alone changes.
    With two types i,j at distinct seats the exact joint gain is
        U_i + U_j + E[W(ij)-W(i)-W(j)+W(0)].
    The interaction term is nonzero only when BOTH local types occur in a
    hypothetical world. This identity prevents the common mistake of counting
    only co-occurring worlds and dropping both independent marginal effects.

    Types are (seat, local hypothetical pair index). Return
    (integer gain, type_i, type_j), or (0,None,None) if no strictly
    improving pair exists. Never inspect real opponent hands.
    """
    unary = defaultdict(int)
    interactions = defaultdict(int)
    seats = len(options)
    types = [
        (seat,ix)
        for seat, pairs in enumerate(options)
        for ix,pair in enumerate(pairs) if pair[0]!=pair[1]
    ]
    for indices, weight in worlds:
        original = tuple(options[s][indices[s]][current[s][indices[s]]]
                         for s in range(seats))
        score0 = winner(original)
        solo = {}
        for s in range(seats):
            ix = indices[s]
            pair = options[s][ix]
            if pair[0]==pair[1]:
                continue
            choices = list(original)
            choices[s]=pair[1-current[s][ix]]
            score1=winner(tuple(choices))
            solo[s]=score1
            unary[(s,ix)]+=weight*(score1-score0)
        for s,t in combinations(solo,2):
            choices=list(original)
            choices[s]=options[s][indices[s]][1-current[s][indices[s]]]
            choices[t]=options[t][indices[t]][1-current[t][indices[t]]]
            score2=winner(tuple(choices))
            key=((s,indices[s]),(t,indices[t]))
            interactions[key]+=weight*(score2-solo[s]-solo[t]+score0)
    best=(0,None,None)
    for ai,a in enumerate(types):
        for b in types[ai+1:]:
            if b[0]==a[0]:
                continue
            gain=unary[a]+unary[b]+interactions[(a,b)]
            if gain>best[0]:
                best=(gain,a,b)
    return best


@lru_cache(maxsize=96)
def h232_five_plan(public):
    """Return exact public contingent tables, mass, and diagnostic integers.

    Diagnostics (worlds, H216_score, H232_score, successful_pair_moves).
    The H216 plan is NEVER rewritten; if no pair improvement, it is identical.
    """
    public=tuple(public)
    if len(public)!=4 or any(tuple(p for p,_v in moves)!=(0,1,2,3,4)
                             for _before,moves,_after in public):
        raise ValueError("H232 requires FOUR publicly attributable FIVE rounds")
    old_tables, old_mass, old_info = h216_five_plan(public)
    if not old_tables:
        return (),0,(old_info[0],0,0,0)
    target=public[-1][2]
    shown=Counter(v for _before,moves,_after in public for _seat,v in moves)
    remaining=tuple(3-shown[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=10:
        raise ValueError("H232 invalid original residual physical deck")
    original=CountCertificateCharter(5,MODE)
    pool=[v for v in range(1,11) for _ in range(remaining[v-1])]
    pairs=candidate_pairs(pool)
    prior=[Counter(v for _t,moves,_a in public for p,v in moves if p==s)
           for s in range(5)]
    options=[]
    divisors=[]
    current=[]
    for seat in range(5):
        local=[]
        denominators=[]
        picks=[]
        for pair in pairs:
            if not prior_play_compatible(original,pair,public,seat):
                continue
            if pair not in old_tables[seat]:
                raise AssertionError("H216 missing H232 hypothetical pair")
            local.append(pair)
            denominators.append(prod(factorial(prior[seat][v]+pair.count(v))
                                     for v in range(1,11)))
            picks.append(pair.index(old_tables[seat][pair]))
        if not local or len(local)!=len(old_tables[seat]):
            raise AssertionError("H232 H216 local posterior mismatch")
        options.append(tuple(local))
        divisors.append(tuple(denominators))
        current.append(picks)
    worlds=[]
    selected=[0]*5
    def enumerate_world(seat,left,denominator):
        if seat==5:
            if any(left):
                raise AssertionError("H232 world left physical cards")
            numerator=6**10
            if numerator%denominator:
                raise AssertionError("noninteger original physical world weight")
            worlds.append((tuple(selected), numerator//denominator))
            return
        for ix,pair in enumerate(options[seat]):
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            nxt=list(left)
            nxt[a]-=1
            nxt[b]-=1
            selected[seat]=ix
            enumerate_world(seat+1,tuple(nxt),
                            denominator*divisors[seat][ix])
    enumerate_world(0,remaining,1)
    mass=sum(w for _indices,w in worlds)
    if len(worlds)!=old_info[0] or mass!=old_mass:
        raise AssertionError(("H232 posterior identity failed",len(worlds),
                              mass,old_info,old_mass))

    @lru_cache(maxsize=65536)
    def winner(actions):
        counts=[0]*10
        for v in actions:
            counts[v-1]+=1
        return int(win_from_fourth(target,tuple(counts),remaining))

    def total():
        return sum(weight*winner(tuple(
            options[s][indices[s]][current[s][indices[s]]] for s in range(5)))
            for indices,weight in worlds)
    before=total()
    if before!=old_info[2]:
        raise AssertionError(("H232 H216 exact score mismatch",before,old_info))
    pair_moves=0
    # Monotone, bounded deterministic 2-opt search, lexicographic tie-breaking.
    for _step in range(MAX_PAIR_MOVES):
        gain,a,b=best_two_flip(worlds,options,current,winner)
        if gain<=0:
            break
        old=total()
        for s,ix in (a,b):
            current[s][ix]=1-current[s][ix]
        new=total()
        if new-old!=gain:
            raise AssertionError(("H232 pair interaction accounting bug",
                                  old,new,gain,a,b))
        pair_moves+=1
    after=total()
    if not 0<=before<=after<=mass:
        raise AssertionError("H232 public weighted score regressed")
    tables=tuple({pair:pair[current[seat][ix]]
                  for ix,pair in enumerate(options[seat])}
                 for seat in range(5))
    return tables,mass,(len(worlds),before,after,pair_moves)


@dataclass(frozen=True)
class H232FivePairSynergy:
    def __call__(self,hand,target,history,seat,rng):
        original=H216FivePortfolio()(hand,target,history,seat,rng)
        if len(history)!=4 or len(hand)!=2:
            return original
        tables,mass,diag=h232_five_plan(tuple(history))
        if not tables:
            return original
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H232 excludes actual own pair",seat,own))
        move=tables[seat][own]
        if move not in hand:
            raise AssertionError("H232 illegal physical move")
        return move


def cohort(start,n=COUNT,audit=5):
    if start not in STARTS or not 2<=n<=COUNT or not 0<=audit<=n:
        raise ValueError("H232 allows only preregistered FIVE cohorts")
    arms={"H216":H216FivePortfolio(),"H232":H232FivePairSynergy()}
    wins={name:bytearray(n) for name in arms}
    stats=Counter()
    witness={}
    for k in range(n):
        seed=start+k
        physical=deal(5,Random(seed))
        assert tuple(map(len,physical))==(6,)*5
        traces={}
        for name,policy in arms.items():
            won,history=play(physical,policy,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            wins[name][k]=int(won)
            traces[name]=history
            assert (independent_replay(physical,history)>10)==won
            for round_number,(_before,moves,_after) in enumerate(history):
                assert tuple(s for s,_v in moves)==tuple(range(5))
        if traces["H216"][:4]!=traces["H232"][:4]:
            raise AssertionError("H232 unexpectedly altered H216 opening")
        if len(traces["H216"])>4:
            public=tuple(traces["H216"][:4])
            tables,mass,(world_count,old,new,moves)=h232_five_plan(public)
            stats["eligible"]+=int(bool(tables))
            stats["fallback"]+=int(not bool(tables))
            stats["pair_moves"]+=moves
            stats["strict_model_gain"]+=int(new>old)
            if k<audit and tables:
                residual=[list(h) for h in physical]
                for _t,public_moves,_a in public:
                    for s,v in public_moves:
                        residual[s].remove(v)
                for s in range(5):
                    own=tuple(sorted(residual[s]))
                    assert own in tables[s]
                    assert dict(traces["H232"][4][1])[s]==tables[s][own]
        stats["changed_trace"]+=int(traces["H216"]!=traces["H232"])
        if wins["H232"][k] and not wins["H216"][k]:
            witness.setdefault("rescue",seed)
        if wins["H216"][k] and not wins["H232"][k]:
            witness.setdefault("regression",seed)
        if (k+1)%100==0:
            print("H232_PROGRESS",start,k+1,
                  {name:sum(v) for name,v in wins.items()},flush=True)
    rescue=sum(int(x and not y) for x,y in zip(wins["H232"],wins["H216"]))
    regress=sum(int(x and not y) for x,y in zip(wins["H216"],wins["H232"]))
    print("H232_COMPLETE",start,n,"actual_wins",
          {name:sum(v) for name,v in wins.items()},
          "rescues",rescue,"regressions",regress,
          "exact_p",exact_paired_p(rescue,regress),
          "stats",dict(stats),"witnesses",witness,flush=True)
    return wins


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int,choices=STARTS)
    parser.add_argument("count",type=int,nargs="?",default=COUNT)
    args=parser.parse_args()
    cohort(args.start,args.count)
