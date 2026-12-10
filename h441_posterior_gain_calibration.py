"""H441: exact posterior expected-uplift calibration on frozen H438 development.

Measures probabilities under the ORIGINAL full physical opening-conditioned
world distribution, not a sampled-world estimate or hidden-hand oracle.
The pre-existing H438 winner bytes provide the independent empirical pairing.
"""
import argparse
import json
from collections import Counter
from pathlib import Path
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from game import deal, play
from standard_champions import pre_h191_standard
from h440_independent_h438_audit import ARCHIVE, archival_verify, parse_flags

STARTS=(20406560000,20406561000)
GAMES=300


class EndOfPublicOpening(Exception):
    def __init__(self, history):
        super().__init__("third simultaneous row complete")
        self.history=history


def original_public_prefix(hands, seed):
    """Stop BEFORE any fourth decision, without generating new hidden worlds.

    Every seat makes exactly the existing H196 first-three reference choices.
    An early count to eleven returns a legitimate shorter winning history.
    """
    reference=pre_h191_standard(6)
    def cut_policy(hand, target, history, seat, rng):
        if len(history)==3:
            raise EndOfPublicOpening(tuple(history))
        return reference(hand, target, history, seat, rng)
    try:
        won, history=play(hands,cut_policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
        if not won or len(history)>3:
            raise AssertionError("opening-only policy never plays round four")
        return tuple(history), True
    except EndOfPublicOpening as ex:
        if len(ex.history)!=3:
            raise AssertionError("cutting before full third row")
        return ex.history, False


def score_public_prefix(history):
    if len(history)<3 or history[-1][2]>10:
        return dict(eligible=False, mass=0, delta_mass=0,
                    delta_prob=0.0, old_score=0, new_score=0)
    old,mass0,s0=exact_public_team_plan_six(
        tuple(history),10000,2,"best","h116","initial","portfolio",False)
    new,mass1,s1=exact_public_team_plan_six(
        tuple(history),10000,2,"best","h116","initial","portfolio",True)
    if bool(old)!=bool(new) or mass0!=mass1:
        raise AssertionError("same physically eligible posterior required")
    if not old:
        if mass0 or mass1:
            raise AssertionError("fallback must contain zero enumerated mass")
        return dict(eligible=False,mass=0,delta_mass=0,
                    delta_prob=0.0,old_score=0,new_score=0)
    if s0[0]!=s1[0] or not 0<=s0[2]<=s1[2]<=mass0:
        raise AssertionError(("rank-world mismatch or false positive dominance",s0,s1,mass0))
    delta=s1[2]-s0[2]
    return dict(eligible=True,mass=mass0,delta_mass=delta,
                delta_prob=delta/mass0,old_score=s0[2],new_score=s1[2])


def analyze(start, games=300):
    if start not in STARTS or games != GAMES:
        raise ValueError("fixed 300-original-deal H438 development blocks")
    source=json.loads(ARCHIVE.read_text())
    archival_verify(source)
    block=next(x for x in source["cohorts"] if x["start"]==start)
    old=parse_flags(block["flags_hex"]["H196"],games)
    new=parse_flags(block["flags_hex"]["H438"],games)
    result=Counter()
    expected=0.0
    strictly_positive=[]
    first={}
    for k in range(games):
        seed=start+k
        physical=deal(6,Random(seed))
        prefix,early=original_public_prefix(physical,seed)
        if early:
            result["early"]+=1
            if not (old[k] and new[k]):
                raise AssertionError(("early victory winner mismatch",seed))
            continue
        stats=score_public_prefix(prefix)
        if not stats["eligible"]:
            result["fallback"]+=1
        else:
            result["available"]+=1
            if stats["delta_mass"]>0:
                result["positive"]+=1
                gain=stats["delta_prob"]
                expected+=gain
                strictly_positive.append(dict(seed=seed,expected_gain=gain,
                                              old_score=stats["old_score"],
                                              new_score=stats["new_score"],
                                              posterior_mass=stats["mass"],
                                              observed_difference=int(new[k])-int(old[k])))
                first.setdefault("first_positive",seed)
    if (result["positive"] != block["mechanism"]["strict_exact_mass_gain"] or
            result["available"] != block["mechanism"]["posterior_available"] or
            result["fallback"] != block["mechanism"]["public_fallback"]):
        raise AssertionError(("independently reconstructed public-prefix mechanism differs from source",
                              dict(result),block["mechanism"]))
    observations=sum(int(b)-int(a) for a,b in zip(old,new))
    source_strict_positive={"rescues":sum(row["observed_difference"]>0 for row in strictly_positive),
                            "regressions":sum(row["observed_difference"]<0 for row in strictly_positive)}
    if source_strict_positive["rescues"] != block["paired"]["rescues"] or source_strict_positive["regressions"] != block["paired"]["regressions"]:
        raise AssertionError("every real winner change must have a strictly positive score improvement")
    if first.get("first_positive")!=block["first_witnesses"].get("first_exact_gain"):
        raise AssertionError("first strict gain differs from original source")
    out=dict(experiment="H441", players=6, start=start, games=games,
             early=result["early"],posterior_available=result["available"],
             world_cap_fallback=result["fallback"],
             public_prefix_positive_gains=result["positive"],
             predicted_extra_victories_sum=expected,
             predicted_delta_percentage_points=100*expected/games,
             observed_extra_victories=observations,
             observed_delta_percentage_points=100*observations/games,
             real_rescues_in_positive_states=source_strict_positive["rescues"],
             real_regressions_in_positive_states=source_strict_positive["regressions"],
             max_local_posterior_lift=max((x["expected_gain"] for x in strictly_positive),default=0.),
             first_positive=first.get("first_positive"),
             top_lifts=sorted(strictly_positive,key=lambda x:x["expected_gain"],reverse=True)[:12],
             historical_development_only=True,
             conditional_expected_gain_not_an_observed_victory=True,
             caveat="Exact posterior predicted gains conditional on original-deal H196 opening; no new live strategy, holdout or population certainty.")
    print("H441_CALIBRATION_COMPLETE " + json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,choices=STARTS,required=True)
    ap.add_argument("--games",type=int,default=GAMES)
    args=ap.parse_args()
    analyze(args.start,args.games)
