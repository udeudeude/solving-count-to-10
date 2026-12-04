"""Strict paired showdown: sound inference-neutral FOUR vs raw no-regret shield.

The raw shield is legal, pointwise non-regressive relative to its old
baseline, but can derive false ranked absences after early changes.
The challenger has proven sound attributable public absences.
This study compares ACTUAL terminal wins on identical independent deals.
"""
from collections import Counter
from random import Random
from math import sqrt
from game import deal,play
from early_shield_four import EarlyShieldFour
from early_shield_sound_four import strategy as sound_strategy
from last_copy_shield_standard import champion,paired
from neutral_cut_four import NeutralCutFour
from final_round_reservation import independent_replay


def cohort(start,count,audit=250):
    old=champion(4)
    policies={
        "old":old,
        "raw_safe":EarlyShieldFour(old,"safe"),
        "sound":sound_strategy("obsolete"),
        "neutral_cut":NeutralCutFour(sound_strategy("obsolete")),
    }
    results={name:bytearray(count) for name in policies}
    unsound=Counter()
    witnesses={}
    for i in range(count):
        seed=start+i
        hands=deal(4,Random(seed))
        for name,p in policies.items():
            won,hist=play(hands,p,Random(seed+10_000_000),trace=True,cards_per_turn=1)
            results[name][i]=won
            if i<audit:
                assert (independent_replay(hands,hist)>10)==won
                rem=[list(h) for h in hands]
                for r,(_,moves,_) in enumerate(hist):
                    assert [s for s,v in moves] == [s for s,h in enumerate(rem) if h]
                    for seat,v in moves:rem[seat].remove(v)
                    if name=="neutral_cut":
                        absent=p.base.base.base.baseline.public_absences(hist[:r+1])
                        for seat,hand in enumerate(rem):
                            assert not (set(hand)&absent[seat]),(seed,r,seat)
                    elif name=="raw_safe":
                        absent=p.base.base.baseline.public_absences(hist[:r+1])
                        for seat,hand in enumerate(rem):
                            unsound["raw_false_claims"]+=int(bool(set(hand)&absent[seat]))
        assert not (results["sound"][i] and not results["neutral_cut"][i])
        if results["raw_safe"][i]!=results["neutral_cut"][i]:
            witnesses.setdefault("neutral_rescue" if results["neutral_cut"][i]
                                 else "raw_rescue",seed)
    print("NEUTRAL_RAW_FOUR",start,count,
          "wins",{k:sum(v) for k,v in results.items()},
          "raw_false_claims_in_audit",dict(unsound),
          "first",witnesses,flush=True)
    for ref in ("raw_safe","sound","old"):
        r,l,d,h=paired(results["neutral_cut"],results[ref])
        print("NEUTRAL_RAW_PAIRED",ref,"rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return results


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=250)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
