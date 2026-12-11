"""H463 independent byte/paired/physical/tamper audit of H461 original outcomes.

This is a separate reader and replayer, not the source trial's cohort(). It
recomputes every full game on demand, directly from original deterministic
30-card deals, and independently validates per-seed winner/change bytes.
"""
import argparse
from collections import Counter
from copy import deepcopy
import json
from math import comb
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h450_public_filler_bank import public_nominee
from h461_bidirectional_mutex_standard import H461Mutex
from standard_champions import champion_standard

ARCHIVE = "H463_CAPTURED_H461_ORIGINAL_RECORDS.json"
BLOCKS = {4:(20407640000,20407641000),
          5:(20407650000,20407651000),
          6:(20407660000,20407661000)}
MODES = ("champion","add","yield","both","certified_add")
STAGE = {4:6,5:4,6:3}
ROUNDS = {4:7,5:6,6:5}


def decode(encoded, games):
    bits=bytes.fromhex(encoded)
    if len(bits)!=games or set(bits)-{0,1}:
        raise AssertionError("invalid literal binary source record")
    return bits


def compare(test,control):
    assert len(test)==len(control)>1
    rescued=sum(x==1 and y==0 for x,y in zip(test,control))
    regressed=sum(x==0 and y==1 for x,y in zip(test,control))
    d=rescued+regressed
    p=min(1.,2*sum(comb(d,k) for k in range(min(rescued,regressed)+1))
             /2**d) if d else 1.
    return dict(rescues=rescued,regressions=regressed,net=rescued-regressed,
                discordant=d,delta_percentage_points=100*(rescued-regressed)/len(test),
                exact_two_sided_p=p)


def read_archive(path=ARCHIVE):
    return json.loads(Path(path).read_text())


def archive_integrity(root):
    assert root["experiment"]=="H461" and root["original_workflow_run"]==48697645642
    blocks=root["blocks"]
    assert len(blocks)==6
    assert sorted((b["players"],b["start"]) for b in blocks)==sorted(
        (n,s) for n,ss in BLOCKS.items() for s in ss)
    seen=set()
    total=Counter()
    for b in blocks:
        n,start,games=b["players"],b["start"],b["games"]
        assert games==300 and n in BLOCKS and start in BLOCKS[n]
        seeds=set(range(start,start+games))
        assert not(seeds & seen), "development blocks overlap"
        seen |= seeds
        assert b["physical_original_deck"] and b["independently_replayed_all_arms"]
        assert b["champions"]=={4:"H384",5:"H398",6:"H196"}[n]
        base=decode(b["flags_hex"]["champion"],games)
        assert sum(base)==b["wins"]["champion"]
        for mode in MODES[1:]:
            x=decode(b["flags_hex"][mode],games)
            changed=decode(b["changed_hex"][mode],games)
            assert sum(x)==b["wins"][mode]
            assert sum(changed)==b["changed"][mode]
            for i,(a,c,d) in enumerate(zip(x,base,changed)):
                if not d:
                    assert a==c, (n,start,i,mode,"changed-bit concealment")
            actual=compare(x,base)
            for key,val in actual.items():
                assert abs(val-b["paired"][mode][key])<1e-10,(n,start,mode,key)
            total[(n,mode,"wins")]+=sum(x)
            total[(n,mode,"rescues")]+=actual["rescues"]
            total[(n,mode,"regressions")]+=actual["regressions"]
            total[(n,mode,"changes")]+=sum(changed)
        total[(n,"champion","wins")]+=sum(base)
        total[(n,"champion","games")]+=games
    return {"blocks":len(blocks),"deals":len(seen),
            "winner_totals":{str(k):v for k,v in sorted(total.items())}}


