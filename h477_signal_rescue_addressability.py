"""H477: retrospective, non-playable addressability sieve of H475 one-seat rescues.

Actual H384/H398/H196 original champion acts on own cards+public history.
ALL opponent hands / rescuer identities are consulted only AFTER complete game.
Uses independent H476 physical endgame and source archival mirror, not H475.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import play
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import dealer, replay, finish

PHASE={4:6,5:4,6:3}
STARTS={n:(20408200000+10000*n,20408201000+10000*n) for n in (4,5,6)}
GAMES=300


def rem(hands, rows):
    a=[list(h) for h in hands]
    for _before,moves,_after in rows:
        for seat,value in moves:
            a[seat].remove(value)
    return a


def observational_sieve(n,original,trace,won):
    """Classify source original episode; no live oracle available or consulted."""
    if won or len(trace)<=PHASE[n]:
        return {"one_flip":False}
    index=PHASE[n]
    actual=tuple(value for _seat,value in trace[index][1])
    t=trace[index][0]
    last=rem(original,trace[:index])
    assert not finish(n,t,last,actual),("actual champion won?",n,trace)
    recipients=[]
    for seat,hand in enumerate(last):
        for replacement in sorted(set(hand)):
            if replacement==actual[seat]:
                continue
            changed=list(actual)
            changed[seat]=replacement
            if finish(n,t,last,tuple(changed)):
                recipients.append(seat)
    recipients=tuple(sorted(set(recipients)))
    if not recipients:
        return {"one_flip":False}
    early=index-2
    before=trace[early][0]
    after_rows=rem(original,trace[:early])
    eligible=tuple(s for s,h in enumerate(after_rows)
                   if len({x for x in h if x<before})>=2)
    attributable=[dict(trace[early+j][1]) for j in range(2)]
    signatures=tuple(s for s in range(n)
                     if (attributable[0][s] != attributable[1][s]
                         and 0 < attributable[0][s] < before
                         and 0 < attributable[1][s] < before))
    assert set(signatures)<=set(eligible)
    senders=tuple(s for s in eligible
                  if any(s!=r for r in recipients))
    natural=tuple(s for s in signatures
                  if any(s!=r for r in recipients))
    return {
        "one_flip":True,
        "recipients":recipients,
        "eligible_other_sender":bool(senders),
        "eligible_fixed_seat0":0 in senders,
        "incumbent_two_obsolete_signature":bool(natural),
        "all_eligible":eligible,
        "all_incumbent_signatures":signatures,
        "other_sender_seats":senders,
        "signature_sender_seats":natural,
    }


def record_for(n,start,games=GAMES):
    if n not in STARTS or start not in STARTS[n] or not 2<=games<=GAMES:
        raise ValueError("only archived original H475 development seeds")
    c=Counter()
    winflag=bytearray(games)
    oneflag=bytearray(games)
    opportunity={key:bytearray(games) for key in
                 ("eligible_other_sender","eligible_fixed_seat0",
                  "incumbent_two_obsolete_signature")}
    witnesses={}
    for k in range(games):
        seed=start+k
        original=dealer(n,seed)
        won,trace=play(original,champion_standard(n),Random(seed+10000000),
                       cards_per_turn=1,trace=True)
        assert replay(original,trace,n)==won
        winflag[k]=int(won)
        c["games"]+=1
        c["champion_wins"]+=int(won)
        result=observational_sieve(n,original,trace,won)
        oneflag[k]=int(result["one_flip"])
        if result["one_flip"]:
            c["one_seat_rescuable_losses"]+=1
            c["possible_rescuer_seats_total"]+=len(result["recipients"])
            for label in opportunity:
                c[label]+=int(result[label])
                opportunity[label][k]=int(result[label])
            if len(witnesses)<8:
                witnesses[str(seed)]={key:(list(v) if isinstance(v,tuple) else v)
                                      for key,v in result.items()}
        if (k+1)%50==0:
            print("H477_PROGRESS",n,start,k+1,flush=True)
    out={
        "experiment":"H477",
        "players":n,"start":start,"games":games,
        "original_physical_replay":True,
        "counts":dict(c),
        "champion_flags_hex":winflag.hex(),
        "one_flip_loss_flags_hex":oneflag.hex(),
        "opportunity_flags_hex":{key:value.hex() for key,value in opportunity.items()},
        "witnesses":witnesses,
        "scope":"Retrospective original H475 development seeds, perfect information "
                "ONLY after game; signal opportunities are NOT played protocols."
    }
    print("H477_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


def assert_matches_source_h475(n,start,out,archive_path):
    with open(archive_path,encoding="utf-8") as f:
        archive=json.load(f)
    matches=[rec for rec in archive["source_job_results"]
             if rec["players"]==n and rec["start"]==start]
    assert len(matches)==1
    record=matches[0]
    assert out["champion_flags_hex"]==record["flags_hex"]["champion"]
    champion=bytes.fromhex(record["flags_hex"]["champion"])
    one=bytes.fromhex(record["flags_hex"]["one_flip"])
    assert len(champion)==len(one)==out["games"]
    needed=bytes(int(b and not a) for a,b in zip(champion,one))
    assert bytes.fromhex(out["one_flip_loss_flags_hex"])==needed
    return True


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,required=True,choices=(4,5,6))
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--archive",default="H476_CAPTURED_H475_ORIGINAL_RECORDS.json")
    args=p.parse_args()
    result=record_for(args.players,args.start,args.games)
    assert_matches_source_h475(args.players,args.start,result,args.archive)
