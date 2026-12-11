"""H472 independent original-game audit of H470 obsolete-order source census.

Unlike H470 instrumentation, reconstruct opportunity positions FROM complete
frozen champion public traces and the original 30-card dealt hands, strictly
AFTER live play. It does not import H470's observer, eligibility routine,
rank update or hypothetical physical branch. No opponent hand enters policy.
"""
import argparse
import copy
import json
from collections import Counter
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

RECORDS=Path(__file__).with_name("H472_CAPTURED_H470_ORIGINAL_RECORDS.json")
STARTS={4:20407940000,5:20407950000,6:20407960000}
LIMITS={4:7,5:6,6:5}


def check_archive(doc):
    assert doc["source_run_id"]==48712921714
    results=doc["blocks"]
    assert len(results)==3 and tuple(x["players"] for x in results)==(4,5,6)
    for row in results:
        n=row["players"]
        assert row["experiment"]=="H470" and row["start"]==STARTS[n]
        assert row["games"]==300 and row["counts"]["games"]==300
        assert row["original_30_card_dealer"]
        assert row["champion_unmodified"]
        assert row["original_physical_independent_replay"]
        assert row["mathematical_conditional_swap_verified"]
        assert row["source_job_id"]=={4:149740544414,5:149740544464,6:149740544445}[n]
        assert 0<=row["counts"]["games_with_eligible_sender"]<=300
        assert 0<=row["counts"]["third_round_physically_continue"]<=row["counts"]["eligible_private_sender_positions"]
        assert 0<=row["counts"]["two_round_physically_continue"]<=row["counts"]["eligible_private_sender_positions"]
        assert sum(row["eligible_by_round"].values())==row["counts"]["eligible_private_sender_positions"]
    return results


def deliberate_tamper(doc):
    for mode in range(3):
        altered=copy.deepcopy(doc)
        if mode==0:
            altered["blocks"][0]["counts"]["games_with_eligible_sender"]=999
        elif mode==1:
            altered["blocks"][1]["eligible_by_round"]["2"]+=1
        else:
            altered["blocks"][2]["source_job_id"]=1
        try:check_archive(altered)
        except AssertionError:continue
        raise AssertionError("source tampering undetected")


def indep_advance(target,values):
    c={}
    for v in values:c[v]=c.get(v,0)+1
    while target<=10 and c.get(target,0)==1:target+=1
    return target


def check_order_worlds(residual,target,seat,a,b):
    assert len(residual) in (4,5,6) and a<b<target
    assert all(len(h)>=3 for h in residual)
    other_first=[]
    other_second=[]
    for s,h in enumerate(residual):
        if s==seat:
            other_first.append(None)
            other_second.append(None)
        else:
            two=sorted(h)[:2]
            other_first.append(two[0])
            other_second.append(two[1])
    results=[]
    for v,w in ((a,b),(b,a)):
        f=[v if s==seat else other_first[s] for s in range(len(residual))]
        next_t=indep_advance(target,f)
        g=[w if s==seat else other_second[s] for s in range(len(residual))]
        final_t=indep_advance(next_t,g)
        results.append((next_t,final_t))
    assert results[0]==results[1]
    return results[0]


def independent_block(row):
    n=row["players"]
    counts=Counter()
    by_round=Counter()
    witness=[]
    for i in range(300):
        seed=STARTS[n]+i
        original=deal(n,Random(seed))
        assert tuple(map(len,original))==((8,8,7,7) if n==4 else (30//n,)*n)
        assert Counter(v for hand in original for v in hand)==Counter({v:3 for v in range(1,11)})
        win,public=play(original,champion_standard(n),Random(seed+10_000_000),
                        trace=True,cards_per_turn=1)
        assert (independent_replay(original,public)>10)==win
        assert len(public)<=LIMITS[n] and (win or len(public)==LIMITS[n])
        residual=[list(h) for h in original]
        matched_game=False
        for step,(target,moves,after) in enumerate(public):
            assert tuple(s for s,_ in moves)==tuple(range(n))
            if step<=LIMITS[n]-3:
                for seat,hand in enumerate(residual):
                    obsolete=sorted({rank for rank in hand if rank<target})
                    if len(obsolete)<2:continue
                    a,b=obsolete[:2]
                    t1,t2=check_order_worlds(residual,target,seat,a,b)
                    counts["eligible_private_sender_positions"]+=1
                    counts["two_round_physically_continue"]+=int(t1<=10)
                    counts["third_round_physically_continue"]+=int(t2<=10)
                    matched_game=True
                    by_round[str(step+1)]+=1
                    if len(witness)<4:
                        witness.append(dict(
                          seed=seed,round=step+1,seat=seat,original_target=target,
                          obsolete_pair=[a,b],two_row_targets=[t1,t2],
                          can_complete_two=t1<=10,has_third_decision=t2<=10))
            for seat,value in moves:
                assert value in residual[seat]
                residual[seat].remove(value)
        counts["games"]+=1
        counts["wins"]+=int(win)
        counts["observed_full_rounds"]+=len(public)
        counts["games_with_eligible_sender"]+=int(matched_game)
    assert dict(counts)==row["counts"], (n,"counter mismatch",dict(counts),row["counts"])
    assert dict(sorted(by_round.items()))==row["eligible_by_round"]
    assert witness==row["first_verified_witnesses"], (n,"witness mismatch",witness)
    return dict(players=n,starts=STARTS[n],games=300,independent_counts=dict(counts),
      first_witnesses_verified=len(witness),all_original_decks_and_full_games_physically_replayed=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6))
    p.add_argument("--archive-only",action="store_true")
    args=p.parse_args()
    doc=json.loads(RECORDS.read_text())
    rows=check_archive(doc)
    deliberate_tamper(doc)
    print("H472_ARCHIVAL_AND_TAMPER_PASS",flush=True)
    if not args.archive_only:
        for row in rows:
            if args.players is None or args.players==row["players"]:
                print("H472_INDEPENDENT_ORIGINAL_PASS "+json.dumps(
                     independent_block(row),sort_keys=True),flush=True)


if __name__=="__main__":
    main()
