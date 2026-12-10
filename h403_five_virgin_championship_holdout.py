"""H403: pre-frozen untouched FIVE H216/H396/H398 championship comparison.

True 30-card one-card simultaneous six-round FIVE original deals.
All policies unchanged from source-qualified H400; each policy agent
receives own hand, public attributed history and own private memory only.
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

STARTS=(20404400000,20404460000)
GAMES=3000

def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("UNTOUCHED H403 frozen championship seed protocol")
    flags={k:bytearray(games) for k in ("H216","H396_bayes","H398_shadow")}
    witnesses={}
    fourth_differences=0
    for i in range(games):
        seed=start+i
        physical=deal(5,Random(seed))
        assert tuple(map(len,physical))==(6,)*5
        assert Counter(v for hand in physical for v in hand)==Counter(
            {v:3 for v in range(1,11)})
        arms={"H216":H216FivePortfolio(),
              "H396_bayes":H396Five("bayes"),
              "H398_shadow":H398ShadowFive()}
        traces={}
        for name,policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            flags[name][i]=int(won)
            traces[name]=trace
            assert len(trace)<=6 and (won or len(trace)==6)
            assert all(tuple(seat for seat,_ in moves)==(0,1,2,3,4)
                       for _before,moves,_after in trace)
            if i<audit:
                assert (independent_replay(physical,trace)>10)==won
        old,new,shadow=(traces[name] for name in
                         ("H216","H396_bayes","H398_shadow"))
        assert old[:3]==new[:3]==shadow[:3]
        assert new[:4]==shadow[:4]
        changed=old[:4]!=new[:4]
        fourth_differences+=int(changed)
        if changed:
            assert not flags["H216"][i],(
                "private Hall certificate illegitimately changed an old win",seed)
            witnesses.setdefault("first_fourth_deviation",seed)
        if flags["H216"][i]:
            # Stronger than winner-only bit parity: on old winning
            # physical deals, exact attributable shadow transcript is identical.
            assert old==shadow,("proven H398 trace domination failure",seed)
        if not changed:
            assert old==shadow,("shadow incompatible unchanged public prefix",seed)
        for name in ("H396_bayes","H398_shadow"):
            if flags[name][i] and not flags["H216"][i]:
                witnesses.setdefault(name+"_rescue",seed)
            if flags["H216"][i] and not flags[name][i]:
                witnesses.setdefault(name+"_regression",seed)
        if flags["H396_bayes"][i]!=flags["H398_shadow"][i]:
            witnesses.setdefault("head_to_head_disagreement",seed)
        if (i+1)%200==0:
            print("H403_PROGRESS",start,i+1,flush=True)
    result=dict(experiment="H403",players=5,start=start,games=games,
           untouched_championship_holdout=True,
           original_deck_and_six_full_rounds_checked=True,
           every_arm_independently_physically_replayed=(audit==games),
           unchanged_qualified_champion="H216",
           wins={k:sum(v) for k,v in flags.items()},
           flags_hex={k:bytes(v).hex() for k,v in flags.items()},
           paired_vs_H216={k:paired(flags[k],flags["H216"])
                            for k in ("H396_bayes","H398_shadow")},
           H398_vs_H396=paired(flags["H398_shadow"],flags["H396_bayes"]),
           changed_fourth_deals=fourth_differences,
           witnesses=witnesses,
           caveat="Frozen original FIVE championship holdout, not a retroactive H400 development record; promotion requires both blocks, corrected pooled statistics and independent archive audit.")
    print("H403_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=GAMES)
    parser.add_argument("--audit",type=int,default=GAMES)
    args=parser.parse_args()
    cohort(args.start,args.games,args.audit)
