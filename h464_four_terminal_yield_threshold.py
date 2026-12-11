"""H464 exact FOUR final-row ADD/YIELD risk identity and opponent-correlation trap.

Independent of champion/game module. Enumerates all three other seats' rank
triples with the original three-copy physical cap and a private (obsolete 1,
current target t) pair at the acting seat. Uniform triples are an ILLUSTRATIVE
counterfactual sampling assumption, not the true policy-conditioned posterior.
"""
from collections import Counter
from itertools import product
import json


def advance(target, row):
    tally=Counter(row)
    while target<=10 and tally[target]==1:
        target+=1
    return target


def suffix_unique(others,target):
    c=Counter(others)
    return all(c[rank]==1 for rank in range(target+1,11))


def exact_identity(target, obsolete, others):
    assert 2<=target<=10 and 1<=obsolete<target and len(others)==3
    c=Counter(others)
    assert c[target]<=2 and c[obsolete]<=2, "actor owns one of each rank"
    for rank in c:
        assert c[rank]<=3
    rest=suffix_unique(others,target)
    old=advance(target,(target,)+tuple(others))>10
    yielded=advance(target,(obsolete,)+tuple(others))>10
    assert old==(c[target]==0 and rest)
    assert yielded==(c[target]==1 and rest)
    return {"target_play_wins":old,"obsolete_yield_wins":yielded,
            "target_count_elsewhere":c[target],"suffix_unique":rest}


def exhaustive(target,obsolete=1):
    counts=Counter()
    for others in product(range(1,11),repeat=3):
        cc=Counter(others)
        if cc[target]>2 or cc[obsolete]>2:continue
        z=exact_identity(target,obsolete,others)
        counts["possible_labeled_others"]+=1
        counts["target_wins"]+=z["target_play_wins"]
        counts["yield_wins"]+=z["obsolete_yield_wins"]
        counts["yield_rescue"]+=z["obsolete_yield_wins"] and not z["target_play_wins"]
        counts["yield_regress"]+=z["target_play_wins"] and not z["obsolete_yield_wins"]
    assert counts["target_wins"]==counts["yield_regress"]
    assert counts["yield_wins"]==counts["yield_rescue"]
    return {"target":target,**dict(counts)}


if __name__=="__main__":
    out=[exhaustive(t) for t in range(2,11)]
    assert all(row["yield_wins"]==0 for row in out if row["target"]<=7)
    print("H464_EXACT_FOUR_TERMINAL "+json.dumps(out,sort_keys=True),flush=True)
