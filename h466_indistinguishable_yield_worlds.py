"""H466 exact identical-observation target-vs-yield adversarial worlds.

For each original 4/5/6 STANDARD count, construct two completely legal
30-card deals with the SAME initial public attributable prefix, the SAME
acting seat-0 full ORIGINAL hand, and the SAME preagreed public/own-hand
policy of every other seat. Yet choosing target 8 is optimal in one world
and yielding obsolete 2 is optimal in the other. Hence no legal seat-0
policy can guarantee choosing correctly in both indistinguishable worlds.

Constructive proof; NOT an estimate of random-deal likelihood, and NOT a
new playable victory improvement.
"""
import json
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay

PREFIX = {
    4: ((1,2,3,8),(4,5,6,7),(1,2,3,4),
        (3,4,5,6),(5,6,7,9),(7,9,10,10)),
    5: ((1,2,3,4,5),(6,7,1,2,3),(4,5,6,7,9),
        (6,7,9,10,10)),
    6: ((1,2,3,4,9,10),(5,6,7,1,2,3),
        (4,5,6,7,9,10))
}
# The actor's (private) remaining hand is (2,8) in all worlds.
# The other seats' residual cards change allocation only, not rank totals.
RESIDUAL = {
    4:{
        "yield_wins":((2,8),(1,8),(9,),(10,)),
        "target_wins":((2,8),(8,9),(10,),(1,)),
    },
    5:{
        "yield_wins":((2,8),(3,8),(4,8),(1,9),(5,10)),
        "target_wins":((2,8),(8,9),(8,10),(1,3),(4,5)),
    },
    6:{
        "yield_wins":((2,8),(3,8),(4,8),(1,9),(5,10),(6,7)),
        "target_wins":((2,8),(8,9),(8,10),(1,3),(4,5),(6,7)),
    }
}
ROUNDS={4:7,5:6,6:5}
TARGET=8
ACTOR=0


def hands_for(n,world):
    if n not in PREFIX or world not in RESIDUAL[n]:
        raise ValueError("only original 4/5/6 source witnesses")
    hands=[list(h) for h in RESIDUAL[n][world]]
    for row in PREFIX[n]:
        for seat,card in enumerate(row):
            hands[seat].append(card)
    assert len(hands)==n
    assert Counter(c for hand in hands for c in hand)==Counter({
        c:3 for c in range(1,11)})
    assert tuple(map(len,hands))=={
        4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[n]
    return tuple(tuple(h) for h in hands)


def public_agreed_policy(n,choice):
    """Globally defined, legal on ANY original deck; no opponent hand leaks.

    For the early rows, follow a preagreed fixed chart when own card present;
    else take the smallest own card. At intervention, seat0 chooses target
    versus obsolete if present. Others use fixed own-hand max/min role chart.
    Final compulsory cards use min, never a peek at other hands.
    """
    if choice not in ("target","yield"):raise ValueError("two actor choices")
    def policy(hand,target,history,seat,rng):
        k=len(history)
        if k<len(PREFIX[n]):
            listed=PREFIX[n][k][seat]
            return listed if listed in hand else min(hand)
        if k==len(PREFIX[n]):
            if seat==0:
                intended=8 if choice=="target" else 2
                return intended if intended in hand else min(hand)
            if n==4:
                return max(hand) if seat==1 else min(hand)
            return max(hand) if seat in (1,2) else min(hand)
        return min(hand)
    return policy


def prove(n):
    if n not in (4,5,6):raise ValueError(n)
    results={}
    original_own=None
    prefix_public=None
    for world in ("yield_wins","target_wins"):
        hands=hands_for(n,world)
        assert hands[0]==hands_for(n,"yield_wins")[0]
        actor_own=hands[0]
        if original_own is None: original_own=actor_own
        assert actor_own==original_own
        for choice in ("target","yield"):
            won,hist=play(hands,public_agreed_policy(n,choice),
                          Random(466000+n),trace=True,cards_per_turn=1)
            assert (independent_replay(hands,hist)>10)==won
            assert len(hist)<=ROUNDS[n]
            assert won or len(hist)==ROUNDS[n]
            prefix=hist[:len(PREFIX[n])]
            assert tuple(tuple(c for _s,c in row) for _t,row,_u in prefix)==PREFIX[n]
            assert prefix[-1][2]==8
            assert all(tuple(s for s,_v in moves)==tuple(range(n))
                       for _before,moves,_after in hist)
            if prefix_public is None:prefix_public=prefix
            assert prefix==prefix_public, (n,world,choice)
            remaining=list(hands[0])
            for _before,moves,_after in prefix:
                remaining.remove(dict(moves)[0])
            assert tuple(sorted(remaining))==(2,8)
            results[(world,choice)]=bool(won)
    assert results[("yield_wins","yield")]
    assert not results[("yield_wins","target")]
    assert results[("target_wins","target")]
    assert not results[("target_wins","yield")]
    return {
        "players":n,
        "identical_actor_private_initial_hand":tuple(sorted(original_own)),
        "identical_public_prefix":prefix_public,
        "actor_private_residual":(2,8),
        "outcomes":{"yield_world_yield":results[("yield_wins","yield")],
                    "yield_world_target":results[("yield_wins","target")],
                    "target_world_target":results[("target_wins","target")],
                    "target_world_yield":results[("target_wins","yield")]},
        "adversarial_minimax_success_upper_bound":0.5,
        "replay_independent":True
    }


if __name__=="__main__":
    for n in (4,5,6):
        print("H466_OBSERVATIONAL_IMPOSSIBILITY "+
              json.dumps(prove(n),sort_keys=True),flush=True)
