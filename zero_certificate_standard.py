"""H110: exact full-support, zero-winning-world certificate.

A zero H106 anonymous score for the champion's penultimate action is a
PHYSICAL IMPOSSIBILITY CERTIFICATE, even though positive H106 scores are
not correctly calibrated for the actual opponent protocol. This variant
never changes a previously winning original game at its first divergence.
"""
from collections import Counter
from itertools import product
from random import Random

from anonymous_terminal_standard import (CUT, AnonymousTerminal,
                                         anonymous_scores, advance)
from game import deal, play
from standard_champions import champion_standard, pre_h110_four, pre_h116_six
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

def physical_fixed_action_impossible(physical, prefix, actor, fixed_rank):
    """AUDITOR ONLY: exhaustive actual hidden-hand assignments, never live play."""
    hands = [list(h) for h in physical]
    for _before, moves, _after in prefix:
        for player, rank in moves:
            hands[player].remove(rank)
    if fixed_rank not in hands[actor]:
        raise ValueError("fixed action not in own hand")
    seats = tuple(i for i,h in enumerate(hands) if h and i != actor)
    for indices in product(*(range(len(hands[p])) for p in seats)):
        first = [fixed_rank] + [hands[p][j] for p,j in zip(seats,indices)]
        n = Counter(first)
        new_target = prefix[-1][2]
        while new_target <= 10 and n[new_target] == 1:
            new_target += 1
        if new_target > 10:
            return False
        residual = [list(h) for h in hands]
        residual[actor].remove(fixed_rank)
        for p,j in zip(seats,indices):
            residual[p].remove(hands[p][j])
        # Every last-round remaining card is compulsory.
        last = Counter(x for h in residual for x in h)
        while new_target <= 10 and last[new_target] == 1:
            new_target += 1
        if new_target > 10:
            return False
    return True

def cohort(players,start,count,audit=20):
    if players not in CUT or count<2:
        raise ValueError("FOUR/FIVE/SIX STANDARD only")
    reference=(pre_h110_four() if players==4 else
               pre_h116_six() if players==6 else champion_standard(players))
    new=AnonymousTerminal(players,reference,"all",0,True)
    old_wins=bytearray(count);new_wins=bytearray(count)
    metrics=Counter();witness={}
    for i in range(count):
        seed=start+i
        physical=deal(players,Random(seed))
        old,old_trace=play(physical,reference,Random(seed+10_000_000),
                           cards_per_turn=1,trace=True)
        now,new_trace=play(physical,new,Random(seed+10_000_000),
                           cards_per_turn=1,trace=True)
        old_wins[i]=old;new_wins[i]=now
        assert new_trace[:CUT[players]]==old_trace[:CUT[players]],seed
        assert not (old and not now),("CERTIFICATE REGRESSION",players,seed)
        if now and not old:witness.setdefault("rescue",seed)
        if i<audit:
            assert (independent_replay(physical,old_trace)>10)==old
            assert (independent_replay(physical,new_trace)>10)==now
        if old_trace==new_trace:continue
        metrics["changed_deals"]+=1
        witness.setdefault("first_change",seed)
        prefix=old_trace[:CUT[players]]
        assert len(prefix)==CUT[players]
        before,old_moves,_after=old_trace[CUT[players]]
        altered=dict(new_trace[CUT[players]][1])
        left=[list(h) for h in physical]
        for _t,moves,_a in prefix:
            for p,v in moves:left[p].remove(v)
        for p,old_rank in old_moves:
            if altered[p]==old_rank:continue
            scores,norm=anonymous_scores(players,tuple(sorted(left[p])),
                                          before,tuple(prefix))
            values=dict(scores)
            assert values[old_rank]==0 and values[altered[p]]>0,(
                "unsound zero-world divergence",players,seed,p)
            assert physical_fixed_action_impossible(
                physical,prefix,p,old_rank),(
                "false impossibility certificate",players,seed,p)
            metrics["certified_seat_overrides"]+=1
            witness.setdefault("physical_certified",
                                (seed,p,old_rank,altered[p]))
    rescued,regressed,delta,half=paired(new_wins,old_wins)
    assert regressed==0
    print("H110_ZERO_CERTIFICATE",players,start,count,
          "champion_wins",sum(old_wins),"guarded_wins",sum(new_wins),
          "rescues",rescued,"regressions",regressed,
          "delta_pp",round(delta,6),"half95_pp",round(half,6),
          "metrics",dict(metrics),"witnesses",witness,flush=True)
    return old_wins,new_wins

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--audit",type=int,default=20)
    a=parser.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
