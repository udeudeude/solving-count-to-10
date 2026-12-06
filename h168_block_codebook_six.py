"""H168: public bilateral *block* codebook optimization for SIX STANDARD.

Exact original labeled-deal posterior, one card per active seat, identical H126
opening. Live policies see only own pair and publicly attributable past plays.

With all but two seat contingent tables fixed, payoff is bipartite multilinear:
G(X,Y) = sum(d[x] for x in X) + sum(d[y] for y in Y)
       + sum(I[x,y] for x in X for y in Y).
For a fixed subset X, optimal Y contains all positive conditional marginals.
Enumerating all X is exact when its entire codebook has <= MAX_BITS entries;
larger sets are explicitly restricted, not mislabeled exact.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import factorial, prod
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h122_physical_posterior_six import CorrectedTeamSix
from h165_joint_codebook_six import H165JointSix, choose_pair, paired
from standard_champions import pre_h126_six

CAP = 10000
MAX_BITS = 12


def solve_bipartite(singles, interactions, seats=6, max_bits=MAX_BITS):
    """Maximize gains from changes in AT MOST two distinct seat codebooks.

    All coefficients are signed INTEGER labeled-deal payoff deltas.
    Return (keys-to-flip, gain, diagnostics). Strict improvements only.
    """
    if seats < 2 or max_bits < 0:
        raise ValueError("invalid block-search dimensions")
    keys = sorted(singles)
    if any(k[0] < 0 or k[0] >= seats for k in keys):
        raise ValueError("invalid information-set seat")
    if any(a >= b or a not in singles or b not in singles
           for a,b in interactions):
        raise ValueError("interaction keys must be ordered known entries")
    def interaction(a, b):
        return interactions.get((a,b) if a < b else (b,a), 0)

    best_keys = ()
    best_gain = 0
    exact_pairs = 0
    truncated_pairs = 0
    for seat_i, seat_j in combinations(range(seats),2):
        left = [k for k in keys if k[0] == seat_i]
        right = [k for k in keys if k[0] == seat_j]
        # Zero-only entries cannot change the objective, nor the result.
        left = [k for k in left if singles[k] or
                any(interaction(k,t) for t in right)]
        right = [k for k in right if singles[k] or
                 any(interaction(k,t) for t in left)]
        if len(left) > len(right):
            left,right = right,left
        if len(left) > max_bits:
            truncated_pairs += 1
            left = sorted(left, key=lambda k: (
                -abs(singles[k])-sum(abs(interaction(k,t)) for t in right),
                k))[:max_bits]
            left.sort()
        else:
            exact_pairs += 1
        # All OTHER-seat bits are still free. For fixed left subset,
        # each has an independent optimal sign, so no 2^len(right) search.
        for mask in range(1 << len(left)):
            chosen = tuple(k for b,k in enumerate(left) if mask & (1 << b))
            gain = sum(singles[k] for k in chosen)
            other = []
            for k in right:
                conditional = singles[k] + sum(interaction(k,t) for t in chosen)
                if conditional > 0:
                    gain += conditional
                    other.append(k)
            flip = tuple(sorted(chosen + tuple(other)))
            if gain > best_gain:
                best_gain, best_keys = gain, flip

    # The H165 exact best single-entry-per-seat move is our explicit floor.
    # If a truncated search excluded its entries, retain it unconditionally.
    chosen_pair, h165_gain, _strict = choose_pair(
        singles, {pair:value for pair,value in interactions.items()})
    if h165_gain > best_gain:
        best_keys, best_gain = chosen_pair, h165_gain
    return tuple(best_keys), best_gain, {
        "exact_pairs": exact_pairs, "truncated_pairs": truncated_pairs,
        "h165_gain": h165_gain, "changed_entries": len(best_keys),
        "better_than_h165": best_gain > h165_gain
    }


@lru_cache(maxsize=128)
def block_plan(history):
    """Public H168 tables and exact ORIGINAL 30-card prior mass."""
    history = tuple(history)
    base, mass, frozen = exact_public_team_plan_six(
        history,CAP,2,"forward","h116","initial")
    if not base:
        return (),0,{"status":"skipped","worlds":frozen[0]}
    target = history[-1][2]
    used = Counter(v for _,moves,_ in history for _,v in moves)
    remaining = tuple(3-used[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=12:
        raise AssertionError("original 30-card conservation failed")
    possible = candidate_pairs([v for v in range(1,11)
                                for _ in range(remaining[v-1])])
    opener = pre_h126_six()
    options = tuple(tuple(p for p in possible if prior_play_compatible(
                opener,p,history,s)) for s in range(6))
    if any(set(options[s])!=set(base[s]) for s in range(6)):
        raise AssertionError("H126 original-deal posterior support mismatch")

    observed = [Counter(v for _,moves,_ in history for s,v in moves
                        if s==seat) for seat in range(6)]
    denominators = tuple({pair:prod(
        factorial(observed[s][v]+pair.count(v)) for v in range(1,11))
        for pair in options[s]} for s in range(6))
    worlds = []
    selected = [None]*6

    def visit(seat,left,denominator):
        if seat==6:
            if any(left) or (6**10)%denominator:
                raise AssertionError("invalid labeled-deal posterior mass")
            worlds.append((tuple(selected),(6**10)//denominator))
            return
        for pair in options[seat]:
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            reduced=list(left)
            reduced[a]-=1
            reduced[b]-=1
            selected[seat]=pair
            visit(seat+1,tuple(reduced),
                  denominator*denominators[seat][pair])
    visit(0,remaining,1)
    if len(worlds)!=frozen[0] or sum(w for _,w in worlds)!=mass:
        raise AssertionError("independent H126 rank-world or mass mismatch")

    @lru_cache(maxsize=120000)
    def winner(actions):
        counts=[0]*10
        for a in actions:counts[a-1]+=1
        return int(win_from_fourth(target,tuple(counts),remaining))

    singles=defaultdict(int)
    interactions=defaultdict(int)
    baseline=0
    for held,weight in worlds:
        acts=tuple(base[s][pair] for s,pair in enumerate(held))
        result=winner(acts)
        baseline+=weight*result
        alternatives={}
        for seat,pair in enumerate(held):
            if pair[0]==pair[1]:
                continue
            key=(seat,pair)
            swap=pair[1] if acts[seat]==pair[0] else pair[0]
            revised=list(acts); revised[seat]=swap
            score=winner(tuple(revised))
            singles[key]+=weight*(score-result)
            alternatives[seat]=(key,swap,score)
        for i,j in combinations(alternatives,2):
            key_i,swap_i,one_i=alternatives[i]
            key_j,swap_j,one_j=alternatives[j]
            revised=list(acts)
            revised[i]=swap_i; revised[j]=swap_j
            interactions[(key_i,key_j)]+=weight*(
                winner(tuple(revised))-one_i-one_j+result)
    if baseline!=frozen[2]:
        raise AssertionError("posterior H126 score mismatch")
    keys,gain,search=solve_bipartite(singles,interactions)
    changed=[dict(table) for table in base]
    for seat,pair in keys:
        original=changed[seat][pair]
        changed[seat][pair]=pair[1] if original==pair[0] else pair[0]

    # Re-evaluate every world, independently of the coefficient algebra.
    full_score=sum(weight*winner(tuple(changed[s][p]
                         for s,p in enumerate(held))) for held,weight in worlds)
    if full_score != baseline+gain or full_score < baseline:
        raise AssertionError(("block expected-payoff recomputation failed",
                              full_score,baseline,gain))
    return tuple(changed),mass,{
        "status":"measured","worlds":len(worlds),
        "score_h126":baseline,"score_h168":full_score,
        "gain":gain,**search
    }


@dataclass(frozen=True)
class H168BlockSix:
    """One-card live policy; every fourth-round plan publicly precomputed."""
    def __call__(self,hand,target,history,player,rng):
        standard=CorrectedTeamSix(CAP,False,2)
        original=standard(hand,target,history,player,rng)
        if len(history)!=3 or len(hand)!=2:
            return original
        tables,_mass,_stats=block_plan(tuple(history))
        if not tables:
            return original
        pair=tuple(sorted(hand))
        if pair not in tables[player] or tables[player][pair] not in pair:
            raise AssertionError("H168 cannot consult unavailable private cards")
        return tables[player][pair]


def cohort(start,n,audit=6):
    if n<2 or not 0<=audit<=n:
        raise ValueError("cohort must contain two deals and bounded audits")
    policies={"H126":CorrectedTeamSix(CAP,False,2),
              "H165":H165JointSix(),"H168":H168BlockSix()}
    outcome={name:bytearray(n) for name in policies}
    census=Counter()
    witnesses={}
    weighted_improvement=[]
    for index in range(n):
        seed=start+index
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        transcripts={}
        for name,policy in policies.items():
            win,trace=play(hands,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            outcome[name][index]=win
            transcripts[name]=trace
            if index<audit or win!=outcome["H126"][index]:
                assert (independent_replay(hands,trace)>10)==win,(seed,name)
                assert all(tuple(seat for seat,_ in moves)==tuple(range(6))
                           for _,moves,_ in trace),(seed,name)
        prefix=transcripts["H126"][:3]
        assert transcripts["H165"][:3]==prefix
        assert transcripts["H168"][:3]==prefix
        if len(transcripts["H126"])>=4:
            tables,mass,stats=block_plan(tuple(prefix))
            census[stats["status"]]+=1
            if tables:
                assert stats["gain"]>=stats["h165_gain"]>=0
                census["strict_block_better"]+=int(stats["better_than_h165"])
                census["positive_block"]+=int(stats["gain"]>0)
                census["truncated_public_states"]+=int(
                    stats["truncated_pairs"]>0)
                census["total_search_pairs"]+=stats["exact_pairs"]+stats["truncated_pairs"]
                weighted_improvement.append((stats["gain"]/mass,
                                              stats["h165_gain"]/mass))
                if stats["better_than_h165"]:
                    witnesses.setdefault("block_better_conditional",seed)
                if index<audit:
                    residual=[list(h) for h in hands]
                    for _,moves,_ in prefix:
                        for s,v in moves:residual[s].remove(v)
                    for s,hand in enumerate(residual):
                        own=tuple(sorted(hand))
                        assert own in tables[s] and tables[s][own] in own
        for name in ("H165","H168"):
            if outcome[name][index] and not outcome["H126"][index]:
                witnesses.setdefault(name+"_rescue",seed)
            if not outcome[name][index] and outcome["H126"][index]:
                witnesses.setdefault(name+"_regression",seed)
        if (index+1)%40==0:
            print("H168_PROGRESS",start,index+1,
                  {key:sum(value) for key,value in outcome.items()},
                  dict(census),flush=True)
    result={"start":start,"count":n,
        "wins":{name:sum(a) for name,a in outcome.items()},
        "paired":{name:dict(zip(
            ("rescues","regressions","delta_pp","half95_pp"),
            paired(outcome["H126"],outcome[name])))
            for name in ("H165","H168")},
        "census":dict(census),"witnesses":witnesses,
        "mean_exact_gain_measured_pp":{
            "H168":100*sum(x for x,_ in weighted_improvement)/
                       max(1,len(weighted_improvement)),
            "H165":100*sum(x for _,x in weighted_improvement)/
                       max(1,len(weighted_improvement))},
        "mean_exact_gain_all_deals_pp":{
            "H168":100*sum(x for x,_ in weighted_improvement)/n,
            "H165":100*sum(x for _,x in weighted_improvement)/n}}
    print("H168_SIX",result,flush=True)
    return result


if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("count",type=int)
    ap.add_argument("--audit",type=int,default=6)
    args=ap.parse_args()
    cohort(args.start,args.count,args.audit)
