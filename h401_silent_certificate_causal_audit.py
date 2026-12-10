"""H401 retrospective mechanism audit: unplayed certificates as silent information.

Read-only analyses of ALREADY CONSUMED H396 FIVE 2x300 development seeds.
No H400 replication or unused championship holdouts. Three full original
policies run on the SAME physical deal, independent replay on each.
"""
import argparse
from collections import Counter
from random import Random
import json
from pathlib import Path
from game import deal,play
from final_round_reservation import independent_replay
from h216_five_portfolio import H216FivePortfolio
from h396_five_early_window import H396Five
from h398_five_shadow_insurance import H398ShadowFive

SOURCE=Path(__file__).with_name("H399_VERIFIED_H396_H398_ORIGINAL_RECORDS.json")
STARTS=(20403400000,20403410000)
GAMES=300

def outcome(seed,archive,offset,audit=True):
    original=deal(5,Random(seed))
    assert tuple(map(len,original))==(6,)*5
    assert Counter(v for h in original for v in h)==Counter(
        {v:3 for v in range(1,11)})
    arms={"H216":H216FivePortfolio(),
          "H396_bayes":H396Five("bayes"),
          "H398_shadow":H398ShadowFive()}
    results={}
    histories={}
    for name,policy in arms.items():
        won,trace=play(original,policy,Random(seed+10000000),
                       cards_per_turn=1,trace=True)
        results[name]=int(won)
        histories[name]=trace
        assert len(trace)<=6 and (won or len(trace)==6)
        if audit:
            assert (independent_replay(original,trace)>10)==won
        assert all(tuple(s for s,_v in moves)==(0,1,2,3,4)
                   for _start,moves,_end in trace)
    assert histories["H216"][:3]==histories["H396_bayes"][:3]==histories["H398_shadow"][:3]
    assert histories["H396_bayes"][:4]==histories["H398_shadow"][:4]
    old,new=histories["H216"],histories["H396_bayes"]
    changed=(old[:4]!=new[:4])
    oldwin=results["H216"]
    bayeswin=results["H396_bayes"]
    shadowwin=results["H398_shadow"]
    assert oldwin==int(archive["H216"][offset])
    assert bayeswin==int(archive["H396_bayes"][offset])
    if changed: assert not oldwin
    assert not(oldwin and not shadowwin)
    assert changed or shadowwin==oldwin,(
        "unchanged H216 history must lead to shadow trace and result",seed)
    if not changed:
        assert old[:4]==histories["H398_shadow"][:4]
        assert old==histories["H398_shadow"],(
            "unchanged opening shadow should reproduce entire incumbent trace",seed)
    return {
        "seed":seed,"fourth_changed":int(changed),
        "H396_rescue":int(bayeswin and not oldwin),
        "H396_regression":int(oldwin and not bayeswin),
        "H398_rescue":int(shadowwin and not oldwin),
        "H396_terminal_changed_unchanged_prefix":int(
            not changed and old!=new),
        "H396_fifth_changed_unchanged_prefix":int(
            not changed and len(old)>=5 and len(new)>=5
            and old[4][1]!=new[4][1]),
        "H396_vs_H398_disagree":int(bayeswin!=shadowwin)
    }

def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("frozen already-consumed H396 development only")
    data=json.loads(SOURCE.read_text())
    records={c["start"]:c for c in data["cohorts"] if c["experiment"]=="H396"}
    src=records[start]["source_result"]
    archive={"H216":bytes.fromhex(src["baseline"]["flags_hex"]),
             "H396_bayes":bytes.fromhex(src["candidates"]["H396_bayes"]["flags_hex"])}
    summary=Counter()
    first={}
    for i in range(games):
        result=outcome(start+i,archive,i,i<audit)
        changed=bool(result["fourth_changed"])
        for key,value in result.items():
            if key=="seed": continue
            summary[key]+=value
            if value: first.setdefault(key,start+i)
        for candidate in ("H396_rescue","H396_regression"):
            if result[candidate]:
                category=candidate+("_changed_prefix" if changed else "_same_prefix")
                summary[category]+=1
                first.setdefault(category,start+i)
        if (i+1)%50==0: print("H401_PROGRESS",start,i+1,flush=True)
    assert summary["H396_rescue"]==(
        sum(bool(src["candidates"]["H396_bayes"]["flags_hex"][2*i+1]=="1"
                 and src["baseline"]["flags_hex"][2*i+1]=="0") for i in range(games)))
    response=dict(experiment="H401",start=start,games=games,players=5,
        physically_independently_replayed=(audit==games),
        original_source_H396_flags_exact_match=True,counts=dict(summary),
        first_witnesses=first,
        caveat="RETROSPECTIVE mechanism audit on ALREADY USED H396 cohorts. An unchanged real prefix plus different H396 terminal action proves a continuation-only mechanism; does NOT separately identify changed likelihood versus changed terminal optimizer.")
    print("H401_COMPLETE "+json.dumps(response,sort_keys=True),flush=True)
    return response

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",required=True,type=int)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    args=p.parse_args()
    cohort(args.start,args.games,args.audit)
