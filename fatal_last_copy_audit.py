"""Audit provably fatal distant last-copy reveals under STANDARD champions.

If A seats actively reveal one card each and v >= target+A, then counting
every value target..v would require A+1 distinct simultaneous reveals.
Therefore revealing the LAST surviving v in such a round cannot count v
and makes eventual victory impossible. This is a necessary-condition
theorem, not a recommendation that all alternative throws improve wins.

Only the AUDITOR uses physical opponents' hands to verify violations.
All tested policies retain the canonical five-argument private-information
interface. Distinguish 'still publicly feasible' (no known lost numbers)
from guaranteed actually winnable (not asserted).
"""
from collections import Counter,defaultdict
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from prefetch_aware_standard import candidate, reference


def policy(players,advanced):
    if players==4:
        return candidate(4)
    return reference(players,True) if advanced else candidate(players)


def cohort(players,start,n,advanced=False,audit=80):
    p=policy(players,advanced)
    first=None
    stats=Counter()
    witnesses={}
    for k in range(n):
        seed=start+k
        hands=deal(players,Random(seed))
        won,hist=play(hands,p,Random(seed+10_000_000),
                      trace=True,cards_per_turn=1)
        stats["deals"]+=1
        stats["wins"]+=int(won)
        if k<audit:
            assert (independent_replay(hands,hist)>10)==won
        remaining=[list(hand) for hand in hands]
        shown=Counter()
        recorded=False
        for rnd,(t,moves,after) in enumerate(hist):
            assert len(moves)==sum(bool(h) for h in remaining)
            alive=len(moves)
            public_viable=all(shown[v]<3 for v in range(t,11))
            for seat,v in moves:
                if v>=t+alive and shown[v]==2:
                    assert not (after>v), (players,seed,rnd,t,v,after)
                    assert not won,("fatal last-copy event won",players,seed,rnd,t,v)
                    stats["all_fatal_moves"]+=1
                    if not recorded:
                        recorded=True
                        stats["first_fatal_deals"]+=1
                        stats["first_publicly_viable"]+=int(public_viable)
                        alternatives=[u for u in set(remaining[seat])
                                      if u!=v and (u<t or shown[u]<2)]
                        stats["first_with_nonfatal_alternative"]+=int(bool(alternatives))
                        if public_viable:
                            stats["viable_with_nonfatal_alternative"]+=int(bool(alternatives))
                        witnesses.setdefault(("public_viable" if public_viable
                                              else "already_publicly_doomed"),seed)
            for seat,v in moves:remaining[seat].remove(v)
            shown.update(v for _,v in moves)
    print("FATAL_LAST_COPY",players,start,n,"advanced",advanced,
          dict(stats),"witnesses",witnesses,flush=True)
    return stats


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--advanced",action="store_true")
    a=p.parse_args()
    cohort(a.players,a.start,a.count,advanced=a.advanced)
