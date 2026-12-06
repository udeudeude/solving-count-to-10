"""H177: test whether a *silent* predeal opening policy changes SIX's terminal posterior.

The H176 conditional opening is known to all before cards are dealt. Even if
the current deal does NOT trigger its first-card change, its counterfactual
mapping of other possible hands may affect the common public posterior.
H177 measures the distinction with original games and independent physical
feasibility audits. No hidden physical cards enter a player's decision.
"""
import argparse
from collections import Counter, defaultdict
from random import Random

from game import deal, play
from standard_champions import champion_standard, pre_h126_six
from h176_selective_six import H176Opening, H176CorrectedSix
from h150_fanout_prefix_ceiling import opening_only
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay
from exact_public_team_six import exact_public_team_plan_six


def cohort(start, n, audit=4):
    if n < 2 or not 0 <= audit <= n:
        raise ValueError("requires at least two deals and legal audit count")
    opening = H176Opening()
    arms = {"champion": champion_standard(6),
            "selective": H176CorrectedSix()}
    buckets = defaultdict(Counter)
    witnesses = {}
    for i in range(n):
        seed = start+i
        hands = deal(6, Random(seed))
        assert tuple(len(h) for h in hands) == (5,)*6
        first = tuple(hands[0])
        expected = pre_h126_six()(first, 1, (), 0, Random(0))
        selected = opening(first, 1, (), 0, Random(0))
        changed = selected != expected
        group = "changed" if changed else "unchanged"
        record = buckets[group]
        record["n"] += 1
        traces = {}
        results = {}
        for name, policy in arms.items():
            won, trace = play(hands, policy, Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            results[name] = bool(won)
            traces[name] = trace
            record[name+"_win"] += int(won)
            opener = pre_h126_six() if name == "champion" else opening
            state = opening_only(hands, 6, opener)
            assert trace[:len(state[1])] == state[1]
            feasible = omniscient_two_rounds(state[0], state[2])
            record[name+"_feasible"] += int(feasible)
            assert not won or feasible
            if i < audit:
                assert (independent_replay(hands,trace)>10) == won
                assert all(tuple(seat for seat,_ in moves) == tuple(range(6))
                           for _before,moves,_after in trace)
        if not changed:
            assert traces["champion"][:3] == traces["selective"][:3]
            record["identical_public_opening"] += 1
        if results["selective"] and not results["champion"]:
            record["rescues"] += 1
            witnesses.setdefault(group+"_rescue", seed)
        if results["champion"] and not results["selective"]:
            record["regressions"] += 1
            witnesses.setdefault(group+"_regression", seed)

        if not changed and len(traces["champion"]) > 3:
            # A common observed history need not entail a common POSTERIOR:
            # counterfactual hands would behave differently under H176.
            record["fourth_reached"] += 1
            actual_old = dict(traces["champion"][3][1])
            actual_new = dict(traces["selective"][3][1])
            if actual_old != actual_new:
                record["fourth_action_diff"] += 1
                witnesses.setdefault("silent_fourth_action_change", seed)
            history = tuple(traces["champion"][:3])
            old,mold,_ = exact_public_team_plan_six(
                history,10000,2,"forward","h116","initial")
            new,mnew,_ = exact_public_team_plan_six(
                history,10000,2,"forward","h176_high_singleton","initial")
            if old and new:
                record["both_posterior_plannable"] += 1
                if mold != mnew:
                    record["posterior_mass_diff"] += 1
                    witnesses.setdefault("silent_prior_mass_change", seed)
                if old != new:
                    record["public_codebook_diff"] += 1
            else:
                record["at_least_one_cap_fallback"] += 1
        if (i+1)%100 == 0:
            print("H177_PROGRESS",start,i+1,flush=True)
    for group in ("changed","unchanged"):
        row=buckets[group]
        if not row["n"]:
            print("H177_STRATUM",start,group,"n",0,flush=True)
            continue
        delta = row["selective_win"] - row["champion_win"]
        assert delta == row["rescues"]-row["regressions"]
        diff_possible = row["selective_feasible"]-row["champion_feasible"]
        print("H177_STRATUM",start,group,dict(row),
              "net_victories",delta,"net_physical",diff_possible,
              "net_conversion",delta-diff_possible,flush=True)
    print("H177_COMPLETE",start,n,"witnesses",witnesses,flush=True)
    return buckets


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=4)
    args=p.parse_args()
    cohort(args.start,args.count,args.audit)
