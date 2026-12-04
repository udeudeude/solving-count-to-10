"""Independent physical-hand audit of false rank absences after early FOUR shield.

Physical opponent hands enter THIS OBSERVER ONLY. The three game policies
see only own hands plus public attributed action history.
"""
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from early_shield_four import EarlyShieldFour
from early_shield_sound_four import strategy as sound_strategy
from last_copy_shield_standard import champion, paired


def examine(start, n, audit=150):
    policies = {"baseline": champion(4),
                "raw": EarlyShieldFour(champion(4),"safe"),
                "sound": sound_strategy("safe")}
    out = {name: bytearray(n) for name in policies}
    errors = Counter()
    first = {}
    games_wrong = Counter()
    beliefs = Counter()
    affected = Counter()
    for i in range(n):
        seed = start+i
        hands = deal(4, Random(seed))
        for name,policy in policies.items():
            won,trace = play(hands,policy,Random(seed+10_000_000),
                              trace=True,cards_per_turn=1)
            out[name][i]=won
            if i<audit:
                assert (independent_replay(hands,trace)>10)==won
            if name=="baseline":
                dec = policy.base.baseline.public_absences
            elif name=="raw":
                dec = policy.base.base.baseline.public_absences
            else:
                dec = policy.base.base.baseline.public_absences
            rem = [list(h) for h in hands]
            any_wrong=False
            for r,(_before,moves,_after) in enumerate(trace):
                for p,v in moves:
                    rem[p].remove(v)
                implied=dec(trace[:r+1])
                for p, hand in enumerate(rem):
                    guesses=implied[p]
                    known=guesses.intersection(hand)
                    beliefs[name]+=len(guesses)
                    if known:
                        errors[name]+=len(known)
                        any_wrong=True
                        first.setdefault(name,(seed,r,p,tuple(sorted(known)),
                                               tuple(sorted(hand))))
            games_wrong[name]+=any_wrong
        if out["raw"][i]!=out["sound"][i]:
            affected["raw_beats_sound"]+=bool(out["raw"][i])
            affected["sound_beats_raw"]+=bool(out["sound"][i])
            if i<audit:
                first.setdefault("policy_divergence",seed)
    print("FOUR_INFERENCE_AUDIT",start,n,
          "wins",{k:sum(v) for k,v in out.items()},
          "false_claims",dict(errors),"false_deals",dict(games_wrong),
          "all_claims",dict(beliefs),"first",first,
          "disagreements",dict(affected),flush=True)
    for name in ("raw","sound"):
        print("FOUR_INFERENCE_PAIRED",name,"vs_baseline",
              paired(out[name],out["baseline"]),flush=True)
    print("FOUR_INFERENCE_PAIRED raw_vs_sound",
          paired(out["raw"],out["sound"]),flush=True)


if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument("start",type=int)
    a.add_argument("n",type=int)
    a.add_argument("--audit",type=int,default=150)
    x=a.parse_args()
    examine(x.start,x.n,x.audit)
