"""H533: selective, own-hand-only public claimant cap on champion SECOND row.

FIRST ROW AND PROPOSED SECOND ACTIONS re-executed with the same seeded qualified
champion (including policy state). Only single-copy own target offers are eligible
for a coordinated, publicly precommitted yield. Two-row evidence, NEVER wins.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal
from standard_champions import champion_standard
from h529_second_round_multiplex import resolve,independent_verify,metrics,paired_p

STARTS={
    4:(20411440000,20411441000),
    5:(20411450000,20411451000),
    6:(20411460000,20411461000),
}
MODES=("champion","cap2_obsolete","cap2_duplicate","cap3_duplicate",
       "cap2_stall_duplicate")
METRICS=("second_progress","second_progress_two","second_progress_three",
         "total_through_three","total_through_four","public_necessary_rank_death")


def local_thin(hand,target,history,seat,proposed,players,mode):
    """No opposing hands, no simultaneous moves, no future private information."""
    if (not hand or not history or mode not in MODES or players not in STARTS
            or not 0<=seat<players or not 1<=target<=10
            or proposed not in hand):
        raise ValueError("invalid H533 private proposal")
    if mode=="champion" or proposed!=target or hand.count(target)!=1:
        return proposed
    publicly_spent=sum(v==target for _before,moves,_after in history
                       for _s,v in moves)
    # Two publicly spent copies leave a uniquely held surviving target:
    # do not suppress what is already guaranteed collision-free.
    if publicly_spent>=2:
        return proposed
    if mode=="cap2_stall_duplicate" and history[-1][0]!=history[-1][2]:
        return proposed
    cap=3 if mode=="cap3_duplicate" else 2
    first=(target-1+len(history))%players
    allowed={(first+j)%players for j in range(cap)}
    if seat in allowed:
        return proposed
    obsolete=[v for v in hand if v<target]
    counts=Counter(hand)
    doubles=[v for v in hand if v>target and counts[v]>=2]
    if obsolete:
        return min(obsolete,key=lambda v:(-counts[v],v))
    if mode!="cap2_obsolete" and doubles:
        return min(doubles,key=lambda v:(-counts[v],v))
    return proposed


def champion_two(original,players,seed):
    if players not in STARTS:
        raise ValueError("only STANDARD FOUR FIVE SIX")
    champion=champion_standard(players)
    rng=Random(seed+10000000)
    hands=[list(h) for h in original]
    target=1
    hist=[]
    for _row in range(2):
        if target>10:
            break
        moves=[]
        for seat,hand in enumerate(hands):
            chosen=champion(tuple(hand),target,tuple(hist),seat,rng)
            if not isinstance(chosen,int) or chosen not in hand:
                raise AssertionError(("champion illegal",seed,seat,chosen))
            moves.append((seat,chosen))
        after=resolve(target,moves)
        for seat,value in moves:
            hands[seat].remove(value)
        hist.append((target,tuple(moves),after))
        target=after
    return tuple(hist)


def candidate_two(original,players,seed,first,mode):
    """Re-execute genuine champion first row to preserve random/state inputs."""
    if mode not in MODES or players not in STARTS:
        raise ValueError("frozen modes/players only")
    champion=champion_standard(players)
    rng=Random(seed+10000000)
    hands=[list(h) for h in original]
    observed=[]
    for seat,hand in enumerate(hands):
        v=champion(tuple(hand),1,(),seat,rng)
        if not isinstance(v,int) or v not in hand:
            raise AssertionError("candidate first-row champion illegal")
        observed.append((seat,v))
    rebuilt=(1,tuple(observed),resolve(1,observed))
    if rebuilt!=first:
        raise AssertionError(("first-row integrity",seed,first,rebuilt))
    for seat,v in observed:
        hands[seat].remove(v)
    if first[2]>10:
        return (first,),0
    proposed=[]
    actions=[]
    for seat,hand in enumerate(hands):
        v=champion(tuple(hand),first[2],(first,),seat,rng)
        if not isinstance(v,int) or v not in hand:
            raise AssertionError(("second-row own-action illegal",seat,v))
        proposed.append((seat,v))
        selection=local_thin(tuple(hand),first[2],(first,),seat,v,players,mode)
        if selection not in hand:
            raise AssertionError(("candidate own-card illegal",seat,selection))
        actions.append((seat,selection))
    if mode=="champion":
        assert actions==proposed
    return (first,(first[2],tuple(actions),resolve(first[2],actions))),sum(
        a!=b for (_seat,a),(_seat2,b) in zip(actions,proposed))


def trial(players,start,games=500):
    if (players not in STARTS or start not in STARTS[players]
            or not 2<=games<=500):
        raise ValueError("only frozen ORIGINAL H533 cohorts")
    binary={m:{k:bytearray(games) for k in METRICS} for m in MODES}
    changed=Counter()
    changed_cards=Counter()
    examples={}
    first_targets=Counter()
    for i in range(games):
        seed=start+i
        physical=deal(players,Random(seed))
        lengths=tuple(map(len,physical))
        assert lengths==((8,8,7,7) if players==4 else
                         (6,)*5 if players==5 else (5,)*6)
        assert Counter(v for hand in physical for v in hand)==Counter(
            {r:3 for r in range(1,11)})
        genuine=champion_two(physical,players,seed)
        first_targets[str(genuine[0][2])]+=1
        records={}
        for mode in MODES:
            rows,cards=candidate_two(physical,players,seed,genuine[0],mode)
            if mode=="champion" and rows!=genuine:
                raise AssertionError(("replay mismatch",players,seed))
            assert rows[0]==genuine[0] and len(rows)==len(genuine)
            _last,spent=independent_verify(physical,rows,players)
            score,doomed=metrics(rows,spent)
            for key in METRICS:
                binary[mode][key][i]=score[key]
            changed[mode]+=int(rows!=genuine)
            changed_cards[mode]+=cards
            records[mode]=(rows,score,doomed)
        base=records["champion"]
        for mode in MODES[1:]:
            alternate=records[mode]
            for key in ("second_progress","public_necessary_rank_death"):
                direction=alternate[1][key]-base[1][key]
                if direction:
                    label=f"{mode}_{key}_{'up' if direction>0 else 'down'}"
                    examples.setdefault(label,{
                        "seed":seed,"champion":base[0],
                        "challenger":alternate[0],
                        "champion_doomed":base[2],
                        "challenger_doomed":alternate[2]})
        if (i+1)%100==0:
            print("H533_PROGRESS",players,start,i+1,flush=True)
    totals={mode:{key:sum(v) for key,v in row.items()}
            for mode,row in binary.items()}
    pairs={}
    for mode in MODES[1:]:
        pairs[mode]={}
        for key in METRICS:
            a,b=binary["champion"][key],binary[mode][key]
            rescues=sum(x==0 and y==1 for x,y in zip(a,b))
            regressions=sum(x==1 and y==0 for x,y in zip(a,b))
            assert rescues-regressions==totals[mode][key]-totals["champion"][key]
            pairs[mode][key]={
                "rescues":rescues,"regressions":regressions,
                "two_sided_p":paired_p(rescues,regressions)}
    result={
        "experiment":"H533","players":players,"start":start,"games":games,
        "original_30_physical_cards":True,"one_card_per_active_player":True,
        "champion_first_row_identical":True,
        "only_two_round_metrics_not_full_game_wins":True,
        "championship_holdouts_used":False,
        "totals":totals,"pairs":pairs,
        "second_rows_changed":dict(changed),
        "individual_cards_changed":dict(changed_cards),
        "first_targets":dict(first_targets),
        "examples":examples,
        "flags_hex":{mode:{key:bytes(v).hex() for key,v in row.items()}
                     for mode,row in binary.items()},
    }
    print("H533_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=500)
    args=parser.parse_args()
    trial(args.players,args.start,args.games)
