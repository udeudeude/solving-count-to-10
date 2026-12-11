"""H524 independent ORIGINAL SIX H521 archive, physical engine, tamper audit.

Do NOT import game.play, game.deal, H521's trial, or its independent_replay.
All 600 original independent outcome flags are checked literally by index.
Strategy classes alone are imported, exactly as an external live game would.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from random import Random
from standard_champions import champion_standard
from h521_tri_heavy_coherent_six import H521Opening,H521CoherentSix

ARCHIVE="H523_CAPTURED_H521_ORIGINAL_FULL_GAME.json"
STARTS=(20410160000,20410161000)
MODES=("H196","H521_weak","H521")

def probability(rescue,regress):
    n=rescue+regress
    return min(1.,2*sum(comb(n,i) for i in range(min(rescue,regress)+1))/2**n) if n else 1.

def decode_archive(obj):
    if obj.get("experiment")!="H521" or obj.get("source_run_id")!=48836389636:
        raise ValueError("incorrect frozen source provenance")
    rows=obj.get("cohorts",[])
    if len(rows)!=2 or tuple(r.get("start") for r in rows)!=STARTS:
        raise ValueError("original cohort metadata mismatch")
    for row in rows:
        if row.get("games")!=300 or row.get("players")!=6:
            raise ValueError("original SIX shape violated")
        if set(row.get("flags_hex",{}))!=set(MODES):
            raise ValueError("incomplete original winner flags")
        for m,h in row["flags_hex"].items():
            if len(h)!=600 or any(h[i:i+2] not in ("00","01")
                                for i in range(0,len(h),2)):
                raise ValueError("winner flags not 300 exact original bits")
            if sum(bytes.fromhex(h))!=row["wins"][m]:
                raise ValueError("winner flags changed from declared sum")
        for base in ("H196","H521_weak"):
            a=bytes.fromhex(row["flags_hex"]["H521"])
            b=bytes.fromhex(row["flags_hex"][base])
            resc=sum(x and not y for x,y in zip(a,b))
            reg=sum(y and not x for x,y in zip(a,b))
            prior=row["paired"][base]
            if (resc,reg)!=(prior["rescues"],prior["regressions"]):
                raise ValueError("paired original bits disagree")
            if abs(probability(resc,reg)-prior["exact_two_sided_p"])>1e-12:
                raise ValueError("paired probability altered")
    return {r["start"]:r for r in rows}

def get_archive():
    with open(ARCHIVE,encoding="utf8") as f:
        return decode_archive(json.load(f))

def fresh_original_deal(seed):
    deck=[rank for rank in range(1,11) for _ in range(3)]
    Random(seed).shuffle(deck)
    hands=[deck[seat::6] for seat in range(6)]
    assert all(len(h)==5 for h in hands)
    assert Counter(v for hand in hands for v in hand)==Counter({
        v:3 for v in range(1,11)})
    return hands

def independent_game(seed,policy):
    """Second implementation of simultaneous singleton counting, not game.play."""
    hands=fresh_original_deal(seed)
    random=Random(seed+10000000)
    target=1
    public=[]
    while target<=10 and len(public)<5:
        before=target
        plays=[]
        for seat in range(6):
            if not hands[seat]:
                raise AssertionError("short SIX seat")
            move=policy(tuple(hands[seat]),target,tuple(public),seat,random)
            if not isinstance(move,int) or move not in hands[seat]:
                raise AssertionError(("illegal one-card own-hand policy",seed,seat,move))
            plays.append((seat,move))
        assert len(plays)==6 and len(set(s for s,v in plays))==6
        for seat,value in plays:
            hands[seat].remove(value)
        counts=Counter(value for seat,value in plays)
        while target<=10 and counts[target]==1:
            target+=1
        public.append((before,tuple(plays),target))
    assert target>10 or len(public)==5
    assert sum(map(len,hands))==30-6*len(public)
    return int(target>10),tuple(public)

def audit_batch(start,offset=0,games=100):
    if start not in STARTS or offset not in (0,100,200) or games!=100:
        raise ValueError("six frozen, nonoverlapping original 100-game shards")
    archive=get_archive()
    row=archive[start]
    flags={m:bytes.fromhex(row["flags_hex"][m]) for m in MODES}
    counts=Counter()
    for i in range(offset,offset+games):
        seed=start+i
        policies={"H196":champion_standard(6),"H521_weak":H521Opening(),
                  "H521":H521CoherentSix()}
        histories={}
        for mode in MODES:
            win,hist=independent_game(seed,policies[mode])
            if win!=flags[mode][i]:
                raise AssertionError(("independent source mismatch",mode,seed,win,flags[mode][i]))
            counts[mode+"_wins"]+=win
            histories[mode]=hist
        if histories["H521"][:3]!=histories["H521_weak"][:3]:
            raise AssertionError(("changed opening incoherent",seed))
        if (i-offset+1)%25==0:
            print("H524_PROGRESS",start,offset,i-offset+1,flush=True)
    print("H524_INDEPENDENT_PASS "+json.dumps({
        "start":start,"offset":offset,"games":games,
        "counts":dict(counts),"independent_dealer":True,
        "independent_simultaneous_engine":True,
        "all_original_source_outcomes_match":True},sort_keys=True),
        flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",required=True,type=int)
    p.add_argument("--offset",required=True,type=int)
    p.add_argument("--games",default=100,type=int)
    a=p.parse_args()
    audit_batch(a.start,a.offset,a.games)
