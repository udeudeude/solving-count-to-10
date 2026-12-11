"""H462: fully original-deck reachable unilateral target YIELD rescue witnesses.

The examples are mathematical POSSIBILITIES, not proof that H461's legal
private/public nominee recognizes or achieves them. This implementation is
independent of the game's simulation engine and champion policies.
"""
from collections import Counter
import json

PREFIX = {
    4: ((1,2,3,8), (4,5,6,7), (1,2,3,4),
        (1,3,4,5), (5,6,6,7), (7,9,9,10)),
    5: ((1,2,3,4,5), (6,7,1,2,3), (4,5,6,7,9),
        (6,7,9,10,10)),
    6: ((1,2,3,4,9,10), (5,6,7,1,2,3),
        (4,5,6,7,9,10))
}
REMAIN = {
    4: ((2,8), (8,10), (9,), (10,)),
    5: ((2,8), (3,8), (4,8), (1,9), (5,10)),
    6: ((2,8), (3,8), (4,8), (1,9), (5,10), (6,7))
}
OLD = {
    4: (8,8,9,10),
    5: (8,8,8,1,5),
    6: (8,8,8,1,5,6)
}
YIELD = {n: (2,) + OLD[n][1:] for n in (4,5,6)}
ROUNDS = {4:7,5:6,6:5}


def independent_count(target, row):
    counts=Counter(row)
    while target <= 10 and counts[target] == 1:
        target+=1
    return target


def original_hands(players):
    assert players in (4,5,6)
    hands=[list(REMAIN[players][s]) for s in range(players)]
    for row in PREFIX[players]:
        for seat,rank in enumerate(row):
            hands[seat].append(rank)
    assert Counter(rank for hand in hands for rank in hand) == Counter({
        rank:3 for rank in range(1,11)})
    assert tuple(map(len,hands)) == {
        4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[players]
    return hands


def independent_replay_case(players, final_decision):
    assert players in (4,5,6)
    rounds=PREFIX[players]+(final_decision,)
    original=original_hands(players)
    remaining=[list(h) for h in original]
    target=1
    history=[]
    for row in rounds:
        assert len(row)==players
        before=target
        assert before <= 10, "an impossible extra turn after prior victory"
        for seat,card in enumerate(row):
            assert card in remaining[seat], (players,seat,card,remaining[seat])
            remaining[seat].remove(card)
        target=independent_count(target,row)
        history.append((before,row,target))
    if target<=10 and players in (5,6):
        # A compulsory last round, with no choice or communication.
        assert all(len(h)==1 for h in remaining)
        row=tuple(h[0] for h in remaining)
        before=target
        for hand in remaining: hand.pop()
        target=independent_count(target,row)
        history.append((before,row,target))
    assert len(history)==ROUNDS[players], (players,history)
    assert len(remaining[0]) == (1 if players==4 else 0)
    if players==4:
        assert tuple(map(len,remaining))==(1,1,0,0)
    else:
        assert not any(remaining)
    return {"victory":target>10, "final_target":target,
            "before_intervention_target":history[len(PREFIX[players])][0],
            "intervention_target":history[len(PREFIX[players])][2],
            "history":history}


def theorem(players):
    old=independent_replay_case(players,OLD[players])
    yielded=independent_replay_case(players,YIELD[players])
    assert old["before_intervention_target"]==8
    assert yielded["before_intervention_target"]==8
    assert old["intervention_target"]==8 and yielded["intervention_target"]==8 if players in (5,6) else True
    assert old["victory"] is False, (players,old)
    assert yielded["victory"] is True, (players,yielded)
    assert yielded["final_target"]==11
    if players==4:
        # SIX earlier public moves, final row 8,8,9,10 -> 2,8,9,10.
        assert old["intervention_target"]==8
        assert yielded["intervention_target"]==11
    else:
        # Three 8s originally wasted and extinct; yielding the first 8
        # preserves it for the compulsory final singleton 8,9,10.
        assert Counter(OLD[players])[8]==3
        assert Counter(YIELD[players])[8]==2
    return {"players":players, "prefix_rounds":len(PREFIX[players]),
            "original_hands":original_hands(players),
            "incumbent_final_target":old["final_target"],
            "yield_final_target":yielded["final_target"],
            "incumbent_loses":not old["victory"],
            "yield_wins":yielded["victory"],
            "remaining_cards_four": (1,1,0,0) if players==4 else None}


if __name__=="__main__":
    for n in (4,5,6):
        print("H462_ORIGINAL_REACHABLE_YIELD "+
              json.dumps(theorem(n),sort_keys=True),flush=True)
