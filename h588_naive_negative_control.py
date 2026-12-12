"""H588: independent original-game naive upper-rank stress control.

This deliberately tests a WEAK highest-card baseline, not champion promotion.
"""
from collections import Counter
from random import Random
import json

from game import deal, play, highest, lowest_useful
from final_round_reservation import independent_replay
from h588_self_occlusion_guard import H588Guard, first_change_certificate, paired


def study(players, start, trials=2000, audit=2000):
    assert players in (4,5,6)
    assert 0<=audit<=trials
    arms=("highest", "bridge", "shelter", "lowest_useful")
    flags={x:bytearray(trials) for x in arms}
    first={}
    counters=Counter()
    for k in range(trials):
        seed=start+k
        hands=deal(players,Random(seed))
        assert Counter(v for h in hands for v in h)==Counter({r:3 for r in range(1,11)})
        assert tuple(map(len,hands))==((8,8,7,7) if players==4 else (30//players,)*players)
        guards={mode:H588Guard(players,mode) for mode in ("bridge","shelter")}
        for policy in guards.values():
            policy.incumbent=highest
        policies={"highest":highest,"lowest_useful":lowest_useful,**guards}
        traces={}
        for name,policy in policies.items():
            win,history=play(hands,policy,Random(seed+10_000_000),trace=True,cards_per_turn=1)
            flags[name][k]=win
            traces[name]=history
            if k<audit:
                assert (independent_replay(hands,history)>10)==win
            assert len(history)<={4:7,5:6,6:5}[players]
        for name in ("bridge","shelter"):
            index,changed=first_change_certificate(hands,traces["highest"],traces[name])
            if changed:
                assert not flags["highest"][k]
                counters[name+"_changed"]+=1
                counters[name+"_first_actions"]+=len(changed)
                first.setdefault(name+"_changed",(seed,index+1,changed))
            if flags[name][k] and not flags["highest"][k]:
                first.setdefault(name+"_rescue",seed)
    result=dict(players=players,seed=start,trials=trials,physical_audits=audit*len(arms),
                wins={x:sum(y) for x,y in flags.items()},
                paired={x:paired(flags[x],flags["highest"]) for x in ("bridge","shelter")},
                mechanisms=dict(counters),first=first,
                disclaimer="WEAK highest-card comparison only; not H384/H398/H196 or virgin holdouts")
    print("H588_NAIVE_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    for p,start in ((4,20588640000),(5,20588650000),(6,20588660000)):
        study(p,start)
