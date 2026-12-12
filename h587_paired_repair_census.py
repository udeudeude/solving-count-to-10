"""H587: development-only matched original FOUR/FIVE repair complexity census.

Both algorithms share the SAME original deal, H579 counting owners and H580
chronological blocks, and both produce genuine full-information physical wins.
This is NOT a legal hidden-hand strategy experiment or a championship holdout.
"""
import argparse
import json
from collections import Counter
from h579_balanced_backbone import deal, possible_representatives
from h580_rank_window_certificate import find_short_blocks
from h586_universal_four_five import bad_seats
from h587_coupled_hall_repair import coupled_repair, optimal_repair


def census(players, seed, trials):
    defects=Counter();opt_moves=Counter();excess=Counter()
    strict_witnesses=[]
    for i in range(trials):
        hands=deal(players,seed+i)
        owners=next(possible_representatives(hands))
        times=find_short_blocks(owners,players)
        assert times is not None
        k=len(bad_seats(hands,owners,times))
        defects[k]+=1
        if k:
            greedy=coupled_repair(hands,owners,times,True)
            optimal=optimal_repair(hands,owners,times,True)
            a,b=len(greedy['transfers']),len(optimal['transfers'])
            assert b==k-len(optimal['matching']) and b<=a<=k
            opt_moves[b]+=1
            excess[a-b]+=1
            if a>b and len(strict_witnesses)<3:
                strict_witnesses.append({'seed':seed+i,'hands':hands,
                  'initial_owners':owners,'times':times,
                  'greedy_transfers':greedy['transfers'],
                  'optimal_transfers':optimal['transfers']})
    return {'variant':'STANDARD','players':players,'seed':seed,'trials':trials,
            'initial_bad_seats':dict(sorted(defects.items())),
            'optimum_transfers_conditional_on_bad':dict(sorted(opt_moves.items())),
            'greedy_minus_optimal_conditional_on_bad':dict(sorted(excess.items())),
            'strict_greedy_regression_witnesses':strict_witnesses}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--players',type=int,required=True,choices=(4,5))
    p.add_argument('--seed',type=int,required=True)
    p.add_argument('--trials',type=int,default=20000)
    a=p.parse_args()
    print('H587_MATCHED_REPAIR_CENSUS',json.dumps(census(a.players,a.seed,a.trials),sort_keys=True),flush=True)
