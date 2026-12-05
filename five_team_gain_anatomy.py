"""Mechanism audit for the independently confirmed FIVE STANDARD public-team planner.

This is a POST-confirmation explanatory DEVELOPMENT study, not a new holdout
or a search over policies. Every legal policy sees only its private hand and
attributed public history. The outside evaluator alone compares both traces.

Primary question H90: does optimizing five contingent prescriptions improve
whole-team success predominantly through a *single actual player* choosing
differently, despite jointly optimizing all five possible private types?
"""
import argparse
import json
from collections import Counter
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from policy_conditioned_posterior import ConditionedFifth, actual_shield
from public_team_five import PublicTeamFive


def changed_seats(before, after):
    """Number of different physical seat choices in a paired round."""
    left = dict(before)
    right = dict(after)
    if left.keys() != right.keys():
        raise ValueError("incomparable active seats")
    return sum(left[p] != right[p] for p in left)


def cohort(start, count, audit=32):
    incumbent = ConditionedFifth(actual_shield(5))
    candidate = PublicTeamFive("best", 3, "shield")
    counts = Counter()
    examples = {}
    for i in range(count):
        seed = start + i
        physical = deal(5, Random(seed))
        old, old_trace = play(physical, incumbent, Random(seed+10_000_000),
                              cards_per_turn=1, trace=True)
        new, new_trace = play(physical, candidate, Random(seed+10_000_000),
                              cards_per_turn=1, trace=True)
        assert old_trace[:4] == new_trace[:4], ("different opening",seed)
        counts["total"] += 1
        counts["old_wins"] += int(old)
        counts["new_wins"] += int(new)
        if i < audit:
            assert (independent_replay(physical, old_trace)>10) == old
            assert (independent_replay(physical, new_trace)>10) == new
            for trace in (old_trace,new_trace):
                assert all(len(moves)==5 and
                           tuple(p for p,_ in moves)==tuple(range(5))
                           for _,moves,_ in trace), ("attribution",seed)
        if len(old_trace) <= 4:
            assert len(new_trace) <= 4 and old == new
            counts["ended_by_four"] += 1
            continue
        counts["reached_penultimate"] += 1
        left = old_trace[4][1]
        right = new_trace[4][1]
        differences = changed_seats(left,right)
        target = old_trace[3][2]
        assert 1 <= target <= 10
        outcome = ("rescue" if new and not old else
                   "regression" if old and not new else
                   "both_win" if old else "both_lose")
        if outcome in ("rescue","regression"):
            assert differences >= 1, ("outcome differs with identical moves",seed)
        counts["outcome_"+outcome] += 1
        counts["changed_"+str(differences)] += 1
        counts["outcome_"+outcome+"_changes_"+str(differences)] += 1
        counts["target_"+str(target)+"_"+outcome] += 1
        examples.setdefault(outcome+"_changes_"+str(differences),seed)
    assert counts["old_wins"] + counts["outcome_rescue"] - counts["outcome_regression"] == counts["new_wins"]
    assert counts["total"] == counts["ended_by_four"] + counts["reached_penultimate"]
    result = {"start":start, "deals":count, "audited":min(audit,count),
              "counts":dict(sorted(counts.items())), "first_examples":examples}
    print("FIVE_TEAM_GAIN_ANATOMY "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--audit",type=int,default=32)
    args = parser.parse_args()
    cohort(args.start,args.count,args.audit)
