"""H95: exact anonymous two-round cut theorem and ownership-gap atlas.

PLAYABLE policies never use this code. The observer alone reconstructs
physical residual hands. At any fixed final-two-round prefix, a public-only
capacity relaxation ignores which player owns each remaining physical card.
In FIVE/SIX it is feasible iff every still-needed number survives. FOUR's
asymmetric 4+2 schedule has four exceptional public-inventory states.
"""
from collections import Counter
from itertools import product
from random import Random
import argparse

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard, pre_h97_four

CUT_ROUNDS = {4: 6, 5: 4, 6: 3}
CAPACITIES = {4: (4, 2), 5: (5, 5), 6: (6, 6)}


def advance(target, played):
    counts = Counter(played)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def cut_possible(target, residual_counts, first_slots, last_slots):
    """Exact ANONYMOUS existence oracle, O(10), no card ownership considered.

    Enumerate cut j: count first j needed values in the first round and
    all later values in the final round. Surplus copies are pushed into
    the opposite round; obsolete copies freely fill remaining slots.
    """
    c = tuple(residual_counts)
    if len(c) != 10 or any(not isinstance(v, int) or not 0 <= v <= 3 for v in c):
        raise ValueError("physical multiplicities must be 0..3 for numbers 1..10")
    if sum(c) != first_slots + last_slots:
        raise ValueError("terminal deck and active seat capacities disagree")
    if target > 10:
        return True
    if not 1 <= target <= 10:
        raise ValueError("invalid current target")
    needed = c[target-1:]
    if 0 in needed:
        return False
    count_needed = sum(needed)
    first_min = count_needed - last_slots
    first_max = first_slots
    first_required = sum(v-1 for v in needed)
    if first_min <= first_required <= first_max:
        return True
    for multiplicity in needed:
        first_required += 2 - multiplicity
        if first_min <= first_required <= first_max:
            return True
    return False


def full_information_possible(residual, target):
    """External physical oracle for active seats, including 4's short hands."""
    options = [range(len(hand)) for hand in residual]
    for indices in product(*options):
        first = [residual[p][j] for p, j in enumerate(indices)]
        t = advance(target, first)
        if t > 10:
            return True
        final = [value for p, hand in enumerate(residual)
                 for j, value in enumerate(hand) if j != indices[p]]
        if advance(t, final) > 10:
            return True
    return False


def state_from_prefix(initial, prefix):
    remaining = [list(hand) for hand in initial]
    target = 1
    for before, moves, after in prefix:
        if before != target:
            raise AssertionError("prefix counting target inconsistent")
        for seat, value in moves:
            if value not in remaining[seat]:
                raise AssertionError("source trace played absent physical card")
            remaining[seat].remove(value)
        target = advance(target, [value for _seat, value in moves])
        if target != after:
            raise AssertionError("independent counting replay disagrees")
    return tuple(tuple(hand) for hand in remaining), target


def first_public_death(prefix):
    seen = Counter()
    for round_index, (_before, moves, after) in enumerate(prefix):
        seen.update(value for _p, value in moves)
        if after <= 10:
            dead = tuple(v for v in range(after, 11) if seen[v] == 3)
            if dead:
                return round_index+1, after, dead[0]
    return None


def cohort(players, start, n, audit=32):
    if players not in CUT_ROUNDS or n < 2:
        raise ValueError("4,5,6 STANDARD, at least two physical deals")
    base = pre_h97_four() if players==4 else champion_standard(players)
    cutoff = CUT_ROUNDS[players]
    capacities = CAPACITIES[players]
    cats = Counter()
    by_death_round = Counter()
    by_target = Counter()
    first = {}
    for k in range(n):
        seed = start+k
        hands = deal(players, Random(seed))
        won, hist = play(hands, base, Random(seed+10_000_000),
                         trace=True, cards_per_turn=1)
        if k < audit:
            assert (independent_replay(hands, hist) > 10) == won
            for r, (_t, moves, _a) in enumerate(hist):
                active = tuple(seat for seat, hand in enumerate(hands)
                               if len(hand)>r)
                assert tuple(seat for seat,_v in moves) == active
        cats["deals"] += 1
        cats["champion_win"] += int(won)
        if len(hist) <= cutoff:
            assert won
            cats["early_win"] += 1
            continue
        residual, target = state_from_prefix(hands, hist[:cutoff])
        assert tuple(len(h) for h in residual) == (
            (2, 2, 1, 1) if players==4 else (2,)*players)
        inventory = Counter(v for hand in residual for v in hand)
        remaining = tuple(inventory[v] for v in range(1, 11))
        anonymous = cut_possible(target, remaining, *capacities)
        oracle = full_information_possible(residual, target)
        if oracle and not anonymous:
            raise AssertionError(("public oracle excluded physical winner", players, seed))
        if won and not oracle:
            raise AssertionError(("original strategy exceeded physical oracle", players, seed))
        death = first_public_death(hist[:cutoff])
        if death is not None:
            assert not anonymous and not oracle and not won, (
                "physically impossible to win after losing a required number",seed)
            category = "public_exhaustion"
            by_death_round[death[0]] += 1
            by_target[(death[1],death[2])] += 1
        elif not anonymous:
            assert not oracle and not won
            category = "public_capacity"
        elif not oracle:
            assert not won
            category = "private_ownership"
        elif not won:
            category = "coordination_missed"
        else:
            category = "champion_terminal_win"
        cats[category] += 1
        cats["physical_possible"] += oracle
        cats["anonymous_possible"] += anonymous
        first.setdefault(category, seed)
        # Independent subset enumeration is reserved for initial audit deals.
        if k < audit:
            from itertools import combinations
            cards = tuple(v for hand in residual for v in hand)
            brutal = False
            for group in combinations(range(len(cards)),capacities[0]):
                first_cards = [cards[j] for j in group]
                remain_indices = set(range(len(cards))) - set(group)
                later_cards = [cards[j] for j in remain_indices]
                t = advance(target, first_cards)
                if t > 10 or advance(t, later_cards) > 10:
                    brutal = True
                    break
            assert brutal == anonymous, ("independent anonymous oracle",seed)
    assert cats["deals"] == cats["early_win"] + sum(
        cats[k] for k in ("public_exhaustion","public_capacity",
                          "private_ownership","coordination_missed",
                          "champion_terminal_win"))
    assert cats["champion_win"] == (
        cats["early_win"] + cats["champion_terminal_win"])
    print("CUT_BALANCE_STANDARD", players,start,n,
          "categories",dict(cats),
          "fatal_public_round",dict(sorted(by_death_round.items())),
          "fatal_target",dict(sorted((str(k),v) for k,v in by_target.items())),
          "first_witnesses",first, flush=True)
    return cats


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--audit",type=int,default=32)
    a=parser.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
