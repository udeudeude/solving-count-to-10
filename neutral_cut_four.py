"""FOUR STANDARD: a private losing-card cut with inference-neutral rescue symbols.

On a provably fatal final reveal of some future v, intercept it if the
same seat monopolizes either (a) the current target, or (b) the lone
remaining immediate successor target+1. Play that monopolized card.

Both possible NEW public output symbols are already exempt from the
established FOUR inverse-rank decoder: target by the horizon guard,
or singleton target+1 by the singleton-prefetch ambiguity guard.

Thus the previously SOUND early shield remains epistemically sound,
while this wrapper is pointwise non-regressive against it.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from early_shield_sound_four import strategy as sound_early
from final_round_reservation import independent_replay
from last_copy_shield_standard import champion, paired
from private_target_blocker_four import PrivateTargetBlockerFour


@dataclass(frozen=True)
class NeutralCutFour:
    base: object

    def __call__(self, hand, target, history, player, rng):
        normal = self.base(hand, target, history, player, rng)
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        if normal <= target or shown[normal] != 2:
            return normal
        if any(shown[v] == 3 for v in range(target, 11)):
            return normal
        if target in hand and hand.count(target) == 3 - shown[target]:
            return target
        successor = target+1
        if (successor < normal and successor in hand
                and shown[successor] == 2):
            return successor
        return normal


def policies():
    sound = sound_early("obsolete")
    return {"previous": champion(4), "sound": sound,
            "target_only": PrivateTargetBlockerFour(sound),
            "neutral_cut": NeutralCutFour(sound)}


def cohort(start, count, audit=180):
    arms = policies()
    outcomes = {name: bytearray(count) for name in arms}
    first = {}
    changes = 0
    for i in range(count):
        seed = start+i
        hands = deal(4, Random(seed))
        traces = {}
        for name, policy in arms.items():
            win, hist = play(hands, policy, Random(seed+10_000_000),
                             trace=True,cards_per_turn=1)
            outcomes[name][i] = win
            traces[name] = hist
            if i < audit:
                assert (independent_replay(hands,hist)>10)==win
                if name in ("sound","target_only","neutral_cut"):
                    rem = [list(h) for h in hands]
                    decoder = (policy.base.base.base.baseline
                               if name!="sound" else policy.base.base.baseline)
                    for r, (_, moves, _) in enumerate(hist):
                        assert [seat for seat,v in moves] == [
                            seat for seat,hand in enumerate(rem) if hand]
                        for seat,v in moves:rem[seat].remove(v)
                        absent = decoder.public_absences(hist[:r+1])
                        for seat,hand in enumerate(rem):
                            assert not (set(hand)&absent[seat]),(
                                name,seed,r,seat,set(hand)&absent[seat])
        assert not (outcomes["sound"][i] and not outcomes["neutral_cut"][i]),(
            "neutral cut theorem failed",seed)
        old,new=traces["sound"],traces["neutral_cut"]
        if old!=new:
            changes+=1
            j=next(j for j,(a,b) in enumerate(zip(old,new)) if a!=b)
            assert old[:j]==new[:j]
            t,moves,_=old[j]
            chosen=dict(new[j][1])
            shown=Counter(v for _,ms,_ in old[:j] for _,v in ms)
            remaining=[list(hand) for hand in hands]
            for _,ms,_ in old[:j]:
                for seat,v in ms: remaining[seat].remove(v)
            count_changed=0
            for seat,v in moves:
                if chosen[seat]==v:continue
                count_changed+=1
                assert v>t and shown[v]==2
                k=chosen[seat]
                assert k in (t,t+1) and k<v
                assert remaining[seat].count(k)==3-shown[k]
                assert k==t or shown[k]==2
            assert count_changed and not outcomes["sound"][i]
            first.setdefault("first_intervention",seed)
        if outcomes["neutral_cut"][i]!=outcomes["sound"][i]:
            first.setdefault("first_extra_rescue",seed)
    print("NEUTRAL_CUT_FOUR", start,count,
          "wins",{name:sum(v) for name,v in outcomes.items()},
          "changed",changes,"witness",first,flush=True)
    for reference in ("sound","previous","target_only"):
        r,l,d,h=paired(outcomes["neutral_cut"],outcomes[reference])
        print("NEUTRAL_CUT_PAIRED",reference,
              "rescues",r,"regressions",l,"delta_pp",round(d,6),
              "half95_pp",round(h,6),flush=True)
    return outcomes


if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("start",type=int)
    a.add_argument("count",type=int)
    a.add_argument("--audit",type=int,default=180)
    x=a.parse_args()
    cohort(x.start,x.count,x.audit)
