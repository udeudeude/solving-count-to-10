"""H337: larger, prospectively frozen legal FOUR full-game paired comparison.

Tests whether H262's 5 rescue/0 regression n=1200 H334 trend holds under
the actual 7-round rule. H262 is PROVISIONAL, not yet a certified champion.
New original physical 8/8/7/7 deals; independent exact physical replay of
every complete game. No opponent hands exposed to policies.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from h256_terminal_ten_public_lottery import paired_exact_p
from h336_independent_terminal_feasibility import independent_advance

STARTS=(7331000000,7332000000)
N=3000


def evaluate(start,count=N):
    if start not in STARTS or count<2 or count>N:
        raise ValueError("H337 frozen development blocks only")
    old=H220CoherentFour()
    new=H262CoherentFour()
    stats=Counter()
    witnesses={}
    for i in range(count):
        seed=start+i
        physical=deal(4,Random(seed))
        assert tuple(map(len,physical))==(8,8,7,7)
        traces={}
        wins={}
        for name,policy in (("H220",old),("H262",new)):
            won,hist=play(physical,policy,Random(seed+10000000),
                          cards_per_turn=1,trace=True)
            assert (independent_replay(physical,hist)>10)==won
            assert len(hist)<=7
            assert all(tuple(s for s,_ in moves)==(0,1,2,3)
                       for _,moves,_ in hist)
            if not won:assert len(hist)==7
            left=[list(h) for h in physical]
            for before,moves,after in hist:
                for seat,card in moves:left[seat].remove(card)
            if len(hist)==7:assert tuple(map(len,left))==(1,1,0,0)
            if not won:
                stat=name+"_ghost_would_false_win"
                would_win=independent_advance(
                    hist[-1][2],(left[0][0],left[1][0]))>10
                stats[stat]+=int(would_win)
                if would_win:witnesses.setdefault(stat,seed)
            stats[name+"_wins"]+=int(won)
            traces[name]=hist
            wins[name]=won
        assert traces["H220"][:5]==traces["H262"][:5], seed
        stats["first_five_rounds_identical"]+=1
        stats["sixth_round_differs"]+=int(traces["H220"][:6]!=traces["H262"][:6])
        stats["complete_traces_differ"]+=int(traces["H220"]!=traces["H262"])
        stats["rescues"]+=int(wins["H262"] and not wins["H220"])
        stats["regressions"]+=int(wins["H220"] and not wins["H262"])
        if wins["H262"] and not wins["H220"]:
            witnesses.setdefault("H262_rescue",seed)
        if wins["H220"] and not wins["H262"]:
            witnesses.setdefault("H262_regression",seed)
        stats["games"]+=1
        if (i+1)%500==0:
            print("H337_PROGRESS",start,i+1,stats["H220_wins"],
                  stats["H262_wins"],stats["rescues"],stats["regressions"],
                  flush=True)
    result={"start":start,"games":count,"players":4,
            "true_seven_full_rounds":True,
            "independent_all_game_replay":True,
            "stats":dict(sorted(stats.items())),
            "paired_exact_p":paired_exact_p(stats["rescues"],
                                            stats["regressions"]),
            "witnesses":witnesses}
    print("H337_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int,choices=STARTS)
    ap.add_argument("games",nargs="?",type=int,default=N)
    a=ap.parse_args()
    evaluate(a.start,a.games)
