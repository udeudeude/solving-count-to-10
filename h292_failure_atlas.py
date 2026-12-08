"""H292 retrospective physical failure atlas, NEVER a live hidden-hand policy.

Uses actual full dealt hands only for OFFLINE forensic diagnosis. No opponent
hand is supplied to the own-hand-only H292 or champion callbacks.
"""
import json
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h186_count_certificate_standard import CountCertificateCharter
from h292_dual_opening import H292DualOpening,SIZES

WITNESSES={
    4:(2036920129,2036920106,2036920102,2036920133),
    5:(2037920100,2037920101,2037921106,2037921100),
    6:(2038920186,2038920155,2038920100,2038920105),
}

def analyze(players,seed):
    hands=deal(players,Random(seed))
    assert tuple(map(len,hands))==SIZES[players]
    rules={'champion':champion_standard(players),
           'same_tail':CountCertificateCharter(
               players,'count_first_certificate'),
           'dual':H292DualOpening(players)}
    outcomes={}
    for name,rule in rules.items():
        won,history=play(hands,rule,Random(seed+10000000),
                         trace=True,cards_per_turn=1)
        assert (independent_replay(hands,history)>10)==won
        spent=Counter()
        doomed=None
        target_path=[]
        for turn,(before,moves,after) in enumerate(history):
            assert tuple(s for s,_v in moves)==tuple(
                s for s,h in enumerate(hands) if len(h)>turn)
            spent.update(v for _,v in moves)
            target_path.append((before,after))
            erased=[v for v in range(after,11) if spent[v]==3]
            if erased and doomed is None:
                doomed={'turn':turn,'target':after,
                        'erased_ranks':erased}
        outcomes[name]={'won':won,
                        'first':[v for _,v in history[0][1]],
                        'first_count_both':history[0][2]>2,
                        'target_path':target_path,
                        'first_future_extinction':doomed,
                        'final_target':history[-1][2]}
    return {'players':players,'seed':seed,'outcomes':outcomes,
            'same_tail_difference':
                int(outcomes['dual']['won'])-int(outcomes['same_tail']['won']),
            'champion_difference':
                int(outcomes['dual']['won'])-int(outcomes['champion']['won'])}

if __name__=='__main__':
    for players,seeds in WITNESSES.items():
        for seed in seeds:
            print('H292_WITNESS '+json.dumps(
                analyze(players,seed),sort_keys=True),flush=True)
