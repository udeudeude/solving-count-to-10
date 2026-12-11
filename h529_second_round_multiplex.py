"""H529: fresh paired ORIGINAL second-round 4/5/6 after SAME champion first row.

This is a local two-row physical experiment, NOT full-game winning evidence.
Each live choice uses only own hand, public attributed history/target and seat.
"""
import argparse, json
from collections import Counter
from math import comb
from random import Random
from game import deal
from standard_champions import champion_standard
from h528_role_multiplex_exact import CHARTS,sizes

STARTS={n:(20411300000+10000*n,20411301000+10000*n) for n in (4,5,6)}
MODES=("champion","disjoint_best","multiplex_no_triple","multiplex_exploratory")
METRICS=("second_progress","second_progress_two","second_progress_three",
         "total_through_three","total_through_four","public_necessary_rank_death")

def pick_rank(hand,target,seat,chart):
    if not hand or not 1<=target<=10 or not 0<=seat<len(chart):
        raise ValueError("invalid physical second-round private input")
    role=chart[seat]
    for j in range(3):
        rank=target+j
        if rank<=10 and (role&(1<<j)) and rank in hand:
            return rank
    # Obsolete ranks cost nothing in future counts. Otherwise choose a
    # privately duplicated high rank to reduce potentially fatal expenditure.
    obsolete=[r for r in hand if r<target]
    future=[r for r in hand if r>=target+3]
    safe=obsolete or future or list(hand)
    multiplicity=Counter(hand)
    return min(safe,key=lambda r:(-multiplicity[r],(r-seat)%11,r))

def resolve(target,moves):
    shown=Counter(r for _,r in moves)
    new=target
    while new<=10 and shown[new]==1:
        new+=1
    return new

def champion_two_rounds(original,n,seed):
    if n not in STARTS:
        raise ValueError("invalid original STANDARD count")
    hands=[list(hand) for hand in original]
    policy=champion_standard(n)
    rng=Random(seed+10000000)
    rows=[]
    target=1
    for round_index in (0,1):
        if target>10:
            break
        moves=[]
        for seat,hand in enumerate(hands):
            assert hand
            rank=policy(tuple(hand),target,tuple(rows),seat,rng)
            if not isinstance(rank,int) or rank not in hand:
                raise AssertionError(("illegal champion own-card choice",seed,seat,rank))
            moves.append((seat,rank))
        before=target
        for seat,card in moves:
            hands[seat].remove(card)
        target=resolve(before,moves)
        rows.append((before,tuple(moves),target))
    return tuple(rows)

def candidate_two_rows(original,n,first_row,mode):
    if n not in CHARTS or mode not in CHARTS[n]:
        raise ValueError("invalid candidate")
    hands=[list(hand) for hand in original]
    for seat,rank in first_row[1]:
        hands[seat].remove(rank)
    target=first_row[2]
    if target>10:
        return (first_row,)
    second=tuple((seat,pick_rank(tuple(hand),target,seat,CHARTS[n][mode]))
                 for seat,hand in enumerate(hands))
    return (first_row,(target,second,resolve(target,second)))

def independent_verify(original,history,n):
    hands=[Counter(h) for h in original]
    target=1
    used=Counter()
    for before,moves,after in history:
        assert before==target
        assert tuple(s for s,_ in moves)==tuple(range(n))
        shown=Counter()
        for seat,rank in moves:
            assert hands[seat][rank]>0
            hands[seat][rank]-=1
            shown[rank]+=1
            used[rank]+=1
        while target<=10 and shown[target]==1:
            target+=1
        assert target==after
    return target,used

def metrics(history,used):
    first=history[0][2]
    final=history[-1][2]
    doomed=tuple(r for r in range(final,11) if used[r]==3)
    return {"second_progress":int(final>=first+1),
            "second_progress_two":int(final>=first+2),
            "second_progress_three":int(final>=first+3),
            "total_through_three":int(final>=4),
            "total_through_four":int(final>=5),
            "public_necessary_rank_death":int(bool(doomed))},doomed

def paired_p(a,b):
    count=a+b
    return min(1.,2*sum(comb(count,k) for k in range(min(a,b)+1))/2**count) if count else 1.

def trial(n,start,games=500):
    if n not in STARTS or start not in STARTS[n] or not 2<=games<=500:
        raise ValueError("frozen two fresh original cohorts per count")
    flags={m:{k:bytearray(games) for k in METRICS} for m in MODES}
    examples={}
    first_targets=Counter()
    changed=Counter()
    for i in range(games):
        seed=start+i
        original=deal(n,Random(seed))
        assert tuple(map(len,original))==sizes(n)
        assert Counter(c for h in original for c in h)==Counter({r:3 for r in range(1,11)})
        baseline=champion_two_rounds(original,n,seed)
        outputs={}
        for mode in MODES:
            hist=baseline if mode=="champion" else candidate_two_rows(
                original,n,baseline[0],mode)
            end,used=independent_verify(original,hist,n)
            assert end==hist[-1][2] and len(hist) in (1,2)
            score,doomed=metrics(hist,used)
            for k in METRICS:
                flags[mode][k][i]=score[k]
            outputs[mode]=(hist,score,doomed)
        champion=outputs["champion"][0]
        first_targets[str(champion[0][2])]+=1
        assert all(outputs[m][0][0]==champion[0] for m in MODES)
        for mode in MODES[1:]:
            alt,score,doomed=outputs[mode]
            changed[mode]+=int(alt!=champion)
            for k in ("second_progress","public_necessary_rank_death"):
                base=outputs["champion"][1][k]
                if score[k]!=base:
                    label=mode+"_"+k+("_up" if score[k]>base else "_down")
                    examples.setdefault(label,{
                        "seed":seed,"champion":champion,
                        "challenger":alt,"champion_doomed":outputs["champion"][2],
                        "challenger_doomed":doomed})
        if (i+1)%100==0:
            print("H529_PROGRESS",n,start,i+1,flush=True)
    totals={m:{k:sum(x) for k,x in flag.items()} for m,flag in flags.items()}
    paired={}
    for mode in MODES[1:]:
        paired[mode]={}
        for k in METRICS:
            a,b=flags["champion"][k],flags[mode][k]
            rescue=sum(x==0 and y==1 for x,y in zip(a,b))
            regress=sum(x==1 and y==0 for x,y in zip(a,b))
            assert rescue-regress==totals[mode][k]-totals["champion"][k]
            paired[mode][k]={"rescues":rescue,"regressions":regress,
                             "two_sided_p":paired_p(rescue,regress)}
    result={"experiment":"H529","players":n,"start":start,"games":games,
            "first_row_champion_identical_all_arms":True,
            "original_30_card_deck":True,"one_card_per_active_player":True,
            "opening_two_rows_only":True,"holdouts_used":False,
            "metrics":totals,"paired":paired,
            "first_round_target_counts":dict(first_targets),
            "second_row_changed":dict(changed),"examples":examples,
            "flags_hex":{m:{k:bytes(v).hex() for k,v in d.items()}
                         for m,d in flags.items()}}
    print("H529_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=500)
    a=p.parse_args()
    trial(a.players,a.start,a.games)
