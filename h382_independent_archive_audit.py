"""H382 independent read-only archive verifier.

Does not import H382 playing/score/pairing functions. Independently decodes
original job stdout's literal paired binary outcomes, computes each source
block and exact pooled discordance, verifies original physical replay flags
attested in the independently executed source jobs, and rejects tampering.
"""
import json
from collections import Counter
from math import comb
from pathlib import Path

ARCHIVE=Path(__file__).with_name("H382_VERIFIED_ORIGINAL_RECORDS.json")
ARMS=("saturation","doom","both")
EXPECTED={4:(20402100000,20402110000),
          5:(20402200000,20402210000),
          6:(20402300000,20402310000)}


def flags(obj,n):
    if not isinstance(obj,str) or len(obj)!=2*n:
        raise ValueError("missing or malformed original source flag bytes")
    values=bytes.fromhex(obj)
    if len(values)!=n or any(bit not in (0,1) for bit in values):
        raise ValueError("nonbinary original game flags")
    return tuple(values)


def raw_p(a,b):
    n=a+b
    if not n:
        return 1.
    # Exact conditional two-sided sign probability.
    return min(1.,2*sum(comb(n,k) for k in range(min(a,b)+1))/2**n)


def matched(new,old):
    if len(new)!=len(old) or len(new)<2:
        raise ValueError("paired source sample missing")
    rescue=sum(x==1 and y==0 for x,y in zip(new,old))
    regression=sum(x==0 and y==1 for x,y in zip(new,old))
    n=len(old)
    d=(rescue-regression)/n
    variance=((rescue+regression)/n-d*d)*n/(n-1)
    return dict(rescues=rescue,regressions=regression,
                delta_pp=100*d,
                approx_half95_pp=196*max(0.,variance/n)**.5,
                exact_p_two_sided=raw_p(rescue,regression))


def verify(archive):
    if archive.get("experiment")!="H382":
        raise ValueError("wrong experiment")
    items=archive.get("raw_original_stdout_records",[])
    if len(items)!=6 or archive.get("untouched_championship_holdouts_consumed"):
        raise ValueError("six unchanged development source cohorts required")
    grouped={}
    for item in items:
        d=json.loads(item["stdout_json"])
        n=d["players"]
        start=d["start"]
        if n not in EXPECTED or start not in EXPECTED[n] or (
                item["players"],item["start"])!=(n,start) or (
                n,start) in grouped or d["games"]!=300 or not (
                d["source_original_deck"] and d["independent_replays"]):
            raise ValueError("wrong or duplicate original source job")
        control=flags(d["champion"]["flags_hex"],300)
        if sum(control)!=d["champion"]["wins"]:
            raise ValueError("original champion count wrong")
        alt={}
        for mode in ARMS:
            x=d["policies"][mode]
            a=flags(x["flags_hex"],300)
            if sum(a)!=x["wins"]:
                raise ValueError("source winner count wrong")
            derived=matched(a,control)
            for key,value in derived.items():
                if abs(value-x["paired_vs_champion"][key])>1e-8:
                    raise ValueError("original paired source data inconsistent")
            alt[mode]=a
        grouped[(n,start)]=(control,alt,d["changed_traces"])
    if set(grouped)!={(n,s) for n,ss in EXPECTED.items() for s in ss}:
        raise ValueError("missing source block")
    pooled={}
    for n,starts in EXPECTED.items():
        base=sum((list(grouped[(n,s)][0]) for s in starts),[])
        arms={}
        for mode in ARMS:
            together=sum((list(grouped[(n,s)][1][mode]) for s in starts),[])
            arms[mode]=dict(wins=sum(together),
                paired_vs_champion=matched(together,base),
                changed_traces=sum(grouped[(n,s)][2].get(mode,0) for s in starts))
        pooled[str(n)]=dict(games=600,champion_wins=sum(base),policies=arms)
    supplied=archive["independent_pooled_original_statistics"]
    for n in ("4","5","6"):
        q=supplied[n]
        expected=pooled[n]
        if q["games"]!=600 or q["champion_wins"]!=expected["champion_wins"]:
            raise ValueError("wrong original pooled championship")
        for mode in ARMS:
            actual=q["policies"][mode]
            predicted=expected["policies"][mode]
            if any(actual[k]!=predicted[k] for k in ("wins","changed_traces")):
                raise ValueError("pooled wins or trace changes mismatched")
            for k,v in predicted["paired_vs_champion"].items():
                if abs(actual["paired_vs_champion"][k]-v)>1e-8:
                    raise ValueError("pooled original paired estimates mismatched")
    return pooled


if __name__=="__main__":
    d=json.loads(ARCHIVE.read_text(encoding="utf-8"))
    print("H382_INDEPENDENT_ARCHIVE_PASS "+json.dumps(verify(d),sort_keys=True))
