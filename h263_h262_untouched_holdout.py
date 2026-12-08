"""H263: untouched positive-confirmation HOLDOUT for frozen H262 FOUR,
not a strategy search. The exact source Git blob is pinned prospectively.

Original 30-card uniform deals, 8/8/7/7, independent original-game replay,
public attributable simultaneous one-card actions and actual victories.
"""
import argparse
import hashlib
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from h256_terminal_ten_public_lottery import paired_exact_p

FROZEN_SOURCE_BLOB = "013a5878f66af77263f7c8f1bac472be0e7b2c9b"
STARTS = (1811400000, 1812400000)
GAMES = 3000


def assert_source_frozen():
    """Git's canonical blob SHA1, computed directly from bytes."""
    from pathlib import Path
    source = Path(__file__).with_name("h262_public_ten_mutex.py").read_bytes()
    buf = b"blob " + str(len(source)).encode("ascii") + b"\0" + source
    actual = hashlib.sha1(buf).hexdigest()
    if actual != FROZEN_SOURCE_BLOB:
        raise AssertionError(("H262 strategy source changed after H263 freeze",actual))
    return actual


def independently_audit(hands,history,won):
    if ((independent_replay(hands,history)>10)!=won
        or Counter(v for h in hands for v in h)
           != Counter({v:3 for v in range(1,11)})):
        raise AssertionError("original 30-card game mismatch")
    for roundnum, (_, moves, after) in enumerate(history):
        active=tuple(seat for seat,h in enumerate(hands) if len(h)>roundnum)
        if tuple(s for s,_ in moves)!=active:
            raise AssertionError("missing or extra attributed active seat")
        if any(sum(v==card for _,card in moves)>len(active) for v in range(1,11)):
            raise AssertionError("card count error")


def cohort(start,games=GAMES):
    if start not in STARTS or not 2<=games<=GAMES:
        raise ValueError("unregistered H262 FOUR independent holdout seeds")
    assert_source_frozen()
    counts=Counter()
    witnesses={}
    for offset in range(games):
        seed=start+offset
        physical=deal(4,Random(seed))
        if tuple(map(len,physical))!=(8,8,7,7):
            raise AssertionError("not original unequal FOUR hand sizes")
        champion,prior=play(physical,H220CoherentFour(),Random(seed+10_000_000),
                            trace=True,cards_per_turn=1)
        candidate,after=play(physical,H262CoherentFour(),Random(seed+10_000_000),
                             trace=True,cards_per_turn=1)
        independently_audit(physical,prior,champion)
        independently_audit(physical,after,candidate)
        if prior[:5]!=after[:5]:
            raise AssertionError("H262 changed the frozen incumbent first five rounds")
        counts["games"]+=1
        counts["champion_wins"]+=int(champion)
        counts["candidate_wins"]+=int(candidate)
        counts["rescues"]+=int(candidate and not champion)
        counts["regressions"]+=int(champion and not candidate)
        counts["changed_openings"]+=int(prior[:6]!=after[:6])
        counts["changed_traces"]+=int(prior!=after)
        if candidate and not champion:witnesses.setdefault("rescue",seed)
        if champion and not candidate:witnesses.setdefault("regression",seed)
        if prior[:6]!=after[:6]:witnesses.setdefault("opening_change",seed)
        if (offset+1)%250==0:
            print("H263_PROGRESS",start,offset+1,flush=True)
    result={"players":4,"start":start,"games":games,
            "source_blob":FROZEN_SOURCE_BLOB,
            "counts":dict(sorted(counts.items())),
            "paired_two_sided_p":paired_exact_p(counts["rescues"],counts["regressions"]),
            "witnesses":witnesses}
    print("H263_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("games",nargs="?",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games)
