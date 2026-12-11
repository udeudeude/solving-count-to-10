"""H468: exact restricted-pair Bayesian odds for H466's identical worlds.

This is an exact ORIGINAL shuffled 30-card *initial-hand rank multiset*
likelihood calculation, NOT a playable policy or random-deal win estimate.
The real posterior must include all other compatible hand allocations and
condition on the actual champion's historical action probabilities.
"""
import json
from collections import Counter
from fractions import Fraction
from math import factorial, prod
from random import Random

from game import play
from final_round_reservation import independent_replay
from h466_indistinguishable_yield_worlds import (
    hands_for, public_agreed_policy, PREFIX)


def rank_multiset_probability(hands, copies_per_rank=3):
    """Exact probability of complete labelled-deck shuffle rank-hand event.

    Every seat has fixed dealt slot positions and copies of a number are
    labelled for combinatorial counting but indistinguishable for play.
    Returns Fraction, not floating point, so relative odds are exact.
    """
    all_cards=Counter(card for hand in hands for card in hand)
    if not all_cards or any(v!=copies_per_rank for v in all_cards.values()):
        raise ValueError("complete uniform-rank deck required")
    slots=sum(map(len,hands))
    numerator=(prod(factorial(len(hand)) for hand in hands)
               * prod(factorial(k) for k in all_cards.values()))
    denominator=factorial(slots)*prod(
        factorial(m)
        for hand in hands for m in Counter(hand).values())
    return Fraction(numerator,denominator)


def duplicate_denominator(hands):
    return prod(factorial(m)
                for hand in hands for m in Counter(hand).values())


def theorem(n):
    if n not in (4,5,6):
        raise ValueError("only real standard 4/5/6 counts")
    worlds={w:hands_for(n,w) for w in ("yield_wins","target_wins")}
    probabilities={w:rank_multiset_probability(h) for w,h in worlds.items()}
    denominators={w:duplicate_denominator(h) for w,h in worlds.items()}
    total=sum(probabilities.values())
    assert total>0
    exact_y=probabilities["yield_wins"]/total
    exact_t=probabilities["target_wins"]/total
    expected={4:(16,32,Fraction(2,3)),
              5:(16,8,Fraction(1,3)),
              6:(8,8,Fraction(1,2))}[n]
    assert (denominators["yield_wins"],denominators["target_wins"],exact_y)==expected
    prefix=None
    actor=None
    outcomes={}
    for world,hands in worlds.items():
        assert Counter(c for hand in hands for c in hand)==Counter({
            r:3 for r in range(1,11)})
        assert tuple(map(len,hands))=={
            4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[n]
        if actor is None:actor=tuple(hands[0])
        assert tuple(hands[0])==actor
        for choice in ("target","yield"):
            win,history=play(hands,public_agreed_policy(n,choice),
                             Random(468000+n),trace=True,cards_per_turn=1)
            assert (independent_replay(hands,history)>10)==win
            pfx=history[:len(PREFIX[n])]
            if prefix is None:prefix=pfx
            assert prefix==pfx
            assert len(history)<={4:7,5:6,6:5}[n]
            outcomes[(world,choice)]=bool(win)
    assert outcomes=={
        ("yield_wins","target"):False,
        ("yield_wins","yield"):True,
        ("target_wins","target"):True,
        ("target_wins","yield"):False}
    return {
        "players":n,
        "denominator_yield":denominators["yield_wins"],
        "denominator_target":denominators["target_wins"],
        "prior_ratio_yield_to_target":str(
            probabilities["yield_wins"]/probabilities["target_wins"]),
        "restricted_world_posterior_yield":str(exact_y),
        "restricted_world_posterior_target":str(exact_t),
        "conditional_best_action":(
            "yield" if exact_y>exact_t else
            "target" if exact_y<exact_t else "tie"),
        "actor_own_initial_hand_identical":True,
        "all_12_original_action_world_outcomes_physically_replayed":True,
        "caveat":"Conditional on precisely two H466 bespoke worlds; not full game posterior"
    }


if __name__=="__main__":
    for n in (4,5,6):
        print("H468_EXACT_RESTRICTED_ODDS "+json.dumps(
            theorem(n),sort_keys=True),flush=True)
