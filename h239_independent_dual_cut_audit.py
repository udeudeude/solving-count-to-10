"""Standalone H239 two-final-turn physical-cut auditor (NO champion imports).

This intentionally does NOT construct reachable prior rounds, and must NEVER
be read as real-game victory rates. It checks the local mathematical
dominance for every other-seat penultimate choice in random ORIGINAL deck
partitions and records strict cut-level potential rescues.
"""
import argparse
from collections import Counter
from itertools import product
from random import Random

SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}


def advance(target, values):
    counts = Counter(values)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def final_two_outcome(target, residual, selected):
    nxt = advance(target, selected)
    if nxt > 10:
        return True
    final = []
    for hand, card in zip(residual, selected):
        rest = list(hand)
        if card not in rest:
            raise AssertionError("unowned penultimate action")
        rest.remove(card)
        if rest:
            if len(rest) != 1:
                raise AssertionError("not a final compulsory card")
            final.append(rest[0])
    return advance(nxt, final) > 10


def audit(players, deals=12000):
    if players not in SIZES or deals < 1:
        raise ValueError("FOUR/FIVE/SIX only, positive number of original deals")
    rng = Random(23900000 + players)
    qualified = choices_checked = rescues = regressions = 0
    first = None
    for deal_number in range(deals):
        deck = [value for value in range(1, 11) for _ in range(3)]
        rng.shuffle(deck)
        original = [deck[i::players] for i in range(players)]
        rounds_before = max(SIZES[players]) - 2
        residual = tuple(tuple(hand[rounds_before:]) for hand in original)
        expected = ((2, 2, 1, 1) if players == 4 else (2,) * players)
        if tuple(map(len, residual)) != expected:
            raise AssertionError("incorrect unequal STANDARD hand schedule")
        surviving = Counter(v for hand in residual for v in hand)
        for actor, hand in enumerate(residual):
            if len(hand) != 2 or len(set(hand)) != 2:
                continue
            target, future = sorted(hand)
            # Publicly certified: two prior physical copies of EACH have been
            # played. All remaining target/future copies are privately owned.
            if surviving[target] != 1 or surviving[future] != 1:
                continue
            qualified += 1
            possibilities = [
                (future,) if seat == actor else tuple(sorted(set(other)))
                for seat, other in enumerate(residual)
            ]
            for before in product(*possibilities):
                after = list(before)
                after[actor] = target
                old_won = final_two_outcome(target, residual, before)
                new_won = final_two_outcome(target, residual, after)
                if old_won and not new_won:
                    regressions += 1
                if new_won and not old_won:
                    rescues += 1
                    if first is None:
                        first = dict(
                            deal_index=deal_number, actor=actor, target=target,
                            future=future, residual=residual,
                            old=before, new=tuple(after))
                choices_checked += 1
    if regressions:
        raise AssertionError(("pointwise dual-last-copy theorem refuted",
                              players, regressions))
    print("H239_INDEPENDENT_CUT", players,
          "original_physical_partitions", deals,
          "qualified_cut_states", qualified,
          "other_seat_choice_cases", choices_checked,
          "strict_cut_choice_rescues", rescues,
          "regressions", regressions,
          "first_synthetic_witness", first, flush=True)
    return qualified, choices_checked, rescues, regressions


def negative_control():
    # Old reference wins; early target swap loses if high-card last-copy
    # certificate is NOT true. This detects vacuous/totally lax auditors.
    hands = ((9, 10), (1, 10), (2,), (3,))
    old = final_two_outcome(9, hands, (10, 1, 2, 3))
    new = final_two_outcome(9, hands, (9, 1, 2, 3))
    if (old, new) != (True, False):
        raise AssertionError("unsafe target swap should have a regression")
    print("H239_NEGATIVE_CONTROL unsafe high-card switch regressions=1")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--deals", type=int, default=12000)
    args = p.parse_args()
    negative_control()
    for n in (4, 5, 6):
        audit(n, args.deals)
