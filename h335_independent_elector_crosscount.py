"""H335: independent FOUR/FIVE/SIX original-deck public nomination replication.

A challenge to the H333 intuitive claim that more public features always help.
Training is frozen on H333 TRAIN_SEEDS (distinct from these two NEW test sets).
Private hidden ownership labels are used ONLY by this OFFLINE evaluator.
A playable elector receives only precommitted table and attributed public play.

H335 reports phase-zero single-target-claim opportunities, NOT game wins.
"""
import argparse
import json
from collections import Counter
from math import exp, lgamma, log
from random import Random

from game import deal
from h333_public_nominee_census import (
    P, TRAIN_N, TRAIN_SEEDS, TEST_SEEDS, first_public, owned,
    phasezero, public_owner, train,
)

STARTS = {p: (5531000000 + p*1000000, 5532000000 + p*1000000)
          for p in P}
DEALS = 30000


def binomial_p_two_sided(rescues, regressions):
    """Numerically stable 2-sided exact-binomial tail (floating roundoff)."""
    n = rescues + regressions
    if n == 0:
        return 1.0
    k = min(rescues, regressions)
    log_at_k = (lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)
                - n*log(2))
    x = exp(log_at_k)  # Can underflow only when the p-value is negligible.
    acc = x
    for j in range(k, 0, -1):
        x *= j/(n-j+1)
        acc += x
        if x < acc*1e-15:
            break
    return min(1.0, 2*acc)


def evaluate(players, start, count=DEALS, training_size=TRAIN_N):
    if players not in P or start not in STARTS[players]:
        raise ValueError("H335 only frozen new original-deck cohorts")
    if not 100 <= count <= DEALS or training_size != TRAIN_N:
        raise ValueError("frozen 20k disjoint training, 100..30k validation")
    assert start > max(TEST_SEEDS[players]) + 100000
    assert start > TRAIN_SEEDS[players] + TRAIN_N
    table = train(players, TRAIN_N)
    assert table["n"] == players
    totals = Counter()
    witnesses = {}
    pair_modes = (("public_card", "seat_prior"),
                  ("public_card", "fixed"),
                  ("seat_prior", "fixed"))
    for i in range(count):
        seed = start+i
        physical = deal(players, Random(seed))
        assert tuple(map(len,physical)) == ((8,8,7,7) if players==4
                                             else (30//players,)*players)
        state = phasezero(physical, seed)
        totals["deals"] += 1
        if state is None:
            continue
        public, copies = state
        assert public == first_public(physical,seed)
        assert sum(copies) == 3
        t = public[2]
        assert t <= 10
        assert not any(rank==t for seat,rank in public[1])
        monopolist = max(copies) == 3
        if monopolist:
            totals["private_triple_monopoly"] += 1
        nominees = {mode:public_owner(public,players,table,mode)
                    for mode in ("fixed","seat_prior","public_card")}
        hit = {mode:int(monopolist or copies[seat]>0)
               for mode,seat in nominees.items()}
        totals["phasezero"] += 1
        for mode in nominees:
            totals[mode+"_hit"] += hit[mode]
            totals[mode+"_seat_"+str(nominees[mode])] += 1
        for left,right in pair_modes:
            label=left+"_vs_"+right
            totals[label+"_changed_nominee"] += (nominees[left]!=nominees[right])
            if hit[left] and not hit[right]:
                totals[label+"_rescues"] += 1
                witnesses.setdefault(label+"_rescue",seed)
            elif hit[right] and not hit[left]:
                totals[label+"_regressions"] += 1
                witnesses.setdefault(label+"_regression",seed)
        if i<30:
            # All legal live nominee calls are pure public/history operations.
            for mode in nominees:
                assert nominees[mode] == public_owner(tuple(public), players,
                                                       table, mode)
        if (i+1)%5000 == 0:
            print("H335_PROGRESS",players,start,i+1,totals["phasezero"],
                  flush=True)
    result={"players":players, "start":start, "deals":count,
            "training_start":TRAIN_SEEDS[players], "training_deals":TRAIN_N,
            "opening_reference":("H317 duplicate_cyclic" if players==6
                                 else "H262" if players==4 else "H216"),
            "original_deck":True, "postdeal_discussion":False,
            "actual_win_rates":False,
            "counts":dict(sorted(totals.items())),
            "paired_p":{a+"_vs_"+b:binomial_p_two_sided(
                totals[a+"_vs_"+b+"_rescues"],
                totals[a+"_vs_"+b+"_regressions"]) for a,b in pair_modes},
            "witnesses":witnesses}
    print("H335_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=P)
    parser.add_argument("start",type=int)
    parser.add_argument("deals",nargs="?",type=int,default=DEALS)
    args=parser.parse_args()
    evaluate(args.players,args.start,args.deals)
