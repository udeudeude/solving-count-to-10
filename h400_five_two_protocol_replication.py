"""H400: frozen large FIVE paired replication of H216, H396 and H398.

Original 30-card five-seat one-card standard games. One private new policy
object PER game, no opponent-hand reads and no private discussion.
Do not alter candidate strategies, source windows, or starts after freezing.
"""
import argparse
from collections import Counter
from random import Random
import json
from game import deal,play
from final_round_reservation import independent_replay
from h216_five_portfolio import H216FivePortfolio
from h396_five_early_window import H396Five,paired
from h398_five_shadow_insurance import H398ShadowFive

STARTS=(20404000000,20404030000)
GAMES=1500

def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("only frozen H400 starts and sizes")
    records={k:bytearray(games) for k in ("H216","H396_bayes","H398_shadow")}
    changes=0
    first={}
    for i in range(games):
        seed=start+i
        physical=deal(5,Random(seed))
        assert tuple(map(len,physical))==(6,6,6,6,6)
        assert Counter(v for hand in physical for v in hand)==Counter(
            {v:3 for v in range(1,11)})
        arms={"H216":H216FivePortfolio(),
              "H396_bayes":H396Five("bayes"),
              "H398_shadow":H398ShadowFive()}
        traces={}
        for name,policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            records[name][i]=int(won)
            traces[name]=trace
            assert won or len(trace)==6
            assert len(trace)<=6
            assert all(tuple(seat for seat,_v in moves)==(0,1,2,3,4)
                       for _target,moves,_end in trace)
            if i<audit:
                assert (independent_replay(physical,trace)>10)==won
        old,new,shadow=(traces[n] for n in
                         ("H216","H396_bayes","H398_shadow"))
        assert old[:3]==new[:3]==shadow[:3]
        assert new[:4]==shadow[:4]
        if old[:4]!=new[:4]:
            changes+=1
            assert not records["H216"][i],("H390 necessity violation",seed)
            first.setdefault("fourth_changed",seed)
        assert not(records["H216"][i] and not records["H398_shadow"][i]),(
                "proven H398 trace nonregression violated",seed)
        if records["H396_bayes"][i] and not records["H216"][i]:
            first.setdefault("H396_rescue",seed)
        if records["H398_shadow"][i] and not records["H216"][i]:
            first.setdefault("H398_rescue",seed)
        if records["H216"][i] and not records["H396_bayes"][i]:
            first.setdefault("H396_regression",seed)
        if records["H398_shadow"][i]!=records["H396_bayes"][i]:
            first.setdefault("H396_H398_disagree",seed)
        if (i+1)%100==0:
            print("H400_PROGRESS",start,i+1,flush=True)
    stats={name:paired(records[name],records["H216"])
           for name in ("H396_bayes","H398_shadow")}
    result=dict(experiment="H400",start=start,players=5,games=games,
         physical_deck_and_six_full_rows_checked=True,
         all_arms_independently_physically_replayed=(audit==games),
         unchanged_reference="H216",candidates=["H396_bayes","H398_shadow"],
         flags_hex={name:bytes(flag).hex() for name,flag in records.items()},
         wins={name:sum(flag) for name,flag in records.items()},
         paired_vs_H216=stats,
         H398_vs_H396=paired(records["H398_shadow"],records["H396_bayes"]),
         changed_fourth_deals=changes,first_witnesses=first,
         disclaimer="New FIVE development replication ONLY; not a championship holdout.")
    print("H400_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",required=True,type=int)
    p.add_argument("--games",default=GAMES,type=int)
    p.add_argument("--audit",default=GAMES,type=int)
    a=p.parse_args()
    cohort(a.start,a.games,a.audit)
