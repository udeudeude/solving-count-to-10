"""Frozen prospective replication of higher-index spare SIX Bayesian specialist.

The challenger is selected from exploratory 4366/4376 cohorts, not from the
new confirmatory seeds. The comparator and exact role definition are frozen.
All hands use the canonical 30 physical cards. Source game and independent
trace replayer agree; no policy ever receives an opponent's real cards.
"""
from collections import Counter
from random import Random

from game import deal, play
from last_copy_shield_standard import champion, paired
from policy_conditioned_posterior import actual_shield
from conditioned_spare_six import ConditionedSpareSix
from final_round_reservation import independent_replay


def replicate(start, count, audit=45):
    if count < 2:
        raise ValueError("need at least two paired games")
    reference = actual_shield(6)
    arms = {
        "advanced_champion": champion(6),
        "safe_shield": reference,
        "conditioned_spare_high": ConditionedSpareSix(reference, "high"),
    }
    outcome = {name: bytearray(count) for name in arms}
    first = {}
    changes = Counter()
    for i in range(count):
        seed = start + i
        physical_hands = deal(6, Random(seed))
        traces = {}
        for name, policy in arms.items():
            won, transcript = play(physical_hands, policy,
                                    Random(seed+10_000_000),
                                    cards_per_turn=1, trace=True)
            outcome[name][i] = won
            traces[name] = transcript
            if i < audit:
                assert (independent_replay(physical_hands, transcript)>10) == won
                assert all(tuple(p for p, _ in moves) == tuple(range(6))
                           for _, moves, _ in transcript)
        if outcome["advanced_champion"][i] and not outcome["safe_shield"][i]:
            raise AssertionError(("safe early-shield theorem violated", seed))
        assert traces["safe_shield"][:3] == traces["conditioned_spare_high"][:3]
        if traces["safe_shield"] != traces["conditioned_spare_high"]:
            changes["altered_fourth_round_transcript"] += 1
        for ref in ("safe_shield","advanced_champion"):
            if outcome["conditioned_spare_high"][i] and not outcome[ref][i]:
                first.setdefault((ref,"rescued"),seed)
            if outcome[ref][i] and not outcome["conditioned_spare_high"][i]:
                first.setdefault((ref,"regressed"),seed)
    print("SPARE_HIGH_REPLICATION",start,count,
          "wins",{name:sum(x) for name,x in outcome.items()},
          "changes",dict(changes),"witnesses",first,flush=True)
    for reference in ("safe_shield","advanced_champion"):
        r,l,d,h = paired(outcome["conditioned_spare_high"],outcome[reference])
        print("SPARE_HIGH_PAIRED",start,count,"versus",reference,
              "rescued",r,"regressed",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return outcome


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--audit",type=int,default=45)
    a=parser.parse_args()
    replicate(a.start,a.count,a.audit)
