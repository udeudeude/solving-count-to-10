"""Exact deterministic decentralized policy optimum for 3-values toy game.

K=3: every player starts with 3 cards; two distinct values are
compulsory if available. The only discretionary move occurs when a hand
contains (1,2,3), when its owner chooses 2 of those 3. All other plays
are forced (even in later rounds), so a full deterministic strategy is
completely determined by three role-specific first-round pair choices.
Enumerate all 3^3 possible prearranged conventions, weight all deals
exactly, without exposing hidden information to policies.
"""
from itertools import product
from collections import Counter
from reduced_exact import hand_partitions,apply,omniscient_win

PAIRS=((1,2),(1,3),(2,3))

def run_convention(hands,choices_by_player):
    state=hands
    target=1
    while target<=3 and any(state):
        actions=[]
        for player,hand in enumerate(state):
            distinct=sorted(set(hand))
            if len(distinct)==3:
                assert tuple(distinct)==(1,2,3)
                actions.append(PAIRS[choices_by_player[player]])
            else:
                actions.append(tuple(distinct))
        state,target=apply(state,target,actions,3)
    return target>3

def main():
    rows=list(hand_partitions(3))
    scores=[]
    for convention in product(range(3),repeat=3):
        success=sum(weight*run_convention(hands,convention) for hands,weight in rows)
        scores.append((success,convention))
    scores.sort(reverse=True)
    total=sum(w for _,w in rows)
    upper=sum(w*omniscient_win(h,1,3) for h,w in rows)
    print('Balanced three-player, values 1..3, exactly three copies each')
    print('Deals',total,'centralized oracle',upper)
    print('27 possible deterministic decentralized conventions examined')
    for w,choice in scores[:10]:
        print('wins',w,'/',total,'=',round(100*w/total,4),'%',
              'role-pair choices',tuple(PAIRS[i] for i in choice))
    print('minimum',scores[-1])
    return scores

if __name__=='__main__': main()
