"""Frozen 2 x 30 original-deal paired champion KILLER test, no qualification.

Predeclared December 13 after the independent belief-vs-lowest development
but before ANY of these new original physical deals. Separate development
seeds; never use an untouched championship qualification deal.
This small sample can reject an enormously subchampion approach; it cannot
qualify or demonstrate a small edge over the champions.
"""
import argparse,json
from collections import Counter
from math import comb
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from campaign_belief_election import BeliefElection
from campaign_belief_election_development import PARAMS,audit

STARTS={n:(20703000000+n*100000,20703010000+n*100000)
        for n in (4,5,6)}
GAMES=30

def compare(a,b):
    r=sum(x and not y for x,y in zip(a,b))
    l=sum(y and not x for x,y in zip(a,b))
    m=r+l
    p=min(1.,2.*sum(comb(m,j) for j in
                     range(min(r,l)+1))/2**m) if m else 1.
    return dict(rescues=r,regressions=l,delta_pp=100*(r-l)/len(a),
                exact_two_sided_p=p)

def cohort(n,start,games=GAMES):
    assert n in STARTS and start in STARTS[n] and games==GAMES
    flags={name:bytearray() for name in ('H_champion','belief_election')}
    first={}
    for i in range(games):
        seed=start+i
        original=deal(n,Random(seed))
        arms={'H_champion':champion_standard(n),
              'belief_election':BeliefElection(n,**PARAMS[n])}
        for name,policy in arms.items():
            won,hist=play(original,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            audit(original,hist,won,n)
            assert (independent_replay(original,hist)>10)==won
            flags[name].append(int(won))
            if won and name=='belief_election':
                first.setdefault('first_belief_win',seed)
            if not won and name=='H_champion':
                first.setdefault('first_champion_loss',seed)
    result=dict(players=n,start=start,games=games,
        wins={key:sum(val) for key,val in flags.items()},
        paired_belief_vs_champion=compare(
            flags['belief_election'],flags['H_champion']),
        flags_hex={key:bytes(val).hex() for key,val in flags.items()},
        original_30_card_full_games_verified=True,
        independently_replayed_every_game=True,
        untouched_championship_holds_used=False,first_witnesses=first)
    print('BELIEF_CHAMPION_KILLER '+json.dumps(result,sort_keys=True),
          flush=True)
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--players',type=int,required=True,choices=[4,5,6])
    args=parser.parse_args()
    for start in STARTS[args.players]:
        cohort(args.players,start)
