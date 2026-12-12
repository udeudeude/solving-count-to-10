"""H565: exact chronological Hall lower-bound oracle for original 4/5/6 STANDARD.

A winning row counts a *consecutive* block of still-needed ranks. Those
different ranks must have distinct physical owners. Compute the smallest
number of ordered blocks covering 1..10 where every block has an injective
assignment to seats holding each rank. This is a provable LOWER BOUND on
full-game rounds, NOT a complete winning scheduler: it ignores timing of
unselected cards, duplicate fallback, and per-seat resource depletion.

If this lower bound ever exceeds the STANDARD available rounds, the actual
original physical deal is mathematically IMPOSSIBLE even with open hands.
"""
from collections import Counter
from random import Random
from game import deal

START = {4: 20417900000, 5: 20418000000, 6: 20418100000}
GAMES = 30000


def seat_support(hands):
    n = len(hands)
    if n not in (4, 5, 6):
        raise ValueError("original STANDARD 4/5/6 only")
    lengths = (8, 8, 7, 7) if n == 4 else (30 // n,) * n
    assert tuple(map(len, hands)) == lengths
    assert Counter(v for hand in hands for v in hand) == Counter(
        {v: 3 for v in range(1, 11)})
    return tuple(sum(1 << s for s, hand in enumerate(hands) if r in hand)
                 for r in range(1, 11))


def minimum_hall_rounds(hands):
    n = len(hands)
    supports = seat_support(hands)
    # dp[j] is min number of individually Hall-matchable contiguous counting
    # blocks covering ranks 1,...,j, regardless of filler-resource conflict.
    dp = [11] * 11
    dp[0] = 0
    predecessor = [None] * 11
    for i in range(10):
        if dp[i] == 11:
            continue
        occupancies = {0}
        for j in range(i, min(10, i + n)):
            owners = supports[j]
            advanced = set()
            for used in occupancies:
                free = owners & ~used
                while free:
                    seat_bit = free & -free
                    advanced.add(used | seat_bit)
                    free -= seat_bit
            if not advanced:
                # Adding more required ranks cannot restore an injection.
                break
            occupancies = advanced
            if dp[i] + 1 < dp[j + 1]:
                dp[j + 1] = dp[i] + 1
                predecessor[j + 1] = i
    assert dp[10] <= 10
    blocks = []
    j = 10
    while j:
        i = predecessor[j]
        assert i is not None
        blocks.append((i + 1, j))
        j = i
    blocks.reverse()
    need = 7 if n == 4 else 30 // n
    return {"players": n, "hall_lower_bound": dp[10],
            "legal_full_rounds": need, "impossible_certificate": dp[10] > need,
            "one_minimal_block_partition": tuple(blocks)}


def study(n, games=GAMES):
    if n not in START or not 1 <= games <= GAMES:
        raise ValueError("frozen original 4/5/6 development seeds")
    import json
    counts = Counter()
    maximum = 0
    example = None
    for i in range(games):
        seed = START[n] + i
        hands = deal(n, Random(seed))
        result = minimum_hall_rounds(hands)
        k = result["hall_lower_bound"]
        counts[k] += 1
        if k > maximum:
            maximum, example = k, {
                "seed": seed, "hands": hands, "result": result}
        if result["impossible_certificate"]:
            print("H565_IMPOSSIBLE " + json.dumps(example, sort_keys=True),
                  flush=True)
            break
    output = {"study": "H565", "players": n, "games_checked": sum(counts.values()),
              "start": START[n], "hall_rounds_distribution": dict(sorted(counts.items())),
              "maximum_seen": maximum, "maximal_example": example,
              "new_proven_impossible_deal": maximum > (7 if n == 4 else 30 // n),
              "NOTE": "A below-horizon Hall bound does NOT prove winnability",
              "original_30_card_deals": True, "no_championship_holdouts": True}
    print("H565_COMPLETE " + json.dumps(output, sort_keys=True), flush=True)
    return output


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    parser.add_argument("--games", type=int, default=GAMES)
    args = parser.parse_args()
    study(args.players, args.games)