def physical_block(root, players, start):
    b=next(b for b in root["blocks"] if b["players"]==players and b["start"]==start)
    games=b["games"]
    source={mode:decode(b["flags_hex"][mode],games) for mode in MODES}
    changes={mode:decode(b["changed_hex"][mode],games) for mode in MODES[1:]}
    observed=Counter()
    first={}
    for i in range(games):
        seed=start+i
        original=deal(players,Random(seed))
        assert Counter(v for hand in original for v in hand)==Counter({
            v:3 for v in range(1,11)})
        assert tuple(map(len,original))==(
            (8,8,7,7) if players==4 else (30//players,)*players)
        histories={}
        for mode in MODES:
            agent=(champion_standard(players) if mode=="champion"
                   else H461Mutex(players,mode))
            won,trace=play(original,agent,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            assert int(won)==source[mode][i],(seed,mode,"winner byte mismatch")
            assert int(independent_replay(original,trace)>10)==int(won)
            assert len(trace)<=ROUNDS[players]
            assert won or len(trace)==ROUNDS[players]
            for _before,moves,_after in trace:
                assert tuple(s for s,_v in moves)==tuple(range(players))
            histories[mode]=trace
        base=histories["champion"]
        for mode in MODES[1:]:
            trial=histories[mode]
            assert trial[:STAGE[players]]==base[:STAGE[players]]
            did_change=int(trial!=base)
            assert did_change==changes[mode][i],(seed,mode,"changed byte mismatch")
            if not did_change:
                continue
            observed[(mode,"changed")]+=1
            assert len(trial)>STAGE[players] and len(base)>STAGE[players]
            oldrow=dict(base[STAGE[players]][1])
            newrow=dict(trial[STAGE[players]][1])
            target=base[STAGE[players]][0]
            assert target==trial[STAGE[players]][0]
            elected=public_nominee(base[:STAGE[players]],target,players)
            altered=[s for s in range(players) if oldrow[s]!=newrow[s]]
            assert altered==[elected],(seed,mode,"non-elected seat changed")
            old,new=oldrow[elected],newrow[elected]
            assert (old<target and new==target) or (old==target and new<target)
            direction="add" if new==target else "yield"
            if mode=="add":assert direction=="add"
            if mode=="yield":assert direction=="yield"
            if mode=="certified_add":
                assert direction=="add"
                shown=Counter(v for _t,moves,_a in base[:STAGE[players]]
                              for _s,v in moves)
                remaining=list(original[elected])
                for _t,moves,_a in base[:STAGE[players]]:
                    remaining.remove(dict(moves)[elected])
                assert 3-shown[target]-remaining.count(target)==0
            c0=sum(v==target for v in oldrow.values())
            c1=sum(v==target for v in newrow.values())
            assert c1-c0==(1 if direction=="add" else -1)
            result=("rescue" if source[mode][i] and not source["champion"][i]
                    else "regress" if source["champion"][i] and not source[mode][i]
                    else "neutral")
            observed[(mode,direction,str(c0)+"_to_"+str(c1),result)]+=1
            first.setdefault(mode+"_"+result,seed)
        if (i+1)%50==0:
            print("H463_REPLAY_PROGRESS",players,start,i+1,flush=True)
    formatted={"|".join(key):v for key,v in observed.items()}
    assert formatted==b["mechanisms"],(players,start,"mechanism mismatch",
                                      formatted,b["mechanisms"])
    assert first==b["witnesses"],(players,start,"first witness mismatch")
    return {"players":players,"start":start,"games":games,
            "full_engine_physical_replay":True,"mechanisms":formatted,
            "first_witnesses":first}


def tamper_test(root):
    corrupted=deepcopy(root)
    b=corrupted["blocks"][0]
    old=bytearray.fromhex(b["flags_hex"]["champion"])
    old[0] ^= 1
    b["flags_hex"]["champion"]=bytes(old).hex()
    try: archive_integrity(corrupted)
    except AssertionError: return True
    raise AssertionError("deliberate winner byte corruption escaped detection")


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--players",type=int,choices=(4,5,6))
    a.add_argument("--start",type=int)
    a.add_argument("--archive-only",action="store_true")
    opts=a.parse_args()
    root=read_archive()
    result=archive_integrity(root)
    assert tamper_test(root)
    if opts.archive_only:
        print("H463_ARCHIVE_PASS "+json.dumps(result,sort_keys=True),flush=True)
    else:
        assert opts.players in BLOCKS and opts.start in BLOCKS[opts.players]
        result=physical_block(root,opts.players,opts.start)
        print("H463_PHYSICAL_PASS "+json.dumps(result,sort_keys=True),flush=True)
