"""Frozen independent FOUR STANDARD comparison of two early protection models.

- raw_safe: mathematically no-regret wrapper of unchanged WitnessedPrefetchFour.
  Its original rank decoder is NOT always factually sound on altered history;
  this is acknowledged, not misreported as a valid absence certificate.
- sound_safe: conservative public-only inverse-choice decoder, which preserves
  honest deductions but may regress because it differs before a shield fires.

Both are legitimate legal one-card policies. Only the outside auditor reads
opponent residual hands, never either playable protocol.
"""
from random import Random
from collections import Counter
from game import deal,play
from final_round_reservation import independent_replay
from early_shield_four import EarlyShieldFour
from early_shield_sound_four import strategy
from last_copy_shield_standard import champion,paired


def cohort(start,n,audit=180):
    ref=champion(4)
    arms={
        "WitnessedPrefetchFour":ref,
        "EarlyShieldRawSafe":EarlyShieldFour(ref,"safe"),
        "EarlyShieldSoundSafe":strategy("safe")
    }
    out={k:bytearray(n) for k in arms}
    first={}
    changes=Counter()
    false_sound=0
    for i in range(n):
        seed=start+i
        hands=deal(4,Random(seed))
        transcripts={}
        for name,p in arms.items():
            won,tr=play(hands,p,Random(seed+10_000_000),
                        trace=True,cards_per_turn=1)
            out[name][i]=won
            transcripts[name]=tr
            if i<audit:
                assert (independent_replay(hands,tr)>10)==won
                if name=="EarlyShieldSoundSafe":
                    remaining=[list(h) for h in hands]
                    for rnd,(_t,moves,_after) in enumerate(tr):
                        for seat,value in moves:remaining[seat].remove(value)
                        absences=p.base.base.baseline.public_absences(tr[:rnd+1])
                        for seat,h in enumerate(remaining):
                            false_sound+=int(bool(set(h)&absences[seat]))
        assert not (out["WitnessedPrefetchFour"][i] and
                    not out["EarlyShieldRawSafe"][i]),seed
        for name in list(arms)[1:]:
            if transcripts[name]!=transcripts["WitnessedPrefetchFour"]:
                changes[name]+=1
            if out[name][i]!=out["WitnessedPrefetchFour"][i]:
                first.setdefault((name,"rescue" if out[name][i] else "regression"),seed)
    assert false_sound==0,("false conservative public inferences",false_sound)
    print("FROZEN_EARLY_FOUR",start,n,
          "reference_wins",sum(out["WitnessedPrefetchFour"]),
          "public_sound_false_assertions",false_sound,flush=True)
    for name in list(arms)[1:]:
        r,l,d,h=paired(out[name],out["WitnessedPrefetchFour"])
        print("EARLY_FOUR_HOLDOUT",name,"wins",sum(out[name]),
              "rescues",r,"regressions",l,
              "delta_pp",round(d,5),"half95_pp",round(h,5),
              "changed",changes[name],
              "first_rescue",first.get((name,"rescue")),
              "first_regression",first.get((name,"regression")),flush=True)
    return out


if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("start",type=int)
    a.add_argument("n",type=int)
    a.add_argument("--audit",type=int,default=180)
    x=a.parse_args()
    cohort(x.start,x.n,x.audit)
