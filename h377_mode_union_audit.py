"""H377 independent audit of H376 original full-game flags.

The union is an OFFLINE omniscient hindsight selector, NEVER a playing policy.
"""
import json
from pathlib import Path

ARCHIVE = Path(__file__).with_name("H376_VERIFIED_ORIGINAL_RECORDS.json")
MODES = ("cyclic", "static", "inverse", "stalled", "cover", "avoid_seen", "favor_seen")
BASES = {4:20375600000, 5:20375620000, 6:20375640000}

def decode(item,key):
    x=bytes.fromhex(item["flags_hex"])
    assert len(x)==300 and set(x)<={0,1}
    assert sum(x)==item[key]
    return x

def audit(path=ARCHIVE):
    raw=json.loads(Path(path).read_text(encoding="utf8"))
    assert raw["experiment"]=="H376"
    runs=[json.loads(x["stdout_json"]) for x in raw["raw_original_stdout_records"]]
    assert len(runs)==6
    result={}
    for n in (4,5,6):
        blocks=sorted((b for b in runs if b["players"]==n),key=lambda b:b["start"])
        assert [b["start"] for b in blocks]==[BASES[n],BASES[n]+10000]
        arms={mode:bytearray() for mode in MODES}
        champ, physical=bytearray(),bytearray()
        two=[]
        for b in blocks:
            assert b["count"]==300 and set(b["modes"])==set(MODES)
            c=decode(b["qualified_champion"],"wins")
            f=decode(b["same_opening_omniscient_possible"],"count")
            a={m:decode(b["modes"][m],"actual_wins") for m in MODES}
            union=[int(any(a[m][i] for m in MODES)) for i in range(300)]
            assert all(x<=y for x,y in zip(union,f))
            both=[int(c[i] or union[i]) for i in range(300)]
            two.append(dict(start=b["start"],champion=sum(c),
                            any_mode=sum(union),champion_or_any=sum(both),
                            physical=sum(f)))
            champ.extend(c)
            physical.extend(f)
            for m in MODES:
                arms[m].extend(a[m])
        assert len(champ)==len(physical)==600
        assert all(len(v)==600 for v in arms.values())
        union=[int(any(arms[m][i] for m in MODES)) for i in range(600)]
        both=[int(champ[i] or union[i]) for i in range(600)]
        density=[sum(arms[m][i] for m in MODES) for i in range(600)]
        result[n]=dict(champion=sum(champ),physical=sum(physical),
                       best_fixed=max(map(sum,arms.values())),any_mode=sum(union),
                       champion_or_any=sum(both),
                       champion_rescues=sum(int(union[i] and not champ[i])
                                           for i in range(600)),
                       exactly_one_winning_mode=density.count(1),
                       every_mode_wins=density.count(7),
                       blocks=two,individual={m:sum(arms[m]) for m in MODES})
    return result

if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True))
