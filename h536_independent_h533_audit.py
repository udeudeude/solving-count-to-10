"""H536 independent physical-deck/row replay and tamper audit of 90k H533 flags.

Does NOT import game.deal/game.play or H533/H529 selectors, resolver or scorer.
Uses only frozen champion policies and ORIGINAL immutable archived source bytes.
"""
import argparse
import json
from collections import Counter
from pathlib import Path
from random import Random
from standard_champions import champion_standard

ARCHIVE=Path(__file__).with_name("H535_CAPTURED_H533_ORIGINAL_SECOND_ROUNDS.json")
STARTS={4:(20411440000,20411441000),
        5:(20411450000,20411451000),
        6:(20411460000,20411461000)}
MODES=("champion","cap2_obsolete","cap2_duplicate","cap3_duplicate",
       "cap2_stall_duplicate")
METRICS=("second_progress","second_progress_two","second_progress_three",
         "total_through_three","total_through_four","public_necessary_rank_death")


def physical_shuffle(players,seed):
    deck=[rank for rank in range(1,11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return [deck[i::players] for i in range(players)]


def independent_count(target,moves):
    shown=Counter(card for _seat,card in moves)
    while target<=10 and shown[target]==1:
        target+=1
    return target


def independent_yield(hand,seat,players,target,first,proposal,mode):
    if proposal!=target or hand.count(target)!=1 or mode=="champion":
        return proposal
    spent=sum(rank==target for _seat,rank in first[1])
    if spent>=2:
        return proposal
    if mode=="cap2_stall_duplicate" and first[0]!=first[2]:
        return proposal
    subset=3 if mode=="cap3_duplicate" else 2
    starter=(target+len((first,))-1)%players
    if (seat-starter)%players<subset:
        return proposal
    counts=Counter(hand)
    old=[r for r in hand if r<target]
    if old:
        old.sort(key=lambda r:(-counts[r],r))
        return old[0]
    if mode=="cap2_obsolete":
        return proposal
    higher=[r for r in hand if r>target and counts[r]>=2]
    if higher:
        higher.sort(key=lambda r:(-counts[r],r))
        return higher[0]
    return proposal


def original_two_rows(players,seed):
    hands=physical_shuffle(players,seed)
    expected=(8,8,7,7) if players==4 else (30//players,)*players
    assert tuple(map(len,hands))==expected
    assert Counter(v for hand in hands for v in hand)==Counter({
        v:3 for v in range(1,11)})
    champ=champion_standard(players)
    rng=Random(seed+10000000)
    first_moves=[]
    for seat,hand in enumerate(hands):
        card=champ(tuple(hand),1,(),seat,rng)
        assert card in hand
        first_moves.append((seat,card))
    first=(1,tuple(first_moves),independent_count(1,first_moves))
    if first[2]>10:
        return {mode:(first,) for mode in MODES}
    remaining=[hand.copy() for hand in hands]
    for seat,card in first_moves:
        remaining[seat].remove(card)
    proposals=[]
    for seat,hand in enumerate(remaining):
        choice=champ(tuple(hand),first[2],(first,),seat,rng)
        assert choice in hand
        proposals.append(choice)
    rows={}
    for mode in MODES:
        picks=[]
        for seat,hand in enumerate(remaining):
            selected=independent_yield(tuple(hand),seat,players,first[2],
                                       first,proposals[seat],mode)
            assert selected in hand
            picks.append((seat,selected))
        rows[mode]=(first,(first[2],tuple(picks),independent_count(first[2],picks)))
    return rows


def recompute_metrics(rows):
    spent=Counter(v for _before,moves,_after in rows
                  for _seat,v in moves)
    before_second=rows[0][2]
    final=rows[-1][2]
    return dict(
        second_progress=int(final>=before_second+1),
        second_progress_two=int(final>=before_second+2),
        second_progress_three=int(final>=before_second+3),
        total_through_three=int(final>=4),
        total_through_four=int(final>=5),
        public_necessary_rank_death=int(any(
            spent[v]==3 for v in range(final,11))))


def verify(players,start,games=500,archive=None):
    if players not in STARTS or start not in STARTS[players] or not 1<=games<=500:
        raise ValueError("only frozen original development shards")
    source=json.loads(ARCHIVE.read_text(encoding="utf-8")) if archive is None else archive
    if (source.get("study")!="H533" or source.get("source_original_deals")!=3000
            or source.get("complete_source_jobs")!=7):
        raise AssertionError("invalid archive metadata")
    cohorts=[c for c in source["source_payloads"]
             if c["players"]==players and c["start"]==start]
    if len(cohorts)!=1 or cohorts[0]["games"]!=500:
        raise AssertionError("missing/duplicate source original cohort")
    original=cohorts[0]
    observed={mode:{key:0 for key in METRICS} for mode in MODES}
    literals={}
    for mode in MODES:
        literals[mode]={}
        for metric in METRICS:
            raw=bytes.fromhex(original["flags_hex"][mode][metric])
            if len(raw)!=500 or not set(raw)<=set((0,1)):
                raise AssertionError(("source flag corruption",mode,metric))
            literals[mode][metric]=raw
    for i in range(games):
        outputs=original_two_rows(players,start+i)
        benchmark=outputs["champion"]
        for mode,rows in outputs.items():
            assert rows[0]==benchmark[0]
            if mode=="champion":
                assert rows==benchmark
            metric=recompute_metrics(rows)
            for key in METRICS:
                value=metric[key]
                observed[mode][key]+=value
                if literals[mode][key][i]!=value:
                    raise AssertionError(("PHYSICAL ORIGINAL BIT MISMATCH",
                        players,start,i,mode,key,value,literals[mode][key][i]))
        if (i+1)%100==0:
            print("H536_PROGRESS",players,start,i+1,flush=True)
    return observed


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=500)
    a=parser.parse_args()
    print("H536_COMPLETE "+json.dumps({"players":a.players,"start":a.start,
          "games":a.games,"independently_checked_counts":
          verify(a.players,a.start,a.games)},sort_keys=True),flush=True)
