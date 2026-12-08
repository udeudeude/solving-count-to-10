"""Standalone exhaustive physical check of third-last target mutex, FIVE/SIX.

No imports from the research strategy code: the checker independently
implements a simultaneous one-card election. All source choices are tested.
"""
from itertools import product


def check(players):
    cases = 0
    for owner in range(players):
        for first in range(players):
            for second in range(first, players):
                hands = [[2, 3, 4] for _ in range(players)]
                hands[first][0] = 9
                if first == second:
                    hands[first][1] = 9
                else:
                    hands[second][0] = 9
                for indices in product(range(3), repeat=players):
                    intended = [hands[i][ix] for i, ix in enumerate(indices)]
                    actual = []
                    for seat, chosen in enumerate(intended):
                        hand = hands[seat]
                        if seat == owner and 9 in hand:
                            chosen = 9
                        elif seat != owner and chosen == 9:
                            other = [rank for rank in hand if rank != 9]
                            if other:
                                chosen = min(other)
                        assert chosen in hand
                        actual.append(chosen)
                    expected = int(9 in hands[owner])
                    assert actual.count(9) == expected, (
                        players, owner, first, second, indices, actual, expected)
                    cases += 1
    return cases


if __name__ == "__main__":
    total = 0
    for n in (5, 6):
        c = check(n)
        print(f"H268_MUTEX_COMPLETE players={n} cases={c} failures=0")
        total += c
    print(f"H268_MUTEX_TOTAL cases={total} failures=0")
    # FOUR's unequal remaining hands defeat the stronger biconditional:
    # if a short nonowner holds only the two target copies, deferral is impossible.
    owner = [2, 3, 4]
    short_nonowner = [9, 9]
    assert 9 not in owner and not [x for x in short_nonowner if x != 9]
    print("H268_FOUR_EDGE owner-vacant, compulsory-short-double-target counterexample verified")
