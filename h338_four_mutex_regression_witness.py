"""H338: reproduce a rare H262 regression on genuine corrected seven-round FOUR.

OFFLINE postgame diagnostic may inspect all dealt cards. The policies being
tested still receive ONLY their own hand and public attributable play.
"""
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from h336_independent_terminal_feasibility import independent_advance

WITNESSES={"first_corrected_regression":7331002303,
           "first_corrected_rescue":7331000075}


def audit(seed):
    if seed not in WITNESSES.values():
        raise ValueError("H338 only preregistered original-deal witnesses")
    hands=deal(4,Random(seed))
    assert tuple(map(len,hands))==(8,8,7,7)
    histories={}
    out={}
    for name,policy in (("H220",H220CoherentFour()),
                        ("H262",H262CoherentFour())):
        won,hist=play(hands,policy,Random(seed+10000000),
                      cards_per_turn=1,trace=True)
        assert (independent_replay(hands,hist)>10)==won
        assert len(hist)<=7
        leftover=[list(h) for h in hands]
        for before,moves,after in hist:
            assert tuple(seat for seat,_ in moves)==(0,1,2,3)
            for seat,rank in moves:leftover[seat].remove(rank)
        ghost=False
        if not won:
            assert len(hist)==7
            assert tuple(map(len,leftover))==(1,1,0,0)
            ghost=(independent_advance(hist[-1][2],
                   (leftover[0][0],leftover[1][0]))>10)
        out[name]={"won":won,"rounds":[{
            "round":i+1,"before":before,
            "attributed_plays":list(moves),"after":after}
            for i,(before,moves,after) in enumerate(hist)],
            "unused_cards":leftover,
            "invalid_eighth_would_win":ghost}
        histories[name]=hist
    assert histories["H220"][:5]==histories["H262"][:5]
    prior=histories["H220"][:5]
    result={"original_seed":seed,
            "original_hands_postgame_auditor_only":[sorted(h) for h in hands],
            "common_first_five_rounds":True,
            "fifth_round_target":prior[-1][2],
            "fifth_round_ten_spent":sum(rank==10
                for _before,moves,_after in prior for _,rank in moves),
            "first_different_round":next(
                (i+1 for i in range(min(len(histories["H220"]),
                                          len(histories["H262"])))
                 if histories["H220"][i]!=histories["H262"][i]),None),
            "arms":out}
    if seed==WITNESSES["first_corrected_regression"]:
        assert out["H220"]["won"] and not out["H262"]["won"]
    if seed==WITNESSES["first_corrected_rescue"]:
        assert out["H262"]["won"] and not out["H220"]["won"]
    print("H338_EXACT_WITNESS",json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    for seed in WITNESSES.values():
        audit(seed)
