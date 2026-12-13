"""H626 independent arithmetic, source archive, and first-divergence audit."""
import json
from collections import Counter
from math import comb
from pathlib import Path
from random import Random

ARCHIVE="H626_CAPTURED_VERIFIED_ORIGINAL_STANDARD.json"
EXPECTED={4:(20630040000,20630140000),
          5:(20630050000,20630150000),
          6:(20630060000,20630160000)}
MODES=("gap","obsolete","dual")

def exact_p(rescues,regressions):
    m=rescues+regressions
    return min(1.,2*sum(comb(m,k) for k in
               range(min(rescues,regressions)+1))/2**m) if m else 1.

def check(archive):
    if archive["experiment"]!="H626" or len(archive["entries"])!=6:
        raise AssertionError("not six complete original development records")
    if len(archive["verified_jobs"])!=7 or any(
        x["conclusion"]!="success" for x in archive["verified_jobs"]):
        raise AssertionError("missing source/skeptic job PASS")
    seen=set()
    combined={}
    for n in (4,5,6):
        block=[e["source_data"] for e in archive["entries"]
               if e["source_data"]["players"]==n]
        assert len(block)==2 and tuple(sorted(e["start"] for e in block))==EXPECTED[n]
        combined[n]={"games":0,"wins":Counter(),"changes":Counter(),"fallbacks":Counter()}
        for e in block:
            assert e["games"]==150 and e["verified_complete_original_physical_replay"]
            assert len(e["flags_hex"])==4
            seed_set=set(range(e["start"],e["start"]+150))
            assert not seen.intersection(seed_set)
            seen.update(seed_set)
            flags={k:list(bytes.fromhex(v)) for k,v in e["flags_hex"].items()}
            assert set(flags)=={"champion",*MODES}
            assert all(len(v)==150 and all(x in (0,1) for x in v)
                       for v in flags.values())
            assert {k:sum(v) for k,v in flags.items()}==e["wins"]
            old=flags["champion"]
            for m in MODES:
                new=flags[m]
                rescue=sum(a and not b for a,b in zip(new,old))
                regression=sum(b and not a for a,b in zip(new,old))
                assert e["paired"][m]["rescues"]==rescue
                assert e["paired"][m]["regressions"]==regression==0
                assert e["paired"][m]["exact_two_sided_p"]==exact_p(rescue,regression)
                assert e["paired"][m]["delta_pp"]==round(100*(rescue-regression)/150,5)
                combined[n]["changes"][m]+=e["first_changed_deals"].get(m,0)
                combined[n]["fallbacks"][m]+=e["changed_prefix_incompatible_fallbacks"][m]
            combined[n]["games"]+=150
            combined[n]["wins"].update(e["wins"])
        recorded=archive["combined"][str(n)]
        assert recorded["games"]==300
        assert recorded["wins"]==dict(combined[n]["wins"])
        assert recorded["first_changed_deals"]=={
            m:combined[n]["changes"][m] for m in MODES}
        assert recorded["fallbacks"]=={
            m:combined[n]["fallbacks"][m] for m in MODES}
    assert len(seen)==900
    return combined

def verify_original_witness(n,seed):
    """Rebuild a CHANGED genuine physical deal and certify earliest divergence.
    Auditor is allowed offline complete hands; LIVE agent never sees them.
    """
    from game import deal,play
    from standard_champions import champion_standard
    from h626_early_doom_veto import EarlyDoomShield,first_divergence
    hands=deal(n,Random(seed))
    old,h0=play(hands,champion_standard(n),Random(seed+10000000),
                cards_per_turn=1,trace=True)
    new,h1=play(hands,EarlyDoomShield(n,"dual"),Random(seed+10000000),
                cards_per_turn=1,trace=True)
    assert not old and not new
    i=first_divergence(h0,h1)
    assert i is not None and i < {4:5,5:4,6:3}[n]
    residual=[list(h) for h in hands]
    for _t,moves,_after in h0[:i]:
        for s,v in moves: residual[s].remove(v)
    old_actions=dict(h0[i][1]); new_actions=dict(h1[i][1])
    for s in range(n):
        if old_actions[s]!=new_actions[s]:
            v=old_actions[s]
            spent=Counter(v for _t,row,_a in h0[:i] for _s,v in row)
            assert spent[v]==2 and residual[s].count(v)==1
            assert v >= h0[i][0]+n # capacity gap, independently audited
    return dict(n=n,seed=seed,first_different_round=i+1,
                original_won=old,challenger_won=new)

if __name__=="__main__":
    a=json.loads(Path(ARCHIVE).read_text())
    summary=check(a)
    witnesses=[verify_original_witness(5,20630050053),
               verify_original_witness(5,20630150083),
               verify_original_witness(6,20630060009)]
    print("H626_INDEPENDENT_AUDIT "+json.dumps({
        "summary":{str(n):{k:dict(v) if isinstance(v,Counter) else v
                           for k,v in s.items()} for n,s in summary.items()},
        "witnesses":witnesses},sort_keys=True),flush=True)
