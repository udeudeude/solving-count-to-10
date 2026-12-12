"""H580 negative controls: use stronger H579 oracle for all rejected deals.

Offline full-hand mathematical certificates only, never playable protocols.
"""
from random import Random
from h579_balanced_backbone import construct as prior_construct, deal
from h580_rank_window_certificate import find_cap3_representatives
from game import play


def audit(players, trials=30000, seed=20580000000):
    excluded=rescue=failure=0
    examples=[]
    for i in range(trials):
        hands=deal(players,seed+i)
        if find_cap3_representatives(hands) is not None:
            continue
        excluded+=1
        witness=prior_construct(hands)
        if witness is None:
            failure+=1
            if len(examples)<3:examples.append({'seed':seed+i,'reason':'H579 no certificate'})
            continue
        rows=witness['rows']
        def open_hand_oracle(hand,target,history,seat,rng):
            return rows[len(history)][seat]
        won,history=play(hands,open_hand_oracle,Random(0),trace=True,cards_per_turn=1)
        assert won and len(history)<=11-players
        rescue+=1
    return dict(players=players,trials=trials,seed=seed,
                h580_exclusions=excluded,full_original_h579_rescues=rescue,
                not_certified=failure,examples=examples)

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser()
    p.add_argument('--players',type=int,choices=(4,5),required=True)
    p.add_argument('--trials',type=int,default=30000)
    p.add_argument('--seed',type=int,default=20580000000)
    a=p.parse_args()
    print(json.dumps(audit(a.players,a.trials,a.seed),sort_keys=True))
