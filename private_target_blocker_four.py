"""FOUR STANDARD: sound zero-regret target-monopoly blocker rescue.

A player publicly knows three copies per value and privately sees their hand.
If they personally own ALL remaining target cards, revealing one now makes
the current target unique. If the prior policy instead would discard the
last surviving copy of a later v, that action is irretrievably fatal: none
of their teammates can supply the target on the same round, so v cannot
count, leaving zero v for later.

The only new public symbol emitted by the override is exactly the target.
The established ranked-absence decoder already refuses to derive
high-card inverse-choice facts from target itself, hence remains SOUND.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from early_shield_four import EarlyShieldFour
from early_shield_sound_four import strategy as sound_early
from last_copy_shield_standard import champion, paired


@dataclass(frozen=True)
class PrivateTargetBlockerFour:
    base: object

    def __call__(self, hand, target, history, player, rng):
        normal = self.base(hand, target, history, player, rng)
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        if (normal > target and shown[normal] == 2 and target in hand
                and hand.count(target) == 3 - shown[target]
                and all(shown[v] < 3 for v in range(target, 11))):
            return target
        return normal


def policies():
    previous = champion(4)
    sound = sound_early("obsolete")
    # Include a higher-scoring LEGAL but potentially epistemically
    # unsound reference, without certifying its inferences.
    raw = EarlyShieldFour(previous, "safe")
    return {"previous": previous, "sound": sound,
            "target_blocker": PrivateTargetBlockerFour(sound),
            "raw_reference": raw}


def cohort(start, count, audit=160):
    arms = policies()
    scores = {name: bytearray(count) for name in arms}
    changed = 0
    witnesses = {}
    for i in range(count):
        seed = start + i
        hands = deal(4, Random(seed))
        traces = {}
        for name, policy in arms.items():
            win, trace = play(hands, policy, Random(seed+10_000_000),
                              trace=True, cards_per_turn=1)
            scores[name][i] = win
            traces[name] = trace
            if i < audit:
                assert (independent_replay(hands, trace) > 10) == win
                remaining = [list(hand) for hand in hands]
                for rnd, (_, moves, _) in enumerate(trace):
                    assert [seat for seat, val in moves] == [
                        seat for seat, hand in enumerate(remaining) if hand]
                    for seat, val in moves:
                        remaining[seat].remove(val)
                    if name in ("sound", "target_blocker"):
                        decoder = (policy.base.base.base.baseline
                                   if name == "target_blocker"
                                   else policy.base.base.baseline)
                        absent = decoder.public_absences(trace[:rnd+1])
                        for seat, hand in enumerate(remaining):
                            assert not (set(hand) & absent[seat]), (
                                name, seed, rnd, seat,
                                set(hand) & absent[seat])
        assert not (scores["sound"][i] and
                    not scores["target_blocker"][i]), (
                    "private blocker dominance violation", seed)
        old, new = traces["sound"], traces["target_blocker"]
        if old != new:
            changed += 1
            j = next(j for j, (a,b) in enumerate(zip(old,new)) if a!=b)
            assert old[:j] == new[:j]
            before, old_moves, _ = old[j]
            new_moves = dict(new[j][1])
            spent = Counter(v for _, moves, _ in old[:j]
                            for _,v in moves)
            rem = [list(h) for h in hands]
            for _, moves, _ in old[:j]:
                for seat, v in moves:
                    rem[seat].remove(v)
            changed_seats = 0
            for seat, v in old_moves:
                if v != new_moves[seat]:
                    changed_seats += 1
                    assert v > before and spent[v] == 2
                    assert new_moves[seat] == before
                    assert rem[seat].count(before) == 3-spent[before]
            assert changed_seats
            assert not scores["sound"][i]
            witnesses.setdefault("first_divergence", seed)
        if scores["target_blocker"][i] != scores["sound"][i]:
            witnesses.setdefault("additional_rescue", seed)
    print("PRIVATE_TARGET_FOUR",start,count,"wins",
          {name:sum(values) for name,values in scores.items()},
          "changed",changed,"first",witnesses,flush=True)
    for name in ("sound","previous","raw_reference"):
        r,l,d,h=paired(scores["target_blocker"],scores[name])
        print("PRIVATE_TARGET_FOUR_PAIRED", "vs", name,
              "rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return scores


if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=160)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
