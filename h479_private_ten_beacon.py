"""H479: prospective legal two-row private rank-10 beacon in 4/5/6 STANDARD.

Purely public/own-card decisions; sender seat0, receiver seat1. No game
policy sees any opponent's remaining hand or unpublished simultaneous move.
"""
import argparse
import json
from collections import Counter
from random import Random
from math import comb

from game import deal, play
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import replay

START={4:4,5:2,6:1} # zero-based first signal turn
SEEDS={n:(20408600000+10000*n,20408601000+10000*n) for n in (4,5,6)}


def decode(history, n):
    """Public 2-row certificate: None erasure, False no 10, True holds 10."""
    start=START[n]
    if len(history)<start+2:
        return None
    first=history[start]
    second=history[start+1]
    initial_target=first[0]
    a=dict(first[1]).get(0)
    b=dict(second[1]).get(0)
    if a is None or b is None or a==b:
        return None
    if not (0<a<initial_target and 0<b<initial_target):
        return None
    return a<b


class H479PrivateTenBeacon:
    def __init__(self, players, baseline=None):
        if players not in START:
            raise ValueError("4/5/6 one-card original STANDARD only")
        self.players=players
        self.baseline=baseline if baseline is not None else champion_standard(players)

    def __call__(self, hand, target, history, seat, rng):
        pos=len(history)
        begin=START[self.players]
        if seat==0 and pos==begin:
            # Commit bit from OWN private rank-10 possession. No hidden hands.
            obsolete=sorted({v for v in hand if v<target})
            if len(obsolete)>=2:
                return obsolete[0] if 10 in hand else obsolete[-1]
        if seat==0 and pos==begin+1:
            # All compared ranks were already obsolete at the FIRST signal row.
            first_target=history[begin][0]
            first_card=dict(history[begin][1])[0]
            remaining=sorted({v for v in hand if v<first_target})
            if first_card<first_target and remaining:
                return remaining[-1] if 10 in hand else remaining[0]
        if pos==begin+2:
            bit=decode(history,self.players)
            if bit is not None:
                # The champion's endgame Bayesian posterior conditions on the
                # champion's OWN original opening. The signal changed that
                # opening, so blindly reusing its tables is mathematically
                # invalid and for FOUR can assert on empty seat support.
                # Frozen smoke-test amendment: intentionally conservative
                # LEGAL terminal fallback, independently evaluated as a
                # complete package, not a correctly conditioned posterior.
                if target==10 and bit is True:
                    if seat==0 and 10 in hand:
                        return 10
                    if seat==1 and 10 in hand:
                        alternatives=sorted(set(v for v in hand if v!=10))
                        if alternatives:
                            return alternatives[0]
                return min(hand)
        return self.baseline(hand,target,history,seat,rng)


def exact_paired_two_sided(rescues,regressions):
    discordant=rescues+regressions
    if discordant==0:
        return 1.0
    tail=sum(comb(discordant,k) for k in range(min(rescues,regressions)+1))
    return min(1.0,2*tail/(2**discordant))


def trial(n,first, games=300):
    if n not in START or first not in SEEDS[n] or not 2<=games<=300:
        raise ValueError("Only frozen 4/5/6 development blocks")
    baseline=bytearray(games)
    beacon=bytearray(games)
    c=Counter()
    examples={}
    for k in range(games):
        seed=first+k
        hands=deal(n,Random(seed))
        prior,history0=play(hands,champion_standard(n),Random(seed+10000000),
                            trace=True,cards_per_turn=1)
        after,history1=play(hands,H479PrivateTenBeacon(n),Random(seed+10000000),
                            trace=True,cards_per_turn=1)
        assert replay(hands,history0,n)==prior
        assert replay(hands,history1,n)==after
        expected=(8,8,7,7) if n==4 else (30//n,)*n
        assert tuple(map(len,hands))==expected
        assert len(history0)<=({4:7,5:6,6:5}[n])
        assert len(history1)<=({4:7,5:6,6:5}[n])
        baseline[k]=int(prior)
        beacon[k]=int(after)
        c["games"]+=1
        c["champion_wins"]+=int(prior)
        c["beacon_wins"]+=int(after)
        c["rescues"]+=int(after and not prior)
        c["regressions"]+=int(prior and not after)
        observed=decode(history1,n)
        if observed is not None:
            c["public_certificates"]+=1
            c["certified_rank10_claims"]+=int(observed)
            c["certified_no10_claims"]+=int(not observed)
            # Auditor-only physical check: never part of a live decision.
            initial=list(hands[0])
            for _before,row,_after in history1[:START[n]]:
                initial.remove(dict(row)[0])
            assert (10 in initial)==observed
        if len(history1)>START[n]+2 and history1[START[n]+2][0]==10 and observed is True:
            c["actionable_bit1_target10"]+=1
        if prior!=after and len(examples)<10:
            examples[str(seed)]={"champion":prior,"beacon":after,
                                 "signal":observed,
                                 "champion_last_target":history0[-1][2],
                                 "beacon_last_target":history1[-1][2]}
        if (k+1)%50==0:
            print("H479_PROGRESS",n,first,k+1,flush=True)
    c["exact_two_sided_p_num"] = None  # computed below; not a test statistic count
    counts=dict(c)
    del counts["exact_two_sided_p_num"]
    out={"experiment":"H479","players":n,"start":first,"games":games,
         "counts":counts,
         "paired_exact_p":exact_paired_two_sided(counts["rescues"],
                                                counts["regressions"]),
         "champion_flags_hex":baseline.hex(),
         "beacon_flags_hex":beacon.hex(),
         "changed_witnesses":examples,
         "claim":"Fresh original-deal legal paired DEVELOPMENT, not a qualified holdout"}
    print("H479_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,required=True,choices=(4,5,6))
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=300)
    args=parser.parse_args()
    trial(args.players,args.start,args.games)
