"""H595: independently audit silent FIRST FATAL rows for Hall capacity cuts.

Retrospective offline research ONLY. Player policies are unchanged champions:
opponents' private holdings are read after the game solely for diagnosis.
For any subset of still-needed ranks S, each rank needs one unique
player-round appointment. If |S| > rounds_left * |possible_owners(S)|,
no winning suffix exists. This is a proved NECESSARY condition, not iff.
"""
import json
from collections import Counter
from itertools import combinations, product
from random import Random

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h591_independent_terminal_bruteforce import next_count, remaining, enumerate_winner

CAP = {4:7,5:6,6:5}
LENGTHS = {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}


def first_public_death(trace):
    spent=Counter()
    for k, (_,moves,after) in enumerate(trace,1):
        spent.update(v for _,v in moves)
        if any(spent[v]==3 for v in range(after,11)):
            return k
    return None


def hall_rank_capacity(physical_left,target,rounds):
    """Enumerate every subset of needed ranks, no scheduling oracle imported."""
    needed=tuple(range(target,11))
    possible_owners={v:tuple(seat for seat,h in enumerate(physical_left) if v in h)
                     for v in needed}
    cuts=[]
    for size in range(1,len(needed)+1):
        for subset in combinations(needed,size):
            actors=sorted({seat for v in subset for seat in possible_owners[v]})
            deficit=size-rounds*len(actors)
            if deficit>0:
                cuts.append((deficit, subset, tuple(actors)))
    if not cuts: return None
    deficit,subset,actors=max(cuts,key=lambda z:(z[0],-len(z[1])))
    return dict(ranks=list(subset),holders=list(actors),
                deficit=deficit,remaining_rounds=rounds)


def analyze():
    with open("H595_CAPTURED_H593_VERIFIED_SOURCE.json",encoding="utf-8") as f:
        archive=json.load(f)
    assert archive["run_id"]==49016191579
    results={}
    for players,name in ((4,"four"),(5,"five"),(6,"six")):
        src=archive["source"][name]
        assert src["players"]==players and src["games"]==120
        start={4:20589340000,5:20589350000,6:20589360000}[players]
        assert src["start"]==start
        flags=bytes.fromhex(src["flags_hex"])
        assert len(flags)==120 and all(v in (0,1) for v in flags)
        losses={int(c["seed"]):c for c in src["sample_cases"]}
        assert len(losses)==src["losses"]==120-src["wins"]
        assert len(set(losses))==len(losses)
        counts=Counter()
        silent_rows=[]
        cut_counts=Counter()
        for i in range(120):
            seed=start+i
            hand=deal(players,Random(seed))
            assert tuple(map(len,hand))==LENGTHS[players]
            assert Counter(v for h in hand for v in h)==Counter({v:3 for v in range(1,11)})
            win,trace=play(hand,champion_standard(players),
                           Random(seed+10000000),cards_per_turn=1,trace=True)
            assert int(win)==flags[i],(players,seed)
            assert (independent_replay(hand,trace)>10)==win
            assert len(trace)<=CAP[players]
            assert all(tuple(s for s,_ in moves)==tuple(range(players))
                       for _,moves,_ in trace)
            if win:
                assert seed not in losses
                continue
            assert len(trace)==CAP[players] and seed in losses
            c=losses[seed]
            k=c["fatal_round"]
            assert 1<=k<=CAP[players]
            assert c["target_before"]==trace[k-1][0]
            assert c["target_after"]==trace[k-1][2]
            assert c["first_public_death"]==first_public_death(trace)
            left=remaining(hand,trace[:k])
            t=trace[k-1][2]
            spent=Counter(v for _,moves,_ in trace[:k] for _,v in moves)
            missing=[v for v in range(t,11) if spent[v]==3]
            assert c["after_missing"]==missing
            assert c["rank_silent"]== (not missing)
            if not missing:
                counts["silent"]+=1
                q=CAP[players]-k
                assert q>=1,(players,seed)
                cut=hall_rank_capacity(left,t,q)
                before_left=remaining(hand,trace[:k-1])
                pre=hall_rank_capacity(before_left,trace[k-1][0],q+1)
                assert pre is None, ("necessary Hall cut before first fatal",players,seed,pre)
                cut_counts["hall_cut" if cut else "no_hall_cut"]+=1
                silent_rows.append(dict(seed=seed,round=k,target_after=t,
                    rounds_remaining=q,first_public_death=c["first_public_death"],
                    hall_rank_cut=cut))
            else:
                counts["visible_rank_death"]+=1
        assert sum(flags)==src["wins"]
        assert counts["silent"]==src["totals"]["rank_silent"]
        assert counts["visible_rank_death"]==src["totals"]["publicly_missing_at_first_fatal"]
        results[name]=dict(players=players,games=120,wins=src["wins"],
            losses=src["losses"],silent=counts["silent"],
            first_fatal_visible=counts["visible_rank_death"],
            capacity_cut_count=dict(cut_counts),
            silent_examples=silent_rows)
        print("H595_COUNT",name,json.dumps({k:v for k,v in results[name].items()
              if k!="silent_examples"},sort_keys=True),flush=True)

    # Exhaustive physical, independent non-oracle final round for slow rescue.
    seed=20589350003
    orig=deal(5,Random(seed))
    won,trace=play(orig,champion_standard(5),Random(seed+10000000),trace=True)
    assert not won and len(trace)==6
    source=archive["source"]["five"]
    case=next(c for c in source["finite_one_seat_exhaustions"] if c["seed"]==seed)
    assert case["fatal_round"]==5 and case["target_after"]==8
    assert case["first_slower_success"] is not None
    old=tuple(v for _,v in trace[4][1])
    assert old[4]==7
    left=remaining(orig,trace[:4])
    assert 10 in left[4]
    assert next_count(trace[4][0],old)==8
    old_after=remaining(orig,trace[:5])
    assert enumerate_winner(old_after,8,1) is None
    altered=list(old)
    altered[4]=10
    assert next_count(trace[4][0],altered)==7
    modified=[list(h) for h in left]
    for seat,rank in enumerate(altered):modified[seat].remove(rank)
    # Exhaust all physical final simultaneous rows, independently of H589 oracle.
    winners=tuple(row for row in product(*(sorted(set(h)) for h in modified))
                  if next_count(7,row)>10)
    assert tuple(case["first_slower_success"]["full_winner_rows"][0])==tuple(altered)
    assert tuple(case["first_slower_success"]["full_winner_rows"][1]) in winners
    assert winners,(seed,old,altered)
    results["five_slow_witness"]=dict(seed=seed,old_penultimate=list(old),
       new_penultimate=altered,old_target=8,new_target=7,
       last_row_win_count=len(winners),
       example_final=list(winners[0]))
    print("H595_SLOWER_RESCUE",json.dumps(results["five_slow_witness"],sort_keys=True),flush=True)
    print("H595_RESULT "+json.dumps(results,sort_keys=True),flush=True)


if __name__=="__main__":
    analyze()
