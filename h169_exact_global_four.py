"""H169: EXACT globally optimal two-seat final codebook in FOUR STANDARD.

The first 6 rounds are unchanged frozen H154. With original 8/8/7/7
hands, after six rounds only seats 0/1 have a genuine private choice; seats
2/3 have one card and their next action is forced. There are at most
choose(6,2)=15 possible private pair types per choice seat. Exhaustively
enumerate the smaller side's entire public contingency table and derive the
other side's exact integer-mass best response. This is the global decentralized
terminal optimum for the fixed H154 public opening, not a heuristic.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h128_four_true_prior import compatible, subtract, weight_of_world, winner
from h153_duplicate_reserve import DuplicateReserveFanout
from h154_reserve_four import H154ReserveFour, reserve_four_plan
from h165_joint_codebook_six import paired
from h168_block_codebook_six import solve_bipartite

MODE = "reserve_triple_near"


@lru_cache(maxsize=256)
def optimal_four_plan(history):
    """(public 0/1 own-pair tables, exact posterior statistics)."""
    history=tuple(history)
    if len(history)!=6 or any(
        tuple(s for s,_ in moves)!=(0,1,2,3) for _,moves,_ in history):
        raise ValueError("six fully attributed FOUR rounds required")
    base,reference=reserve_four_plan(history,MODE,2)
    shown=Counter(v for _,moves,_ in history for _,v in moves)
    remaining=tuple(3-shown[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=6:
        raise AssertionError("not six original remaining cards")
    possible_pairs=tuple(p for p in
        combinations_with_replacement(range(1,11),2)
        if subtract(remaining,p) is not None)
    possible_singles=tuple((v,) for v in range(1,11)
                           if remaining[v-1]>0)
    opener=DuplicateReserveFanout(4,MODE)
    allowed=tuple(tuple(p for p in
        (possible_pairs if seat<2 else possible_singles)
        if compatible(history,seat,p,opener)) for seat in range(4))
    if any(not x for x in allowed):
        raise AssertionError("H154 private support unexpectedly empty")

    worlds=[]
    for h0 in allowed[0]:
        left0=subtract(remaining,h0)
        for h1 in allowed[1]:
            left1=subtract(left0,h1)
            if left1 is None:continue
            for h2 in allowed[2]:
                left2=subtract(left1,h2)
                if left2 is None:continue
                for h3 in allowed[3]:
                    left3=subtract(left2,h3)
                    if left3 is None or any(left3):continue
                    hands=(h0,h1,h2,h3)
                    weight=weight_of_world(
                        history,hands,remaining,"initial")
                    if weight<=0:
                        raise AssertionError("invalid original-deal weight")
                    worlds.append((hands,weight))
    if not worlds:
        raise AssertionError("public H154 prefix has no original physical worlds")
    if len(worlds)!=reference[3]:
        raise AssertionError("independent H154 compatible-world count changed")
    mass=sum(weight for _h,weight in worlds)
    if mass!=reference[2]:
        raise AssertionError("independent H154 original-deal mass changed")

    singles=defaultdict(int)
    interactions=defaultdict(int)
    baseline=0
    target=history[-1][2]
    for (h0,h1,h2,h3),weight in worlds:
        first=base[0][h0]
        second=base[1][h1]
        score=winner(target,h0,h1,h2,h3,first,second)
        baseline+=weight*score
        a=(0,h0);b=(1,h1)
        flipped_a=h0[1] if first==h0[0] else h0[0]
        flipped_b=h1[1] if second==h1[0] else h1[0]
        changed_a=winner(target,h0,h1,h2,h3,flipped_a,second)
        changed_b=winner(target,h0,h1,h2,h3,first,flipped_b)
        if h0[0]!=h0[1]:
            singles[a]+=weight*(changed_a-score)
        if h1[0]!=h1[1]:
            singles[b]+=weight*(changed_b-score)
        if h0[0]!=h0[1] and h1[0]!=h1[1]:
            both=winner(target,h0,h1,h2,h3,flipped_a,flipped_b)
            interactions[(a,b)]+=weight*(
                both-changed_a-changed_b+score)
    if baseline!=reference[1]:
        raise AssertionError(("H154 expected score mismatch",
                              baseline,reference[1]))
    if len(singles)>30 or any(
        sum(k[0]==seat for k in singles)>15 for seat in (0,1)):
        raise AssertionError("violated 6-card pair-type upper bound")
    changed,gain,search=solve_bipartite(
        singles,interactions,seats=2,max_bits=15)
    if search["truncated_pairs"]!=0 or search["exact_pairs"]!=1:
        raise AssertionError("FOUR exact full two-seat search was truncated")
    tables={seat:dict(base[seat]) for seat in (0,1)}
    for seat,pair in changed:
        pick=tables[seat][pair]
        tables[seat][pair]=pair[1] if pick==pair[0] else pair[0]
    after=sum(weight*winner(
            target,h[0],h[1],h[2],h[3],
            tables[0][h[0]],tables[1][h[1]])
            for h,weight in worlds)
    if after!=baseline+gain or not 0<=baseline<=after<=mass:
        raise AssertionError(("global FOUR codebook score discrepancy",
                              baseline,after,gain,mass))
    return tables,{"worlds":len(worlds),"mass":mass,
                   "h154":baseline,"h169":after,"gain":gain,
                   "flipped_entries":len(changed),
                   "global_two_seat_optimum":True}


@dataclass(frozen=True)
class H169GlobalFour:
    """Legal public precommitted terminal codebook, private own-pair lookup."""
    def __call__(self,hand,target,history,player,rng):
        original=H154ReserveFour(MODE,2)(
            hand,target,history,player,rng)
        if len(history)!=6 or player not in (0,1) or len(hand)!=2:
            return original
        tables,_stats=optimal_four_plan(tuple(history))
        own=tuple(sorted(hand))
        if own not in tables[player] or tables[player][own] not in hand:
            raise AssertionError("H169 own residual pair absent from public plan")
        return tables[player][own]


def cohort(start,n,audit=6):
    if n<2 or not 0<=audit<=n:
        raise ValueError("valid n>=2 and replay audit required")
    old=H154ReserveFour(MODE,2)
    new=H169GlobalFour()
    outcomes={"H154":bytearray(n),"H169":bytearray(n)}
    witnesses={}
    measured=0;gained=0;mass_gain=0.0
    for i in range(n):
        seed=start+i
        physical=deal(4,Random(seed))
        assert tuple(map(len,physical))==(8,8,7,7)
        oldwin,oldtrace=play(physical,old,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
        newwin,newtrace=play(physical,new,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
        outcomes["H154"][i]=oldwin
        outcomes["H169"][i]=newwin
        assert oldtrace[:6]==newtrace[:6],seed
        if i<audit or oldwin!=newwin:
            for win,trace in ((oldwin,oldtrace),(newwin,newtrace)):
                assert (independent_replay(physical,trace)>10)==win
                assert all(tuple(s for s,_ in moves)==(
                    (0,1,2,3) if r<7 else (0,1))
                    for r,(_,moves,_) in enumerate(trace))
        if len(oldtrace)>6:
            tables,stat=optimal_four_plan(tuple(oldtrace[:6]))
            measured+=1
            gained+=int(stat["gain"]>0)
            mass_gain+=stat["gain"]/stat["mass"]
            if stat["gain"]>0:
                witnesses.setdefault("conditional_improvement",seed)
            if i<audit:
                residual=[list(hand) for hand in physical]
                for _,moves,_ in oldtrace[:6]:
                    for s,v in moves:residual[s].remove(v)
                for seat in (0,1):
                    own=tuple(sorted(residual[seat]))
                    assert own in tables[seat] and tables[seat][own] in own
        if not oldwin and newwin:
            witnesses.setdefault("rescue",seed)
        if oldwin and not newwin:
            witnesses.setdefault("regression",seed)
        if (i+1)%50==0:
            print("H169_PROGRESS",start,i+1,
                  {k:sum(v) for k,v in outcomes.items()},
                  "measured",measured,"positive_expected",gained,
                  flush=True)
    rescue,regression,delta,half=paired(
        outcomes["H154"],outcomes["H169"])
    result={"start":start,"count":n,
        "wins":{k:sum(v) for k,v in outcomes.items()},
        "rescues":rescue,"regressions":regression,
        "delta_pp":delta,"approx_half95_pp":half,
        "eligible_prefixes":measured,"positive_exact_prefixes":gained,
        "avg_conditional_gain_measured_pp":
            100*mass_gain/max(1,measured),
        "avg_conditional_gain_all_deals_pp":100*mass_gain/n,
        "witnesses":witnesses}
    print("H169_FOUR",result,flush=True)
    return result


if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("count",type=int)
    ap.add_argument("--audit",type=int,default=6)
    args=ap.parse_args()
    cohort(args.start,args.count,args.audit)
