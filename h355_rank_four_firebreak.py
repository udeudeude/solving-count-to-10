"""H355: exact-nominee FOUR/FIVE/SIX legal first-row and full-game falsifier.

Two independent original-shuffled 10,000-deal DEVELOPMENT blocks per player
count. The first-row chart uses only own cards and predeal public nominees.
Complete games use the SAME fixed simple non-Bayesian continuation in every arm,
never a mismatched previous-champion posterior. Those weak full-game arms are
causal controls, NOT champion challengers. No virgin holdouts.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play, lowest_useful
from final_round_reservation import independent_replay
from h352_three_rank_exact import CAPACITIES

# FOUR uses H353's globally best first-three exact chart.
# FIVE/SIX use H352's best equal-seat first-three chart.
ROLES = {4:(2,0,(1,2),3), 5:(0,1,(2,3),4), 6:(0,1,(2,3),4)}
MODES = ("baseline_min4", "idle_min5", "idle_cycle5", "busy_cycle5")
STARTS = {
    4: (14984000000, 14985000000),
    5: (14994000000, 14995000000),
    6: (15004000000, 15005000000),
}
GAMES=10000
FULL_GAME_LIMIT=2000


def first_card(hand, seat, players, mode):
    """Exact own-hand rule, never observes opponents' hands."""
    if players not in ROLES or mode not in MODES:
        raise ValueError("precommitted primary STANDARD chart required")
    if not 0 <= seat < players or len(hand) != CAPACITIES[players][seat]:
        raise ValueError("must be this seat's full initial physical hand")
    a,b,c,idle = ROLES[players]
    for rank, nominees in ((1,(a,)),(2,(b,)),(3,c)):
        qty=hand.count(rank)
        if qty>=2 or (qty and seat in nominees):
            return rank
    if mode=="baseline_min4":
        return min(rank for rank in hand if rank>=4)
    owner = a if mode=="busy_cycle5" else idle
    qty=hand.count(4)
    if qty>=2 or (qty and seat==owner):
        return 4
    high=tuple(rank for rank in hand if rank>=5)
    # >=5 physical cards, four lower rank species; if no 5+ card,
    # some lower rank is duplicated and would already have been claimed.
    if not high:
        raise AssertionError(("pigeonhole violation",players,seat,hand))
    if mode=="idle_min5":
        return min(high)
    return min(high,key=lambda rank:((rank-5-seat)%6,rank))


class OpeningThenNaive:
    """Controlled future reference: identical own-hand lowest-useful choice."""
    def __init__(self,players,mode):
        self.players=players
        self.mode=mode

    def __call__(self,hand,target,history,seat,rng):
        if not history:
            return first_card(hand,seat,self.players,self.mode)
        return lowest_useful(hand,target,history,seat,rng)


def exact_p(a,b):
    n=a+b
    return min(1.0,2*sum(comb(n,i) for i in range(min(a,b)+1))/2**n) if n else 1.0


def cohort(players,start,games=GAMES,full_games=FULL_GAME_LIMIT):
    if (players not in STARTS or start not in STARTS[players]
            or not 2<=games<=GAMES or not 0<=full_games<=games):
        raise ValueError("frozen H355 original STANDARD development only")
    totals=Counter()
    witnesses={}
    policies={mode:OpeningThenNaive(players,mode) for mode in MODES}
    for i in range(games):
        seed=start+i
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==CAPACITIES[players]
        assert Counter(v for hand in hands for v in hand)==Counter(
            {v:3 for v in range(1,11)})
        first={}
        for mode in MODES:
            choices=tuple((seat,first_card(tuple(hand),seat,players,mode))
                          for seat,hand in enumerate(hands))
            assert tuple(seat for seat,_ in choices)==tuple(range(players))
            assert all(value in hands[seat] for seat,value in choices)
            counts=Counter(value for _,value in choices)
            after=1
            while after<=10 and counts[after]==1:
                after+=1
            assert independent_replay(hands,((1,choices,after),))==after
            first[mode]=(counts,after,choices)
            for rank in range(1,5):
                totals[f"{mode}_through{rank}"]+=int(after>rank)
            for rank in range(4,11):
                totals[f"{mode}_rank{rank}_triple"]+=int(counts[rank]==3)
            totals[f"{mode}_any_rank_triple"]+=int(
                any(counts[rank]==3 for rank in range(1,11)))
            if counts[4]==3:
                witnesses.setdefault(f"{mode}_rank4_triple",seed)
        base=first["baseline_min4"][1]
        protected=first["idle_cycle5"][1]
        assert all(first[mode][0][r]==first["baseline_min4"][0][r]
                   for mode in MODES for r in (1,2,3))
        assert all(first[mode][0][4]<=2 for mode in MODES[1:])
        for competitor in MODES[1:]:
            earlier=first[competitor][1]
            key=competitor+"_vs_baseline_through4_"
            totals[key+"rescue"]+=int(earlier>=5 and base<5)
            totals[key+"regression"]+=int(base>=5 and earlier<5)
            if earlier>=5 and base<5:
                witnesses.setdefault(key+"rescue",seed)
            if base>=5 and earlier<5:
                witnesses.setdefault(key+"regression",seed)
        if i<full_games:
            outcomes={}
            for mode,policy in policies.items():
                won,trace=play(hands,policy,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
                assert (independent_replay(hands,trace)>10)==won
                assert len(trace)<=min(CAPACITIES[players])
                assert all(tuple(seat for seat,_ in moves)==tuple(range(players))
                           for _,moves,_ in trace)
                assert trace[0][1]==first[mode][2]
                if not won:
                    assert len(trace)==min(CAPACITIES[players])
                totals[mode+"_naive_full_wins"]+=int(won)
                outcomes[mode]=won
            for competitor in MODES[1:]:
                key=competitor+"_vs_baseline_naive_full_"
                totals[key+"rescue"]+=int(outcomes[competitor] and
                                          not outcomes["baseline_min4"])
                totals[key+"regression"]+=int(outcomes["baseline_min4"] and
                                              not outcomes[competitor])
                if outcomes[competitor] and not outcomes["baseline_min4"]:
                    witnesses.setdefault(key+"rescue",seed)
                if outcomes["baseline_min4"] and not outcomes[competitor]:
                    witnesses.setdefault(key+"regression",seed)
        totals["games"]+=1
        if (i+1)%2000==0:
            print("H355_PROGRESS",players,start,i+1,flush=True)
    paired={}
    for competitor in MODES[1:]:
        paired[competitor]={}
        for label in ("through4","naive_full"):
            prefix=competitor+"_vs_baseline_"+label+"_"
            a=totals[prefix+"rescue"];b=totals[prefix+"regression"]
            paired[competitor][label]=dict(rescue=a,regression=b,exact_p=exact_p(a,b))
    result=dict(players=players,start=start,games=games,full_games=full_games,
                rules="original 30 cards; 4/5/6 full seats and 7/6/5 rounds",
                first_row_only_metrics=True,
                full_game_continuation="same weak lowest-useful, no Bayesian posterior",
                hidden_hand_leak=False,full_physical_replay=(full_games>0),
                counts=dict(sorted(totals.items())),paired=paired,
                witnesses=witnesses)
    print("H355_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("games",nargs="?",type=int,default=GAMES)
    p.add_argument("--full-games",type=int,default=FULL_GAME_LIMIT)
    args=p.parse_args()
    cohort(args.players,args.start,args.games,args.full_games)
