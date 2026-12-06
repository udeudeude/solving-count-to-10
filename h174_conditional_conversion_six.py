"""H174: actual-win conditional opening analysis for SIX STANDARD.

No intervention or hidden-hand usage in the live policies. A research-only
analyst groups original physically dealt games by what seat 0 could privately
know before round one; checks whether failed H172 challengers have valuable
subgroups, a possible route to a self-consistent selective opening.
These are EXPLORATORY conditionals, not a playable switch or holdout.
"""
import argparse
from collections import Counter, defaultdict
from math import sqrt
from random import Random
from game import deal, play
from h171_first_round_scout import feature, action
from h172_selfconsistent_six import H172CorrectedSix, H172Reference
from standard_champions import champion_standard, pre_h126_six
from h150_fanout_prefix_ceiling import opening_only
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay

ARMS = ("champion", "learned", "far")
H172 = {"learned": H172CorrectedSix("learned"),
        "far": H172CorrectedSix("far")}

def seat_zero_code(hand):
    """Legal, strictly seat-private state observable BEFORE any actions."""
    normal = pre_h126_six()(tuple(hand), 1, (), 0, Random(0))
    if normal not in hand:
        raise AssertionError("nonphysical reference action")
    return feature(tuple(hand), normal)

def first_action_change(hand, mode):
    if mode not in H172:
        raise ValueError("SIX H172 mode only")
    normal = pre_h126_six()(tuple(hand), 1, (), 0, Random(0))
    alternative = H172Reference(mode)(
        tuple(hand),1,(),0,Random(0))
    if alternative not in hand:
        raise AssertionError("nonphysical changed action")
    return alternative != normal

def record(rows, code, name, win, feasible, changed, seed, reference):
    row = rows[code]
    row[name+"_win"] += int(win)
    row[name+"_feasible"] += int(feasible)
    row[name+"_changed"] += int(changed)
    if name == "champion":
        row["count"] += 1
    else:
        if win and not reference:
            row[name+"_rescue"] += 1
            row.setdefault(name+"_rescue_seed", seed)
        if reference and not win:
            row[name+"_loss"] += 1
            row.setdefault(name+"_loss_seed", seed)

def summary(rows):
    """Deterministic summary, pairing only within one fixed private stratum."""
    ans = {}
    for code in sorted(rows):
        row = rows[code]
        n = row["count"]
        if not n: continue
        result = {"n":n, "champion":row["champion_win"],
                  "champion_feasible":row["champion_feasible"]}
        for mode in ("learned", "far"):
            plus, minus = row[mode+"_rescue"], row[mode+"_loss"]
            delta = plus-minus
            discordant = plus+minus
            # Paired sample variance, not a false independent-arm interval.
            half = (196.0 * sqrt(max(0.0,discordant/n-(delta/n)**2)/n)
                    if n>1 else 0.0)
            result[mode] = {
                "win":row[mode+"_win"],
                "feasible":row[mode+"_feasible"],
                "first_action_changed":row[mode+"_changed"],
                "rescues":plus, "regressions":minus,
                "delta_pp":round(100.0*delta/n,5),
                "half95_pp":round(half,5),
                "rescue_seed":row.get(mode+"_rescue_seed"),
                "regression_seed":row.get(mode+"_loss_seed")}
        ans[str(code)]=result
    return ans

def cohort(start, n, audit=5):
    if n<2 or audit<0 or audit>n:
        raise ValueError("n>=2 and 0<=audit<=n")
    policies={"champion":champion_standard(6), **H172}
    rows=defaultdict(Counter)
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        code=seat_zero_code(hands[0])
        won={}
        possible={}
        for name,policy in policies.items():
            win,trace=play(hands,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            won[name]=int(win)
            if i<audit:
                assert (independent_replay(hands,trace)>10)==win
                for r,(_before,moves,_after) in enumerate(trace):
                    assert tuple(s for s,_v in moves)==tuple(range(6))
            opener=(champion_standard(6) if name=="champion"
                    else H172Reference(name))
            prefix=opening_only(hands,6,opener)
            assert trace[:len(prefix[1])]==prefix[1]
            physical=omniscient_two_rounds(prefix[0],prefix[2])
            possible[name]=int(physical)
            assert not win or physical
        for name in ARMS:
            changed=first_action_change(hands[0],name) if name!="champion" else False
            record(rows,code,name,won[name],possible[name],
                   changed,seed,won["champion"])
        if (i+1)%100==0:
            print("H174_PROGRESS",start,i+1,flush=True)
    data=summary(rows)
    print("H174_COMPLETE",start,n,"outcomes",{
        name:sum(row[name+"_win"] for row in rows.values())
        for name in ARMS},
        "physically_feasible",{
        name:sum(row[name+"_feasible"] for row in rows.values())
        for name in ARMS},flush=True)
    for code,result in data.items():
        print("H174_STRATUM",start,code,result,flush=True)
    return data

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=5)
    args=p.parse_args()
    cohort(args.start,args.count,args.audit)
