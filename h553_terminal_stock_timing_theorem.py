"""H553: terminal public-stock exhaustion theorem and FOUR time-out witness.

With FIVE/SIX one-card STANDARD, all thirty physical cards have been publicly
played in every unsuccessful game, hence every uncounted rank has three exposed
copies. FOUR is different: legal play stops after seven full rows, leaving
one card in each eight-card seat. The explicit original physical-deck witness
has all remaining necessary ranks *still alive* yet time runs out.
"""
from collections import Counter
from random import Random
from game import deal,play,lowest

FOUR_HANDS=(
    (1,5,9,10,3,5,7,9),
    (2,6,9,10,3,5,7,10),
    (3,7,1,2,4,6,8),
    (4,8,1,2,4,6,8),
)
FOUR_ACTIONS=tuple(hand[:7] for hand in FOUR_HANDS)

def scripted_predeal_policy(hand,target,public,seat,rng):
    # Publicly fixed before dealing. Each live decision knows only its own
    # still-held cards, public earlier plays and seat; never others' hands.
    rank=FOUR_ACTIONS[seat][len(public)]
    assert rank in hand
    return rank

def public_remnants(history):
    counts=Counter(rank for before,row,after in history for seat,rank in row)
    return {rank:3-counts[rank] for rank in range(1,11)}

def four_time_exhaustion_witness():
    h=tuple(list(v) for v in FOUR_HANDS)
    assert tuple(map(len,h))==(8,8,7,7)
    assert Counter(rank for hand in h for rank in hand)==Counter({
        rank:3 for rank in range(1,11)})
    won,history=play(h,scripted_predeal_policy,Random(1),trace=True,cards_per_turn=1)
    assert not won and len(history)==7
    assert [entry[2] for entry in history]==[5,9,9,9,9,9,9]
    assert all(tuple(seat for seat,rank in row)==(0,1,2,3)
               for before,row,after in history)
    remaining=public_remnants(history)
    assert remaining=={1:0,2:0,3:0,4:0,5:0,6:0,7:0,8:0,9:1,10:1}
    assert all(remaining[r]>0 for r in range(history[-1][2],11))
    # The nonexistent 8th FOUR round could hypothetically use 9 and 10;
    # the correct seven-round engine must categorically decline it.
    return {"players":4,"won":won,"legal_rounds":len(history),
            "final_target":history[-1][2],
            "final_publicly_unexhausted_needed_ranks":[9,10],
            "remaining_physical_cards":{str(k):v for k,v in remaining.items() if v},
            "hypothetical_illegal_eighth_row_would_complete":True}

def verify_full_deck_necessity(n,seeds=100):
    assert n in (5,6)
    rows=30//n
    losses=0
    for seed in range(seeds):
        cards=deal(n,Random(seed+419001))
        won,h=play(cards,lowest,Random(seed+832130),trace=True,cards_per_turn=1)
        if won:continue
        losses+=1
        assert len(h)==rows
        target=h[-1][2]
        assert target<=10
        rem=public_remnants(h)
        assert all(rem[r]==0 for r in range(target,11))
    return {"players":n,"sampled_losses":losses,"all_necessary_remaining_publicly_exhausted":True}

if __name__=="__main__":
    import json
    print("H553_TERMINAL_THEOREM",json.dumps(
        {"four_constructive_counterexample":four_time_exhaustion_witness(),
         "five":verify_full_deck_necessity(5),
         "six":verify_full_deck_necessity(6),
         "proof":"For FIVE/SIX every unsuccessful game exposes all 30 cards; hence each uncounted rank has 0 remaining copies. FOUR legally exposes only 28 cards, and explicit trace demonstrates a time-out at target9 with one 9 and one 10 unplayed.",
         "not_a_strategy":True,"no_holdouts":True},
        sort_keys=True),flush=True)
