"""H532 independent second-source physical replay of ALL H529 original second rows.

Does not import game.deal/game.play/h529/H528 candidate selector. Each deal is
physical shuffle and seat assignment; the only shared component is the
qualified champion policy itself, which is what is being tested unchanged.
"""
import argparse
import json
from collections import Counter
from pathlib import Path
from random import Random
from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H531_CAPTURED_H529_ORIGINAL_SECOND_ROUNDS.json")
GROUPS={
 4:{"disjoint_best":(1,4,2,2),"multiplex_no_triple":(6,1,6,0),
    "multiplex_exploratory":(6,5,0,7)},
 5:{"disjoint_best":(1,2,2,4,4),"multiplex_no_triple":(4,1,1,6,2),
    "multiplex_exploratory":(4,3,3,4,2)},
 6:{"disjoint_best":(1,1,2,2,4,4),"multiplex_no_triple":(4,4,1,1,2,2),
    "multiplex_exploratory":(4,6,7,7,0,0)}
}
METRICS=("second_progress","second_progress_two","second_progress_three",
         "total_through_three","total_through_four","public_necessary_rank_death")
STORES=("champion","disjoint_best","multiplex_no_triple","multiplex_exploratory")
STARTS={4:(20411340000,20411341000),5:(20411350000,20411351000),
        6:(20411360000,20411361000)}

def physical_deal(n,seed):
    if n not in GROUPS:
        raise ValueError("FOUR/FIVE/SIX physical only")
    cards=[r for r in range(1,11) for _ in range(3)]
    Random(seed).shuffle(cards)
    return [list(cards[seat::n]) for seat in range(n)]

def independent_target(before,moves):
    counts=Counter(v for seat,v in moves)
    target=before
    while target<=10 and counts[target]==1:
        target+=1
    return target

def legal_private_card(hand,target,seat,chart):
    mask=chart[seat]
    for delta in range(3):
        rank=target+delta
        if rank<=10 and mask&(1<<delta) and rank in hand:
            return rank
    old=[v for v in hand if v<target]
    reserve=[v for v in hand if v>=target+3]
    eligible=old if old else reserve if reserve else hand
    count=Counter(hand)
    return min(eligible,key=lambda r:(-count[r],(r-seat)%11,r))

def physical_round(hands,policy,target,history,rng):
    n=len(hands)
    moves=[]
    for seat in range(n):
        hand=hands[seat]
        card=policy(tuple(hand),target,tuple(history),seat,rng)
        if not isinstance(card,int) or card not in hand:
            raise AssertionError(("not own physical card",seat,card))
        moves.append((seat,card))
    for seat,card in moves:
        hands[seat].remove(card)
    return (target,tuple(moves),independent_target(target,moves))

def recompute(n,seed):
    original=physical_deal(n,seed)
    deck=Counter(v for h in original for v in h)
    assert deck==Counter({r:3 for r in range(1,11)})
    hand_lengths=tuple(map(len,original))
    assert hand_lengths==((8,8,7,7) if n==4 else (30//n,)*n)
    control=[list(h) for h in original]
    champion=champion_standard(n)
    rng=Random(seed+10000000)
    first=physical_round(control,champion,1,(),rng)
    if first[-1]<=10:
        second=physical_round(control,champion,first[-1],(first,),rng)
        championship_rows=(first,second)
    else:
        championship_rows=(first,)
    histories={"champion":championship_rows}
    for mode,chart in GROUPS[n].items():
        alt=[list(h) for h in original]
        for seat,v in first[1]:
            alt[seat].remove(v)
        if first[-1]<=10:
            def candidate(hand,target,history,seat,_rng):
                return legal_private_card(list(hand),target,seat,chart)
            row=physical_round(alt,candidate,first[-1],(first,),Random(0))
            histories[mode]=(first,row)
        else:
            histories[mode]=(first,)
    result={}
    for mode,rows in histories.items():
        assert rows[0]==first
        used=Counter()
        for before,moves,after in rows:
            assert tuple(seat for seat,_ in moves)==tuple(range(n))
            assert after==independent_target(before,moves)
            used.update(v for seat,v in moves)
        current=first[-1]
        final=rows[-1][-1]
        dead=int(any(used[v]==3 for v in range(final,11)))
        result[mode]={
            "second_progress":int(final>=current+1),
            "second_progress_two":int(final>=current+2),
            "second_progress_three":int(final>=current+3),
            "total_through_three":int(final>=4),
            "total_through_four":int(final>=5),
            "public_necessary_rank_death":dead}
    return result

def verify_shard(n,start,games=500,archive=None):
    if n not in STARTS or start not in STARTS[n] or not 1<=games<=500:
        raise ValueError("only frozen H529 source shards")
    if archive is None:
        archive=json.loads(ARCHIVE.read_text(encoding="utf-8"))
    if archive["source_original_game_rows"]!=3000 or archive["championship_holdouts_used"]:
        raise AssertionError("wrong original archive metadata")
    matches=[q for q in archive["original_cohorts"]
             if q["players"]==n and q["start"]==start]
    if len(matches)!=1 or matches[0]["games"]!=500:
        raise AssertionError("missing or duplicated H529 original shard")
    original=matches[0]
    flags={name:{k:bytearray(games) for k in METRICS} for name in STORES}
    for i in range(games):
        out=recompute(n,start+i)
        for mode in STORES:
            for metric in METRICS:
                flag=out[mode][metric]
                flags[mode][metric][i]=flag
                literal=bytes.fromhex(original["flags_hex"][mode][metric])
                if len(literal)!=500 or literal[i]!=flag:
                    raise AssertionError(("ORIGINAL BIT MISMATCH",
                                          n,start,i,mode,metric,flag,
                                          literal[i] if i<len(literal) else None))
        if (i+1)%100==0:
            print("H532_REPLAY",n,start,i+1,flush=True)
    return {mode:{metric:sum(bits) for metric,bits in modes.items()}
            for mode,modes in flags.items()}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=500)
    args=parser.parse_args()
    print("H532_VERIFIED "+json.dumps({"players":args.players,"start":args.start,
              "games":args.games,"counts":verify_shard(args.players,args.start,args.games)},
              sort_keys=True),flush=True)
