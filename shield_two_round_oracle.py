"""Independent omniscient TWO-ROUND diagnostic for last-copy shield triggers.

Oracle enumeration uses ALL private residual hands ONLY in the auditor,
never in playable strategies. Counts whether an incumbent's provably fatal
penultimate discard was nonetheless in a recoverable private state.
"""
from collections import Counter
from itertools import product
from random import Random
from game import deal, play
from final_round_reservation import advance, independent_replay
from last_copy_shield_standard import (
    champion, LastCopyShield, PENULTIMATE_ROUND
)


def omniscient_last_two(hands,target):
    """Return first global winning penultimate choice, or None."""
    options=[tuple(sorted(set(hand))) for hand in hands]
    for choice in product(*options):
        remaining=[list(h) for h in hands]
        for p,v in enumerate(choice):
            remaining[p].remove(v)
        nxt=advance(target,choice)
        if nxt>10:
            return choice
        forced=[h[0] for h in remaining if h]
        if advance(nxt,forced)>10:
            return choice
    return None


def cohort(players,start,n,audit=60):
    baseline=champion(players)
    challenger=LastCopyShield(players,baseline)
    stats=Counter()
    examples={}
    cutoff=PENULTIMATE_ROUND[players]
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        won,original=play(hands,baseline,Random(seed+10_000_000),
                          cards_per_turn=1,trace=True)
        changed,new=play(hands,challenger,Random(seed+10_000_000),
                         cards_per_turn=1,trace=True)
        stats["deals"]+=1
        stats["baseline_wins"]+=won
        stats["shield_wins"]+=changed
        assert not (won and not changed)
        if i<audit:
            assert (independent_replay(hands,original)>10)==won
            assert (independent_replay(hands,new)>10)==changed
        if original==new:
            continue
        stats["shield_divergences"]+=1
        assert original[:cutoff]==new[:cutoff]
        t=original[cutoff][0]
        shown=Counter(v for _,moves,_ in original[:cutoff] for _,v in moves)
        remains=[list(h) for h in hands]
        for _,moves,_ in original[:cutoff]:
            for p,v in moves:remains[p].remove(v)
        assert sum(bool(h) for h in remains)==players
        assert all(len(h)<=2 for h in remains)
        viable=all(shown[v]<3 for v in range(t,11))
        stats["public_viable"]+=int(viable)
        stat="t_"+str(t)
        stats[stat]+=1
        plan=omniscient_last_two(remains,t)
        stats["oracle_winnable"]+=int(plan is not None)
        if plan is not None:
            stats["oracle_viable_public"]+=int(viable)
            examples.setdefault("oracle_recoverable",(seed,t,plan,
                                      tuple(tuple(h) for h in remains)))
            if not changed:
                stats["shield_missed_oracle"]+=1
        if changed:examples.setdefault("shield_rescue",seed)
        else:examples.setdefault("unrescued",seed)
        if not viable:
            examples.setdefault("public_doomed",seed)
    print("SHIELD_TWO_ROUND_ORACLE",players,start,n,
          dict(stats),"examples",examples,flush=True)
    return stats


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    a=p.parse_args()
    cohort(a.players,a.start,a.count)
