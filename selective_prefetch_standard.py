"""Session 60: public-target-conditioned successor prefetch, STANDARD 4/5/6.

The last physical target+1 can be wagered one round early. Previously the
wager was made whenever its owner lacked target. This experiment partitions
the wager by the PUBLIC number (0,1,2) of target cards already revealed.
Those counts, NOT opponents' private hands, define each prearranged gate.

The FOUR base uses PrefetchAwareRankedClock even for selective gates:
its inverse-action decoder conservatively suppresses an inference whenever
a public target+1 singleton reveal COULD have been an override. This remains
sound for all tested subsets and does not reuse the invalid old decoder.

DO NOT promote a FIVE or SIX simple-clock gain to their Bayesian champions.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from prefetch_aware_standard import candidate, paired


GATES = {
    # Three publicly spent target copies mean a doomed game. Keep the
    # original action there in EVERY arm: it cannot affect victory and must
    # not masquerade as an intervention in transcript-change counts.
    "all": frozenset((0, 1, 2, 3)),
    "none": frozenset((3,)),
    "only0": frozenset((0, 3)),
    "only1": frozenset((1, 3)),
    "only2": frozenset((2, 3)),
    "atleast1": frozenset((1, 2, 3)),
    "not1": frozenset((0, 2, 3)),
}


@dataclass(frozen=True)
class SelectivePrefetch:
    base: object
    accepted_target_counts: frozenset

    def __call__(self, hand, target, history, player, rng):
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        if shown[target] == 2 and target in hand:
            return target
        # Preserve the previously proven local baseline exactly.
        ordinary = self.base(hand, target, history, player, rng)
        if (target not in hand and target < 10
                and target + 1 in hand and shown[target+1] == 2
                and shown[target] in self.accepted_target_counts):
            return target + 1
        return ordinary


def arms(players):
    if players not in (4, 5, 6):
        raise ValueError("STANDARD only")
    incumbent = candidate(players)
    ordinary = incumbent.base
    result = {"incumbent": incumbent}
    result.update({name: SelectivePrefetch(ordinary, counts)
                   for name, counts in GATES.items()})
    return result


def cohort(players, start, n, audit=32):
    policies = arms(players)
    outcomes = {name: bytearray(n) for name in policies}
    witnesses = {}
    changed = {name: 0 for name in policies}
    for k in range(n):
        seed = start + k
        hands = deal(players, Random(seed))
        baseline_trace = None
        for name, policy in policies.items():
            win, transcript = play(hands, policy, Random(seed+10_000_000),
                                   trace=True, cards_per_turn=1)
            outcomes[name][k] = int(win)
            if name == "incumbent":
                baseline_trace = transcript
            elif transcript != baseline_trace:
                changed[name] += 1
            if k < audit:
                assert (independent_replay(hands, transcript) > 10) == win
                remaining = [list(h) for h in hands]
                for rnd, (before, moves, after) in enumerate(transcript):
                    assert [s for s,_ in moves] == [
                        s for s,h in enumerate(remaining) if h]
                    for s,v in moves:
                        remaining[s].remove(v)
                    if players == 4:
                        clock = policy.base.baseline if name == "incumbent" else policy.base.baseline
                        absences = clock.public_absences(transcript[:rnd+1])
                        for p, hand in enumerate(remaining):
                            assert not (set(hand) & absences[p]), (
                                name, seed, rnd, p, hand, absences[p])
            if name != "incumbent" and outcomes[name][k] != outcomes["incumbent"][k]:
                witnesses.setdefault((name, "rescue" if win else "regression"), seed)
        assert baseline_trace is not None
        if k < audit:
            # The all-gate candidate must be literally the incumbent:
            # same first action, continuing public transcript and result.
            a = play(hands, policies["all"], Random(seed+10_000_000),
                     trace=True, cards_per_turn=1)
            b = play(hands, policies["incumbent"], Random(seed+10_000_000),
                     trace=True, cards_per_turn=1)
            assert a == b, (players, seed, a, b)
    print("SELECTIVE_PREFETCH",players,start,n,
          "incumbent_wins",sum(outcomes["incumbent"]),flush=True)
    for name in GATES:
        r,l,d,h=paired(outcomes[name],outcomes["incumbent"])
        print("SELECTIVE_ARM",name,"wins",sum(outcomes[name]),
              "rescues",r,"regressions",l,
              "delta_pp",d,"half95_pp",h,
              "changed_deals",changed[name],
              "first_rescue",witnesses.get((name,"rescue")),
              "first_regression",witnesses.get((name,"regression")),
              flush=True)
    return outcomes


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4,5,6))
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=32)
    args=p.parse_args()
    cohort(args.players,args.start,args.count,audit=args.audit)
