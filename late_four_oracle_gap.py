"""UNPLAYABLE outside auditor: true upper bound after SIX FOUR-player rounds.

All tested strategies share their first six public rounds. Only two long
seats retain two cards each; both short seats have one forced card.
A full-information auditor can check all 2x2 terminal choices. This
measures the remaining *coordination* gap, separate from states where
the first six rounds have already made success impossible. Opponent
private cards enter ONLY this outside auditor; no policy calls it.
"""
from collections import Counter
from itertools import product
from random import Random
from game import deal, play
from final_round_reservation import advance,independent_replay
from last_copy_shield_standard import paired
from late_four_specialist import reference_four,LateFourSpecialist
from dual_late_four import DualLateFour

def terminal_world(initial,history):
    if len(history)<6 or history[5][2]>10:
        raise ValueError("requires live exactly six-round FOUR transcript")
    hands=[list(x) for x in initial]
    for _,moves,_ in history[:6]:
        if tuple(p for p,_ in moves)!=tuple(range(4)):
            raise ValueError("not complete four-player attributable round")
        for p,v in moves:
            hands[p].remove(v)
    if [len(h) for h in hands]!=[2,2,1,1]:
        raise AssertionError("unequal 8/8/7/7 hands violated")
    return hands,history[5][2]

def omniscient_terminal_possible(initial,history):
    """TRUE only if one of four physically possible seventh actions wins."""
    hands,target=terminal_world(initial,history)
    possible=[]
    for i,j in product((0,1),repeat=2):
        seventh=(hands[0][i],hands[1][j],hands[2][0],hands[3][0])
        after=advance(target,seventh)
        last=(hands[0][1-i],hands[1][1-j])
        if after>10 or advance(after,last)>10:
            possible.append((i,j))
    return tuple(possible)

def cohort(start,n,audit=35):
    if n<2:raise ValueError("require two or more deals")
    base=reference_four()
    arms={"old":base,"solo1":LateFourSpecialist(base,1),
          "dual0":DualLateFour(base,0),
          "dual1":DualLateFour(base,1)}
    wins={k:bytearray(n) for k in arms}
    oracle=bytearray(n)
    cases=Counter()
    first={}
    for i in range(n):
        seed=start+i
        initial=deal(4,Random(seed))
        traces={}
        for name,p in arms.items():
            won,h=play(initial,p,Random(seed+10_000_000),
                       cards_per_turn=1,trace=True)
            wins[name][i]=won
            traces[name]=h
            if i<audit:
                assert (independent_replay(initial,h)>10)==won,(name,seed)
        hist=traces["old"]
        if len(hist)<6 or hist[5][2]>10:
            oracle[i]=int(wins["old"][i])
            cases["won_before_seventh"]+=int(wins["old"][i])
            continue
        for name in ("solo1","dual0","dual1"):
            assert traces[name][:6]==hist[:6],(name,seed)
        possibilities=omniscient_terminal_possible(initial,hist[:6])
        oracle[i]=int(bool(possibilities))
        cases["live_six_round_prefix"]+=1
        cases["oracle_convertible"]+=bool(possibilities)
        cases["oracle_ways"]+=len(possibilities)
        if possibilities and not wins["dual1"][i]:
            first.setdefault("oracle_yes_dual1_no",seed)
        if not possibilities and not wins["old"][i]:
            first.setdefault("already_unwinnable_by_round_seven",seed)
        if i<audit:
            # A second original-engine replay checks every omniscient
            # winning assignment, without relying on the advance formula.
            for i0,i1 in possibilities:
                class FrozenTerminal:
                    def __call__(self,hand,target,history,player,rng):
                        if len(history)<6:
                            return dict(hist[len(history)][1])[player]
                        if len(history)==6:
                            remaining,_=terminal_world(initial,hist[:6])
                            action=(remaining[0][i0],remaining[1][i1],
                                    remaining[2][0],remaining[3][0])
                            return action[player]
                        return hand[0]
                success=play(initial,FrozenTerminal(),
                             Random(seed+10_000_000),cards_per_turn=1)
                assert success,(seed,i0,i1)
        for name in arms:
            assert not (wins[name][i] and not oracle[i]),(
                "policy exceeded full information seventh-round oracle",
                name,seed)
    print("FOUR_LATE_ORACLE",start,n,"wins",
          {name:sum(w) for name,w in wins.items()},
          "upper",sum(oracle),"cases",dict(cases),
          "witnesses",first,flush=True)
    for name in ("old","solo1","dual0","dual1"):
        r,l,d,h=paired(oracle,wins[name])
        assert l==0
        print("FOUR_LATE_ORACLE_GAP",start,n,name,
              "missed_winnable",r,
              "gap_pp",round(d,6),
              "half95_pp",round(h,6),flush=True)
    return wins,oracle

if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("start",type=int)
    a.add_argument("count",type=int)
    a.add_argument("--audit",type=int,default=35)
    x=a.parse_args()
    cohort(x.start,x.count,x.audit)
