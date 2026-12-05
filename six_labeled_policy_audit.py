"""Independent literal labeled-copy SIX posterior audit.

Unlike policy_conditioned_posterior.py, this oracle does not use candidate_pairs,
prior_play_compatible, win_from_fourth, or dynamic-programming weights. It
explicitly distributes ten individually labeled remaining cards to the five
unobserved seats (113,400 maximum assignments), replays each hypothetical
seat's actions from its reconstructed original five-card hand, then scores
the fourth and forced fifth rounds directly. Outside auditor only.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random

from final_round_reservation import advance


def literal_six_policy_scores(reference, own_pair, history, me):
    if len(history) != 3 or len(own_pair) != 2 or not (0 <= me < 6):
        raise ValueError("SIX STANDARD fourth round requires one own pair")
    if any(tuple(p for p,_ in moves) != tuple(range(6))
           for _, moves, _ in history):
        raise ValueError("one public attributable play per seat required")
    target = history[-1][2]
    shown = Counter(v for _, moves, _ in history for _,v in moves)
    survivors = Counter({v: 3-shown[v] for v in range(1,11)})
    survivors.subtract(own_pair)
    if min(survivors.values()) < 0 or sum(survivors.values()) != 10:
        raise ValueError("own pair incompatible with public physical deck")
    pool = tuple(v for v in range(1,11) for _ in range(survivors[v]))
    others = tuple(p for p in range(6) if p != me)
    played = {p: tuple(v for _,moves,_ in history for q,v in moves if q==p)
              for p in range(6)}

    @lru_cache(maxsize=None)
    def action_of(p, pair):
        # Reverse-reconstruct the original hand, independently from the
        # posterior's prior_play_compatible helper.
        hand = list(pair) + list(played[p])
        if len(hand) != 5:
            return None
        for i,(before, moves, _) in enumerate(history):
            predicted = reference(tuple(hand), before, history[:i],
                                  p, Random(0))
            if predicted != played[p][i] or predicted not in hand:
                return None
            hand.remove(predicted)
        if tuple(sorted(hand)) != pair:
            return None
        try:
            choice = reference(tuple(pair),target,history,p,Random(0))
        except AssertionError as exc:
            # Independent literal enumeration: impossible locally proposed
            # pair with zero complete-world mass is not a physical branch.
            if "actual policy makes observed transcript impossible" in str(exc):
                return None
            raise
        if choice not in pair:
            raise AssertionError("hypothetical policy returned absent card")
        return choice

    if action_of(me,tuple(sorted(own_pair))) is None:
        raise AssertionError("focal player contradicts own publicly shown actions")

    result = [0,0,0]
    current = {}
    unused = tuple(range(10))

    def enumerate_labels(i, remaining):
        if i == len(others):
            if remaining:
                raise AssertionError("unassigned labeled physical cards")
            moves = {p:current[p][1] for p in others}
            for index, my_action in enumerate(own_pair):
                moves[me] = my_action
                next_target = advance(target, tuple(moves[p] for p in range(6)))
                final = []
                for p in range(6):
                    pair = own_pair if p == me else current[p][0]
                    left = list(pair)
                    left.remove(moves[p])
                    final.append(left[0])
                result[index] += int(next_target > 10 or
                                     advance(next_target,final) > 10)
            result[2] += 1
            return
        p = others[i]
        for i1,i2 in combinations(remaining,2):
            pair = tuple(sorted((pool[i1], pool[i2])))
            action = action_of(p,pair)
            if action is None:
                continue
            current[p] = (pair,action)
            enumerate_labels(i+1, tuple(x for x in remaining
                                         if x != i1 and x != i2))
        current.pop(p,None)

    enumerate_labels(0,unused)
    return tuple(result)


if __name__ == "__main__":
    import sys
    from game import deal, play
    from policy_conditioned_posterior import actual_shield, PolicyConditionedPosterior
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 431600058
    reference=actual_shield(6)
    hands=deal(6,Random(seed))
    _,full=play(hands,reference,Random(seed+10_000_000),
                trace=True,cards_per_turn=1)
    public=full[:3]
    rem=[list(h) for h in hands]
    for _,moves,_ in public:
        for p,v in moves: rem[p].remove(v)
    seat=int(sys.argv[2]) if len(sys.argv)>2 else 5
    own=tuple(rem[seat])
    exact=PolicyConditionedPosterior(6,reference,own,public,seat).scores()
    literal=literal_six_policy_scores(reference,own,public,seat)
    print("LITERAL_SIX",seed,seat,"posterior",exact,"literal",literal,
          "equal",exact==literal,flush=True)
    assert exact==literal
