"""H261: AFTER-THE-GAME public-counterfactual diagnosis of H260's true losses.

The H220 and H260 live policies remain unchanged, only their own cards and
attributed public histories enter actions. The analyst inspects original
physical cards strictly after each complete game to explain rescue/regress
frequencies. This is NOT a retuned or promoted policy.
"""
import argparse
from collections import Counter
import json
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h260_short_ten_preemption import H260CoherentFour, SEEDS, GAMES

CUT = 5


def offline_left(physical, prefix):
    hands=[list(h) for h in physical]
    for before,moves,after in prefix:
        for s,v in moves:
            hands[s].remove(v)
    return tuple(tuple(h) for h in hands)


def census(start, games=GAMES):
    if start not in SEEDS or not 2<=games<=GAMES:
        raise ValueError("unregistered H260 diagnostic seeds")
    stats=Counter()
    witnesses={}
    for offset in range(games):
        seed=start+offset
        hands=deal(4,Random(seed))
        champion,old=play(hands,champion_standard(4),
                          Random(seed+10_000_000),cards_per_turn=1,trace=True)
        candidate,new=play(hands,H260CoherentFour(),
                           Random(seed+10_000_000),cards_per_turn=1,trace=True)
        if (independent_replay(hands,old)>10)!=champion or (
            (independent_replay(hands,new)>10)!=candidate):
            raise AssertionError("physical trace verification failed")
        if old[:CUT]!=new[:CUT]:
            raise AssertionError("policy changed before registered r5")
        stats["games"]+=1
        stats["champion_wins"]+=int(champion)
        stats["candidate_wins"]+=int(candidate)
        stats["rescues"]+=int(candidate and not champion)
        stats["regressions"]+=int(champion and not candidate)
        changed=(old[:CUT+1]!=new[:CUT+1])
        post_only=(not changed and old!=new)
        stats["opening_changes"]+=int(changed)
        stats["posterior_only_trace_changes"]+=int(post_only)
        stats["posterior_only_rescues"]+=int(post_only and candidate and not champion)
        stats["posterior_only_regressions"]+=int(post_only and champion and not candidate)
        if post_only:
            witnesses.setdefault("posterior_only_trace",seed)
        if not changed: continue
        if len(old)<=CUT or len(new)<=CUT:
            raise AssertionError("changed opening needs public round5")
        source=old[CUT]
        changed_round=new[CUT]
        if source[0]!=changed_round[0]:
            raise AssertionError("unequal public preempt target")
        orig=dict(source[1])
        transformed=dict(changed_round[1])
        if any(orig[s]!=transformed[s] for s in (0,1,2)):
            raise AssertionError("the other three current actions changed")
        if orig[3]>=source[0] or transformed[3]!=10:
            raise AssertionError("wrong unilateral obsolete-to-ten preemption")
        if sum(v==10 for _,moves,_ in old[:CUT] for _,v in moves)!=1:
            raise AssertionError("altered opening outside public ten certificate")
        current=source[0]
        stats["r5_target_"+str(current)+"_changes"]+=1
        stats["r5_target_"+str(current)+"_rescues"]+=int(candidate and not champion)
        stats["r5_target_"+str(current)+"_regressions"]+=int(champion and not candidate)
        old_other_tens=sum(v==10 for s,v in source[1] if s!=3)
        stats["r5_other_tens_"+str(old_other_tens)+"_changes"]+=1
        stats["r5_other_tens_"+str(old_other_tens)+"_rescues"]+=int(candidate and not champion)
        stats["r5_other_tens_"+str(old_other_tens)+"_regressions"]+=int(champion and not candidate)
        if changed_round[2]>10:
            stats["won_during_preemption_round"]+=int(candidate)
        if source[2]==10:
            stats["original_r5_counted_to_ten"]+=1
        residual=offline_left(hands,old[:CUT])
        if residual[2].count(10):
            stats["other_short_has_ten"]+=1
        if len(old)>6 and old[6][0]==10 and (
            sum(v==10 for _,moves,_ in old[:6] for _,v in moves)==1
            and dict(old[6][1])[2]==10 and dict(old[6][1])[3]==10):
            stats["baseline_forced_short_collision"]+=1
            stats["rescued_baseline_forced_short_collision"]+=int(candidate and not champion)
        if candidate and not champion: witnesses.setdefault("first_rescue",seed)
        if champion and not candidate: witnesses.setdefault("first_regression",seed)
        witnesses.setdefault("r5_target_"+str(current),seed)
    result={"players":4,"start":start,"games":games,
            "counts":dict(sorted(stats.items())),
            "witnesses":witnesses}
    print("H261_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("games",nargs="?",type=int,default=GAMES)
    a=ap.parse_args()
    census(a.start,a.games)
