"""H490: retrospective target-stratified exact terminal-response opportunity.

Replays PREVIOUSLY VERIFIED H475 original development deals and checks every
winner bit against H476's frozen source archive, then stratifies aftergame
clairvoyant repair opportunities by the CURRENT PUBLIC TARGET at the final
selectable row. This is NOT a new championship trial or a playable strategy.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from random import Random
from game import deal, play
from standard_champions import champion_standard
from h475_endgame_hamming_census import (STARTS, PHASE, LIMIT,
    residual_after_prefix, hypercube)
from h476_independent_endgame_hamming_audit import replay

ARCHIVE = Path(__file__).with_name("H476_CAPTURED_H475_ORIGINAL_RECORDS.json")


def load_record(n, start):
    rows=json.loads(ARCHIVE.read_text())["source_job_results"]
    match=[r for r in rows if r["players"]==n and r["start"]==start]
    assert len(match)==1, (n,start,len(match))
    return match[0]


def study(n, start, games=300):
    if n not in STARTS or start not in STARTS[n] or not 2<=games<=300:
        raise ValueError("only verified H475 ORIGINAL development seed blocks")
    archive=load_record(n,start)
    counts=Counter()
    buckets=defaultdict(Counter)
    samples={}
    for i in range(games):
        seed=start+i
        hands=deal(n,Random(seed))
        won, history=play(hands,champion_standard(n),Random(seed+10000000),
                          trace=True,cards_per_turn=1)
        assert replay(hands,history,n)==won
        b=bytes.fromhex(archive["flags_hex"]["champion"])[i]
        assert b==int(won),(n,start,seed,"champion archive mismatch")
        counts["all_games"]+=1
        if len(history)<=PHASE[n]:
            assert won
            assert bytes.fromhex(archive["flags_hex"]["oracle"])[i]==1
            counts["early_wins"]+=1
        else:
            target=history[PHASE[n]][0]
            assert 1<=target<=10
            rem=residual_after_prefix(hands,history,PHASE[n])
            action=tuple(v for _,v in history[PHASE[n]][1])
            oracle=hypercube(n,target,rem,action)
            possible=oracle["distance"] is not None
            assert bytes.fromhex(archive["flags_hex"]["oracle"])[i] == int(possible)
            assert (oracle["distance"] == 0)==won
            label="target_"+str(target)
            B=buckets[label]
            B["seen"]+=1
            B["champion_wins"]+=int(won)
            B["oracle_wins"]+=int(possible)
            if not won:
                B["champion_losses"]+=1
                if possible:
                    B["repairable_losses"]+=1
                    d=oracle["distance"]
                    B["repair_distance_"+str(d)]+=1
                    samples.setdefault(label+"_repair",
                        {"seed":seed,"target":target,
                         "distance":d,"response":action})
                else:
                    B["irreparable_losses"]+=1
                    samples.setdefault(label+"_impossible",
                        {"seed":seed,"target":target,"response":action})
            counts["phase_reached"]+=1
        if (i+1)%50==0:
            print("H490_PROGRESS",n,start,i+1,flush=True)
    out={"experiment":"H490","players":n,"start":start,"games":games,
         "counts":dict(counts),
         "by_public_target":{str(i):dict(buckets.get("target_"+str(i),{}))
                             for i in range(1,11)},
         "examples":samples,
         "archive_exact_winner_bits_verified":True,
         "status":"retrospective H475 prior development, not independent holdout"}
    print("H490_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=300)
    a=p.parse_args()
    study(a.players,a.start,a.games)
