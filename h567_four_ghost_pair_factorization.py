"""H567 FOUR STANDARD: universal 7-row adjacent-pair-separated schedule.

Every original 8/8/7/7 physical deal, with ONE unused card in each long
seat, admits seven complete four-player rows. Every row uses four DIFFERENT
adjacent-rank pairs of (1,2), (3,4), (5,6), (7,8), (9,10). Proof inserts a
ghost fifth seat and takes perfect matchings of a 7-regular bipartite
multigraph. This is an OFFLINE full-hand existence proof, not a legal
private-hand strategy or a universal four-player victory theorem.
"""
from collections import Counter
from random import Random


def pair_separated_rows(hands, unused=None):
    if len(hands) != 4 or list(map(len, hands)) != [8, 8, 7, 7]:
        raise ValueError("FOUR STANDARD has 8/8/7/7 and seven rows")
    if Counter(x for hand in hands for x in hand) != Counter(
            {rank: 3 for rank in range(1, 11)}):
        raise ValueError("must be original 30-card physical deck")
    if unused is None:
        unused = (max(hands[0]), max(hands[1]))
    remaining = [Counter(hand) for hand in hands]
    for seat, rank in enumerate(unused):
        if remaining[seat][rank] <= 0:
            raise ValueError("unused must be one actual card per long seat")
        remaining[seat][rank] -= 1
    assert [sum(counts.values()) for counts in remaining] == [7]*4

    real_degrees = [[remaining[seat][2*g+1] +
                     remaining[seat][2*g+2]
                     for g in range(5)] for seat in range(4)]
    deficits = [7 - sum(real_degrees[seat][g] for seat in range(4))
                for g in range(5)]
    assert all(1 <= count <= 3 for count in deficits)
    assert sum(deficits) == 7
    # The fifth seat plays seven fictitious cards, each tagged with the
    # missing group. Its rows are ignored in the actual four-player game.
    edges = [counts[:] for counts in real_degrees] + [deficits[:]]
    result, missing = [], []
    for _ in range(7):
        owner_of_group = [-1]*5

        def augment(seat, seen):
            for g in range(5):
                if g in seen or edges[seat][g] == 0:
                    continue
                seen.add(g)
                other = owner_of_group[g]
                if other < 0 or augment(other, seen):
                    owner_of_group[g] = seat
                    return True
            return False

        for seat in range(5):
            if not augment(seat, set()):
                raise AssertionError("7-regular bipartite graph must match")
        chosen = [None]*4
        for g, seat in enumerate(owner_of_group):
            assert edges[seat][g] > 0
            edges[seat][g] -= 1
            if seat == 4:
                missing.append(g)
            else:
                lower, upper = 2*g+1, 2*g+2
                rank = lower if remaining[seat][lower] else upper
                assert remaining[seat][rank] > 0
                remaining[seat][rank] -= 1
                chosen[seat] = rank
        assert None not in chosen
        assert len({(rank-1)//2 for rank in chosen}) == 4
        result.append(tuple(chosen))
    assert all(not +hand for hand in remaining)
    assert all(not any(degrees) for degrees in edges)
    assert len(missing) == 7
    return tuple(result), tuple(unused), tuple(missing)


def best_row_order(rows):
    if len(rows) != 7 or any(len(row) != 4 or
                             len({(rank-1)//2 for rank in row}) != 4
                             for row in rows):
        raise ValueError("seven distinct-pair four-seat rows required")
    best = [-1]*128
    parent = [None]*128
    best[0] = 1
    for mask in range(128):
        if best[mask] < 0:
            continue
        for i, row in enumerate(rows):
            if mask & (1 << i):
                continue
            target = best[mask]
            present = set(row)
            while target <= 10 and target in present:
                target += 1
            newmask = mask | (1 << i)
            if target > best[newmask]:
                best[newmask] = target
                parent[newmask] = (mask, i)
    order = []
    mask = 127
    while mask:
        previous, index = parent[mask]
        order.append(index)
        mask = previous
    order.reverse()
    return best[127], tuple(rows[i] for i in order)


def original_deal(seed):
    deck = [rank for rank in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(deck)
    return [deck[i::4] for i in range(4)]


TWO_SEAM_HUDDLE = [
    [2,2,2,3,3,3,1,4],
    [6,6,6,7,7,7,5,8],
    [1,1,4,4,5,8,9],
    [5,8,9,9,10,10,10],
]
TWO_SEAM_RAINBOW_WIN = [
    [2,8,1,9],
    [3,6,4,5],
    [2,7,5,9],
    [3,7,4,8],
    [2,6,1,10],
    [3,7,8,10],
    [1,6,9,10],
]


def sample_original(games=10000, start=20601250000):
    results = {"games": games, "wins_after_fixed_row_reorder": 0}
    for i in range(games):
        hands = original_deal(start+i)
        rows, unused, ghost = pair_separated_rows(hands)
        target, _ = best_row_order(rows)
        results["wins_after_fixed_row_reorder"] += target == 11
    return results


if __name__ == "__main__":
    import json
    print("H567_FOUR_GHOST", json.dumps(sample_original(), sort_keys=True))
