"""H346 prospectively frozen paired first-reveal COUNT-1 census, 4/5/6.

NOT a whole-game trial. Compares H345 restricted exact first-rank election
against each qualified true original-deck champion's actual first public row.
Policies only see their own private cards, seat, public target1, empty history.
No newly trained codebook, no opponent-hidden-hand consultation, no postdeal talk.
"""
import argparse
import json
from collections import Counter
from math import sqrt
from random import Random

from game import deal
from standard_champions import champion_standard
from h345_first_rank_occupancy_optimum import CAPS

STARTS={4:(13461000000,13462000000),
        5:(13561000000,13562000000),
        6:(13661000000,13662000000)}
N=5000


def controlled_rank1_choice(hand,seat,mode):
    ones=hand.count(1)
    assert ones in (0,1,2,3)
    if mode=="H345_nominee_majority":
        elect=ones>=2 or (ones==1 and seat==0)
    elif mode=="H344_safe_nominee":
        elect=(ones>=1 and seat==0) or ones==3
    elif mode=="all_private_majority":
        elect=ones>=2
    elif mode=="SIX_two_nominees":
        elect=ones>=2 or (ones==1 and seat in (0,1))
    else:
        raise ValueError(mode)
    if elect:
        assert 1 in hand
        return 1
    # The actual non-target filler is irrelevant to whether rank 1 counts;
    # this is an own-hand legal witness to playable first-round decisions.
    other=tuple(v for v in hand if v!=1)
    assert other
    return min(other)


def paired_halfwidth(x,y,n):
    d=(x-y)/n
    variance=((x+y)/n-d*d)*n/(n-1)
    return 1.96*sqrt(max(0.0,variance)/n)


def cohort(players,start,count=N):
    if players not in STARTS or start not in STARTS[players] or not 2<=count<=N:
        raise ValueError("Only prospective original-deck first-round cohorts")
    champion=champion_standard(players)
    names=["champion","H345_nominee_majority","H344_safe_nominee",
           "all_private_majority"]
    if players==6:
        names.append("SIX_two_nominees")
    stats=Counter()
    first={}
    for i in range(count):
        seed=start+i
        physical=deal(players,Random(seed))
        assert tuple(map(len,physical))==CAPS[players]
        assert sum(h.count(1) for h in physical)==3
        # Same one-card original game policy call ordering and deterministic RNG.
        rng=Random(seed+10000000)
        champ_moves=tuple(champion(tuple(hand),1,(),seat,rng)
                          for seat,hand in enumerate(physical))
        actual={}
        for name in names:
            moves=champ_moves if name=="champion" else tuple(
                controlled_rank1_choice(hand,seat,name)
                for seat,hand in enumerate(physical))
            assert len(moves)==players
            assert all(isinstance(v,int) and v in hand
                       for hand,v in zip(physical,moves))
            num=sum(v==1 for v in moves)
            assert 0<=num<=3
            actual[name]=(num==1)
            stats[name+"_rank1_counted"]+=int(num==1)
            stats[name+"_rank1_zero"]+=int(num==0)
            stats[name+"_rank1_double"]+=int(num==2)
            stats[name+"_rank1_triple_doom"]+=int(num==3)
            if num==3:
                first.setdefault(name+"_first_irreversible_rank1_doom",seed)
        for name in names[1:]:
            win=actual[name]
            base=actual["champion"]
            stats[name+"_vs_champion_rescue"]+=int(win and not base)
            stats[name+"_vs_champion_regression"]+=int(base and not win)
            if win and not base:
                first.setdefault(name+"_vs_champion_rescue",seed)
            if base and not win:
                first.setdefault(name+"_vs_champion_regression",seed)
        stats["physical_original_deals"]+=1
        if (i+1)%1000==0:
            print("H346_PROGRESS",players,start,i+1,
                  {k:stats[k+"_rank1_counted"] for k in names},flush=True)
    result={"players":players,"start":start,"deals":count,
            "only_first_simultaneous_reveal":True,
            "real_complete_game_wins":False,
            "correct_original_seat_sizes":list(CAPS[players]),
            "predeal_target":1,"no_hidden_opponent_cards":True,
            "counts":dict(sorted(stats.items())),
            "paired_vs_champion":{
                name:{"rescues":stats[name+"_vs_champion_rescue"],
                      "regressions":stats[name+"_vs_champion_regression"],
                      "difference_pp":100*(stats[name+"_rank1_counted"]-
                                            stats["champion_rank1_counted"])/count,
                      "approx_95_halfwidth_pp":100*paired_halfwidth(
                          stats[name+"_vs_champion_rescue"],
                          stats[name+"_vs_champion_regression"],count)}
                for name in names[1:]},
            "first_witnesses":first}
    print("H346_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("players",type=int,choices=STARTS)
    a.add_argument("start",type=int)
    a.add_argument("deals",nargs="?",type=int,default=N)
    v=a.parse_args()
    cohort(v.players,v.start,v.deals)
