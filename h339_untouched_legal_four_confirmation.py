"""H339: untouched legal FOUR seven-round H262 vs H220 confirmation.

Registered ONLY AFTER H337's two disjoint development blocks passed gate.
No H339 seed appears in test fixtures or prior original legal-game studies.
All true original 30-card 8/8/7/7 shuffled physical games and independent
physical replay. Exactly SEVEN full four-seat rounds maximum, never an
eighth two-player round. No opponents' hands accessible to either policy.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from h256_terminal_ten_public_lottery import paired_exact_p

HOLDS=(8331000000,8332000000)
N=3000


def play_pair(physical,seed):
    assert tuple(map(len,physical))==(8,8,7,7)
    assert Counter(v for h in physical for v in h)==Counter(
        {v:3 for v in range(1,11)})
    outcomes={}
    for name,policy in (("H220",H220CoherentFour()),
                        ("H262",H262CoherentFour())):
        won,transcript=play(physical,policy,Random(seed+10000000),
                            cards_per_turn=1,trace=True)
        assert (independent_replay(physical,transcript)>10)==won
        assert len(transcript)<=7
        assert all(tuple(s for s,_ in moves)==(0,1,2,3)
                   for _,moves,_ in transcript)
        if not won: assert len(transcript)==7
        left=[list(h) for h in physical]
        for before,moves,after in transcript:
            for seat,card in moves:left[seat].remove(card)
        if len(transcript)==7:
            assert tuple(map(len,left))==(1,1,0,0)
        outcomes[name]=(bool(won),transcript)
    assert outcomes["H220"][1][:5]==outcomes["H262"][1][:5]
    return outcomes


def confirm(start,count=N):
    if start not in HOLDS or count!=N:
        raise ValueError("H339 only untouched frozen original 3k blocks")
    counts=Counter()
    witnesses={}
    for i in range(count):
        seed=start+i
        hands=deal(4,Random(seed))
        both=play_pair(hands,seed)
        a,ha=both["H220"];b,hb=both["H262"]
        counts["games"]+=1
        counts["H220_wins"]+=int(a)
        counts["H262_wins"]+=int(b)
        counts["H262_rescues"]+=int(b and not a)
        counts["H262_regressions"]+=int(a and not b)
        counts["sixth_round_differences"]+=int(ha[:6]!=hb[:6])
        if b and not a:witnesses.setdefault("H262_rescue",seed)
        if a and not b:witnesses.setdefault("H262_regression",seed)
        if (i+1)%500==0:
            print("H339_PROGRESS",start,i+1,counts["H220_wins"],
                  counts["H262_wins"],flush=True)
    result={"players":4,"seed_start":start,"games":count,
            "legal_rounds_maximum":7,"source_original_deck":True,
            "full_game_complete_wins":True,
            "original_deals_replayed_independently":count,
            "counts":dict(sorted(counts.items())),
            "paired_exact_p":paired_exact_p(
                counts["H262_rescues"],counts["H262_regressions"]),
            "witnesses":witnesses}
    print("H339_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=HOLDS)
    p.add_argument("games",nargs="?",type=int,default=N)
    a=p.parse_args()
    confirm(a.start,a.games)
