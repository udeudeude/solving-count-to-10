"""H485 independent physical audit of frozen H484 original source archives.

This module imports neither game.py nor h484 code nor H476 replay. The only
shared dependency is the qualified champion policy: the control itself.
It reconstructs Python's original physical shuffle, simultaneous moves and
singleton target progress, plus a separately written candidate action rule.
"""
import argparse
import copy
import json
from collections import Counter
from math import comb
from pathlib import Path
from random import Random

from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H485_CAPTURED_H484_ORIGINAL_RECORDS.json")
PHASE={4:6,5:4,6:3}
LIMIT={4:7,5:6,6:5}

def independent_deal(n,seed):
    if n not in PHASE:
        raise ValueError("one-card FOUR/FIVE/SIX only")
    cards=[]
    for v in range(1,11):
        cards.extend([v,v,v])
    Random(seed).shuffle(cards)
    hands=[cards[i::n] for i in range(n)]
    assert Counter(x for h in hands for x in h)==Counter({v:3 for v in range(1,11)})
    assert list(map(len,hands))==([8,8,7,7] if n==4 else [30//n]*n)
    return hands

def independently_play(original,n,seed,arm):
    """Fully separate turn loop and singleton counter, no imported game engine."""
    if arm not in ("champion","balanced","pilot"):
        raise ValueError("invalid arm")
    live=[list(h) for h in original]
    opening=champion_standard(n)
    public=[]
    target=1
    rng=Random(seed+10000000)
    while target<=10 and len(public)<LIMIT[n]:
        before=target
        choices=[]
        for seat,hand in enumerate(live):
            assert hand, ("illegal missing active seat",seat)
            if len(public)==PHASE[n] and target==10 and arm!="champion":
                eager=(arm=="pilot" and seat==0 or
                       arm=="balanced" and seat < n//2)
                choice=(10 if eager and 10 in hand else min(hand))
            elif len(public)>PHASE[n] and len(hand)==1 and arm!="champion":
                choice=hand[0]
            else:
                choice=opening(tuple(hand), target, tuple(public), seat, rng)
            if not isinstance(choice,int) or choice not in hand:
                raise AssertionError(("nonphysical move",arm,n,seed,seat,choice))
            choices.append((seat,choice))
        # Actual simultaneous cards are selected before ANY card is removed.
        counts=Counter(v for _seat,v in choices)
        for seat,choice in choices:
            live[seat].remove(choice)
        uniques={v for v,c in counts.items() if c==1}
        while target in uniques:
            target+=1
        public.append((before,tuple(choices),target))
    return int(target>10),tuple(public)

def literal_rankten_two_round(copies,mode):
    """Independently remove actual ranks from each 2-card tail, rank-ten only."""
    hands=[[10]*c+[1]*(2-c) for c in copies]
    for r in range(2):
        simultaneous=[]
        for i,hand in enumerate(hands):
            eager=(i==0 if mode=="pilot" else i<len(hands)//2)
            simultaneous.append(10 if r==0 and eager and 10 in hand else min(hand))
        for hand,v in zip(hands,simultaneous):
            hand.remove(v)
        if simultaneous.count(10)==1:
            return True
    return False


def records():
    payload=json.loads(ARCHIVE.read_text())
    assert payload["experiment"]=="H484"
    assert payload["source_run"]==48753650842
    return payload["records"]

def paired_p(rescues,regressions):
    n=rescues+regressions
    if not n: return 1.0
    return min(1.,2*sum(comb(n,k) for k in
                        range(min(rescues,regressions)+1))/2**n)

def verify_record(rec,limit=300):
    n,start,games=rec["players"],rec["start"],rec["games"]
    if n not in PHASE or games!=300 or not 1<=limit<=300:
        raise AssertionError("incorrect frozen block metadata")
    if start not in (20408800000+10000*n,20408801000+10000*n):
        raise AssertionError("unfrozen original seed")
    saved={}
    for arm in ("champion","balanced","pilot"):
        blob=bytes.fromhex(rec["flags_hex"][arm])
        if len(blob)!=300 or any(v not in (0,1) for v in blob):
            raise AssertionError("invalid exact original source winner bytes")
        if sum(blob)!=rec["wins"][arm]:
            raise AssertionError("source totals disagree with raw bits")
        saved[arm]=blob
    for arm in ("balanced","pilot"):
        r=sum(v and not c for v,c in zip(saved[arm],saved["champion"]))
        l=sum(c and not v for v,c in zip(saved[arm],saved["champion"]))
        if rec["versus_champion"][arm]["rescues"]!=r:
            raise AssertionError("rescues corrupted")
        if rec["versus_champion"][arm]["regressions"]!=l:
            raise AssertionError("regressions corrupted")
        if abs(rec["versus_champion"][arm]["exact_p"]-paired_p(r,l))>1e-14:
            raise AssertionError("paired p corrupted")
    stats=Counter()
    for k in range(limit):
        seed=start+k
        hands=independent_deal(n,seed)
        replay={}
        for arm in ("champion","balanced","pilot"):
            won,history=independently_play(hands,n,seed,arm)
            if won!=saved[arm][k]:
                raise AssertionError(("original physical mismatch",n,seed,arm,
                                      won,saved[arm][k]))
            assert won or len(history)==LIMIT[n]
            assert len(history)<=LIMIT[n]
            for before,moves,after in history:
                assert tuple(s for s,_ in moves)==tuple(range(n))
            replay[arm]=history
        a,b,c=(replay[x] for x in ("champion","balanced","pilot"))
        upto=PHASE[n]
        assert a[:upto]==b[:upto]==c[:upto]
        if len(a)>upto and a[upto][0]==10:
            stats["public_target10_response"]+=1
            residual=[list(h) for h in hands]
            for _before,moves,_after in a[:upto]:
                for seat,card in moves:
                    residual[seat].remove(card)
            ten=tuple(hand.count(10) for hand in residual)
            assert 0<=sum(ten)<=3
            stats["pilot_owns10"]+=bool(ten[0])
            stats["ten_copies_"+str(sum(ten))]+=1
            stats["coalition_owns10"]+=any(ten[seat] for seat in range(n//2))
            if n in (5,6):
                pil=literal_rankten_two_round(ten, "pilot")
                bal=literal_rankten_two_round(ten, "balanced")
                assert won_in(replay["pilot"])==pil
                assert won_in(replay["balanced"])==bal
                stats["pilot_over_balanced"]+=int(pil and not bal)
                stats["balanced_over_pilot"]+=int(bal and not pil)
    if limit==300:
        for key,value in stats.items():
            if rec["counters"].get(key,0)!=value:
                raise AssertionError(("postgame mechanism mismatch",key,value))
        for key,value in rec["counters"].items():
            if stats.get(key,0)!=value:
                raise AssertionError(("extraneous counter",key,value))
    return {"n":n,"start":start,"checked":limit,
            "wins":rec["wins"],"stats":dict(stats)}

def won_in(history):
    return history and history[-1][2]>10

def tamper_probe():
    """A changed source byte must be caught even if totals are also forged."""
    rec=copy.deepcopy(records()["4:20408840000"])
    original=int(rec["flags_hex"]["pilot"][:2],16)
    replacement=1-original
    rec["flags_hex"]["pilot"]=format(replacement,"02x")+rec["flags_hex"]["pilot"][2:]
    try:
        verify_record(rec,1)
    except AssertionError:
        pass
    else:
        raise AssertionError("unadjusted tamper undetected")
    rec["wins"]["pilot"]+=replacement-original
    # The new source byte is still falsified relative to a real original deal,
    # but other rescue/loss aggregates must also be adjusted to pass parsing.
    real=records()["4:20408840000"]
    truth=real["flags_hex"]["champion"]
    champ=int(truth[:2],16)
    if replacement==1 and champ==0:
        rec["versus_champion"]["pilot"]["rescues"]+=1
    elif replacement==0 and champ==0:
        rec["versus_champion"]["pilot"]["rescues"]-=1
    elif replacement==0 and champ==1:
        rec["versus_champion"]["pilot"]["regressions"]+=1
    else:
        rec["versus_champion"]["pilot"]["regressions"]-=1
    r=rec["versus_champion"]["pilot"]["rescues"]
    l=rec["versus_champion"]["pilot"]["regressions"]
    rec["versus_champion"]["pilot"]["exact_p"]=paired_p(r,l)
    try:
        verify_record(rec,1)
    except AssertionError:
        pass
    else:
        raise AssertionError("coordinated archival tamper undetected")
    return True

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6))
    p.add_argument("--start",type=int)
    p.add_argument("--tamper",action="store_true")
    args=p.parse_args()
    if args.tamper:
        assert tamper_probe()
        print("H485_TAMPER_PASS")
    else:
        if not args.players or not args.start:
            p.error("--players and --start required")
        key=f"{args.players}:{args.start}"
        out=verify_record(records()[key])
        print("H485_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
