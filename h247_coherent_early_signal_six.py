"""H247: timely SIX obsolete bit/erasure with correct altered-opening posterior.

The receiver uses ONLY its private cards plus public attributable plays.
The posterior enumerates hypothetical original physical deals under THIS
changed policy (see exact_public_team_six h247_one_shot reference).
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h246_one_round_erasure import sender_action, receiver_decode
from h245_one_round_channel import remaining_after
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six
from exact_public_team_six import exact_public_team_plan_six

STARTS = (1747600000, 1748600000)
GAMES = 200
SENDER = 0
RECEIVER = 1


@dataclass(frozen=True)
class H247Opening:
    """Full deterministic first-three-round policy for Bayesian replay."""

    def __call__(self, hand, target, history, seat, rng):
        baseline = pre_h191_standard(6)(hand,target,history,seat,rng)
        if len(history) == 1 and seat == SENDER and target >= 3:
            bit = int(target in hand)
            # Valid for eligible {1,2}, and visibly encoded erasure otherwise.
            if 1 in hand and 2 in hand:
                return sender_action(hand,target,bit)
            if baseline >= 3:
                return baseline
            return sender_action(hand,target,bit)

        if len(history) == 2 and seat == RECEIVER:
            signal_target = history[1][0]
            if signal_target >= 3 and target == signal_target:
                public_signal = dict(history[1][1])[SENDER]
                bit = receiver_decode(public_signal,signal_target)
                if bit == 0 and target in hand:
                    return target
                if bit == 1 and baseline == target and target in hand:
                    obsolete = [v for v in hand if v < target]
                    if obsolete:
                        return min(obsolete)
        return baseline


@dataclass(frozen=True)
class H247CoherentSix:
    """Changed opening and original-deal posterior at fourth public round."""

    def __call__(self,hand,target,history,seat,rng):
        if len(history) != 3 or len(hand) != 2:
            return H247Opening()(hand,target,history,seat,rng)
        tables,mass,stats = exact_public_team_plan_six(
            tuple(history),10000,2,"best","h247_one_shot","initial","portfolio")
        if not tables:
            return pre_h126_six()(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H247 true current pair excluded from "
                                  "new original-physical posterior",seat,own))
        chosen=tables[seat][own]
        if chosen not in hand:
            raise AssertionError("nonphysical original card chosen")
        return chosen


def paired_exact_p(rescues,regressions):
    d=rescues+regressions
    if d == 0:
        return 1.0
    return min(1.0,2*sum(comb(d,k) for k in range(min(rescues,regressions)+1))/2**d)


def audit_signal(hands, history):
    stats=Counter()
    if len(history) < 2 or history[1][0] < 3:
        return stats
    own=remaining_after(hands,history[:1])[SENDER]
    eligible=1 in own and 2 in own
    action=dict(history[1][1])[SENDER]
    bit=receiver_decode(action,history[1][0])
    if eligible:
        if bit != int(history[1][0] in own):
            raise AssertionError("private rank bit not faithfully transmitted")
        stats["received_bit"]+=1
        stats["received_bit_"+str(bit)]+=1
    else:
        if bit is not None:
            raise AssertionError("erasures must never spoof bits")
        stats["received_erasure"]+=1
    if len(history)>2:
        before,moves,_after=history[2]
        own2=remaining_after(hands,history[:2])[RECEIVER]
        baseline=pre_h191_standard(6)(tuple(own2),before,history[:2],
                                      RECEIVER,Random(0))
        observed=dict(moves)[RECEIVER]
        if observed != baseline:
            stats["receiver_override"]+=1
    return stats


def cohort(start,n):
    if start not in STARTS or not 2 <= n <= GAMES:
        raise ValueError("unregistered H247 cohort or sample count")
    stats=Counter()
    first={}
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        if tuple(map(len,hands)) != (5,)*6:
            raise AssertionError("original SIX hand size")
        outcomes={}
        histories={}
        for name,policy in (
                ("H196",champion_standard(6)),
                ("H247",H247CoherentSix())):
            won,history=play(hands,policy,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            if (independent_replay(hands,history)>10) != won:
                raise AssertionError("independent original engine mismatch")
            outcomes[name]=int(won)
            histories[name]=history
        stats["games"]+=1
        for name in outcomes:
            stats[name+"_actual_wins"]+=outcomes[name]
        stats.update(audit_signal(hands,histories["H247"]))
        if histories["H196"] != histories["H247"]:
            stats["changed_public_trajectories"]+=1
            first.setdefault("changed",seed)
        if outcomes["H247"] and not outcomes["H196"]:
            stats["rescues"]+=1
            first.setdefault("rescued",seed)
        if outcomes["H196"] and not outcomes["H247"]:
            stats["regressions"]+=1
            first.setdefault("regressed",seed)
        if (i+1)%25==0:
            print("H247_PROGRESS",start,i+1,flush=True)
    if stats["rescues"]-stats["regressions"] != (
            stats["H247_actual_wins"]-stats["H196_actual_wins"]):
        raise AssertionError("wrong matched outcome accounting")
    output=dict(start=start,games=n,counts=dict(sorted(stats.items())),
                first_seeds=first,
                paired_exact_p=paired_exact_p(stats["rescues"],stats["regressions"]))
    print("H247_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int)
    parser.add_argument("games",type=int)
    args=parser.parse_args()
    cohort(args.start,args.games)
