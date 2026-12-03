"""Adversarial indistinguishable-world search for six-player private decisions.

Construct two deals with the SAME public first three rounds and the SAME
fourth-round private hand for one player. The other hidden cards differ.
If their two feasible choices have opposing outcomes under the same fixed
opponent protocol, no deterministic decision depending only on that
player's allowed observation can win in both worlds. This is a conditional
full-deck counterexample, not a bound against all possible team protocols.

The posterior sampler is exhaustive in its support, randomized in its
selection. A found witness is checked independently by full-game replay.
"""
from random import Random
from game import deal,play
from bayesian_endgame import advance
from exact_belief import champion, ExactPublicPosterior
from final_round_reservation import independent_replay


def endgame_outcome(me, hand, other, target, public, action, baseline):
    hypothetical={me:tuple(hand),**other}
    moves=[action if p==me else baseline(hypothetical[p],target,public,p,Random(0))
           for p in range(6)]
    t4=advance(target,moves)
    if t4>10:
        return True
    final=[]
    for p in range(6):
        pair=hypothetical[p]
        final.append(pair[0] if pair[1]==moves[p] else pair[1])
    return advance(t4,final)>10


def reconstruct(public, me, mine, others):
    current={me:tuple(mine),**others}
    return [[v for _,moves,_ in public for p,v in moves if p==seat]
            +list(current[seat]) for seat in range(6)]


def verified_outcome(hands, desired_action, baseline, expected_public):
    class Forced:
        def __call__(self, hand, target, history, player, rng):
            if len(history)==3 and player==0:
                assert desired_action in hand
                return desired_action
            return baseline(hand,target,history,player,rng)
    won, trace=play(hands, Forced(),trace=True)
    assert tuple(trace[:3]) == tuple(expected_public)
    assert (independent_replay(hands,trace)>10)==won
    return won


def search(start=79000000, deals=200, samples=160):
    baseline=champion()
    visited=0
    for seed in range(start,start+deals):
        hands=deal(6,Random(seed))
        _,trace=play(hands,baseline,trace=True)
        if len(trace)<4:
            continue
        public=tuple(trace[:3])
        residual=[list(h) for h in hands]
        for _,moves,_ in public:
            for p,v in moves: residual[p].remove(v)
        player=0
        a,b=residual[player]
        if a==b:
            continue
        posterior=ExactPublicPosterior(baseline,residual[player],public,player)
        target=public[-1][2]
        rng=Random(seed+99000000)
        exclusive={}
        for k in range(samples):
            others=posterior.draw(rng)
            win_a=endgame_outcome(player,(a,b),others,target,public,a,baseline)
            win_b=endgame_outcome(player,(a,b),others,target,public,b,baseline)
            visited+=1
            if win_a != win_b:
                exclusive[bool(win_a)]=(others,k)
            if len(exclusive)==2:
                worlds={}
                for label,(world,draw_index) in exclusive.items():
                    initial=reconstruct(public,player,(a,b),world)
                    won_a=verified_outcome(initial,a,baseline,public)
                    won_b=verified_outcome(initial,b,baseline,public)
                    assert won_a != won_b and won_a==label, (label,won_a,won_b)
                    worlds["only_a" if label else "only_b"]={
                        "other_final_hands":world,
                        "full_deal":initial,
                        "a_wins":won_a,"b_wins":won_b,
                        "sample_index":draw_index}
                print("PROVED_CONDITIONAL_AMBIGUITY",{
                    "seed_observation":seed,
                    "player":player,
                    "own_last_two":(a,b),
                    "public_history":public,
                    "posterior_physical_allocations":posterior.total,
                    "posterior_information_bits":posterior.information_bits,
                    "tested_hypothetical_worlds":visited,
                    "worlds":worlds,
                },flush=True)
                return worlds
    print("NO_WITNESS_IN_SEARCH",start,deals,samples,"worlds_tested",visited,
          "This does NOT disprove hidden-information ambiguity.",flush=True)
    return None


if __name__=="__main__":
    search()
