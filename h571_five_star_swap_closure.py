"""H571: arbitrary safe star-of-rows exchanges from FIVE pure-monopoly deals.

Full-information mathematical witness, NOT a legal private-information policy.
The center swaps 2, 3 or 4 *different physical cards* with distinct leaves,
at most two copies of each of its original two ranks. Each leaf swaps ONE
chosen card. Exchanges occur on different simultaneous rounds. A single
old rank never collides with another seat in the original pure-monopoly deal.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial
from random import Random
import json


def matchings(values=tuple(range(1, 11))):
    if not values:
        yield ()
    else:
        first = values[0]
        for j in range(1, len(values)):
            for remainder in matchings(values[1:j] + values[j + 1:]):
                yield ((first, values[j]),) + remainder


def cuts_for(pairs):
    cuts = []
    for end, start in sorted((b - 1, a) for a, b in pairs):
        if not any(start <= c <= end for c in cuts):
            cuts.append(end)
    cuts += [v for v in range(1, 10) if v not in cuts][:5 - len(cuts)]
    assert len(cuts) == 5
    return sorted(cuts)


def star_schedule(pairs, center, leaves, center_choices, leaf_choices):
    """Return exact physical winning rows and hands after a star exchange.

    Leaves are distinct seats other than center, with k between 2 and 4.
    Row j exchanges center_choices[j] with leaf_choices[j] at leaf j.
    Choice sequences describe original, before-exchange numerical ranks.
    No card or hand of a different player is used by a live policy; all five
    hands are deliberately visible to this retrospective offline oracle.
    """
    pairs = tuple(tuple(x) for x in pairs)
    k = len(leaves)
    assert 2 <= k <= 4
    assert len(pairs) == 5 and len(center_choices) == len(leaf_choices) == k
    assert len(set(leaves)) == k and center not in leaves
    assert all(0 <= seat < 5 for seat in (center,) + tuple(leaves))
    assert set(v for pair in pairs for v in pair) == set(range(1, 11))
    center_stock = Counter(center_choices)
    assert all(center_stock[v] <= 2 for v in pairs[center])
    assert all(x in pairs[center] for x in center_choices)
    assert all(y in pairs[leaf] for y, leaf in zip(leaf_choices, leaves))

    cuts = cuts_for(pairs)
    when = {v: sum(c < v for c in cuts) for v in range(1, 11)}
    # A counting obligation at t(other rank) must not be overridden by a
    # different numerical rank in either exchange participant.
    available = []
    for leaf, x, y in zip(leaves, center_choices, leaf_choices):
        other_x = next(v for v in pairs[center] if v != x)
        other_y = next(v for v in pairs[leaf] if v != y)
        allowed = tuple(t for t in range(6)
                        if t != when[other_x] and t != when[other_y])
        assert len(allowed) >= 4
        available.append(allowed)
    # Distinct representatives exist because at most 4 sets each have >=4
    # elements, but implement an independent explicit matching to find them.
    ordered = sorted(range(k), key=lambda i: (len(available[i]), i))
    chosen_rows = [-1] * k

    def assign(j, used):
        if j == k:
            return True
        i = ordered[j]
        for t in available[i]:
            if t not in used:
                chosen_rows[i] = t
                if assign(j + 1, used | {t}):
                    return True
        chosen_rows[i] = -1
        return False

    assert assign(0, set())
    assert len(set(chosen_rows)) == k

    before_hands = [Counter({a: 3, b: 3}) for a, b in pairs]
    base = [[None] * 5 for _ in range(6)]
    for s, (a, b) in enumerate(pairs):
        assert when[a] != when[b]
        base[when[a]][s] = a
        base[when[b]][s] = b
    for leaf, x, y, t in zip(leaves, center_choices, leaf_choices, chosen_rows):
        assert base[t][center] in (None, x)
        assert base[t][leaf] in (None, y)
        base[t][center] = x
        base[t][leaf] = y
    for s, pair in enumerate(pairs):
        left = before_hands[s].copy()
        for t in range(6):
            v = base[t][s]
            if v is not None:
                left[v] -= 1
                assert left[v] >= 0
        for t in range(6):
            if base[t][s] is None:
                v = next(v for v in pair if left[v])
                base[t][s] = v
                left[v] -= 1
        assert not +left
    assert all(len(set(row)) == 5 for row in base)

    after_hands = [h.copy() for h in before_hands]
    after_rows = [row.copy() for row in base]
    for leaf, x, y, t in zip(leaves, center_choices, leaf_choices, chosen_rows):
        assert after_rows[t][center] == x and after_rows[t][leaf] == y
        after_hands[center][x] -= 1
        after_hands[leaf][x] += 1
        after_hands[leaf][y] -= 1
        after_hands[center][y] += 1
        after_rows[t][center] = y
        after_rows[t][leaf] = x
    assert all(Counter(a) == Counter(b) for a, b in zip(base, after_rows))
    assert all(len(set(row)) == 5 for row in after_rows)

    left = [h.copy() for h in after_hands]
    target = 1
    for row in after_rows:
        for s, v in enumerate(row):
            assert left[s][v] > 0
            left[s][v] -= 1
        while target <= 10 and row.count(target) == 1:
            target += 1
    assert target == 11
    assert all(not +h for h in left)
    return {
        'hands': tuple(tuple(sorted(h.elements())) for h in after_hands),
        'rows': tuple(tuple(row) for row in after_rows),
        'exchange_rows': tuple(chosen_rows),
        'center': center,
        'leaves': tuple(leaves),
        'cuts': tuple(cuts),
    }


def count_new_classes():
    """Count disjoint rank-ownership matrices, then distinguished-copy deals.

    k=2: center gives two copies of one rank, or one of each;
    k=3: center gives two of one rank and one of the other;
    k=4: center gives two of each. Other patterns excluded by theorem.
    Center's resulting hand identifies its structural class uniquely;
    its rank-copy distribution and each leaf's 3/2/1 profile reconstruct
    the original parent and all swaps uniquely. Distinct physical copies
    of each split rank are counted via multinomial coefficients.
    """
    pure_parents = 945 * factorial(5)
    # Each: k, center rank-type assignment to distinct labeled leaves,
    # rank-hand matrices, and physical-copy multiplicity per matrix.
    types = {
        'two_same': (2, 2 * comb(4, 2), 6 * 3**2),
        'two_distinct': (2, 2 * comb(4, 2), 3**4),
        'three_two_one': (3, 2 * comb(4, 3) * 3, 6 * 3 * 3**3),
        'four_two_two': (4, comb(4, 4) * 6, 6**2 * 3**4),
    }
    classes = {}
    total_new = 0
    for name, (k, assignment_count, physical_multiplier) in types.items():
        matrices = pure_parents * 5 * assignment_count * 2**k
        physical = matrices * physical_multiplier
        classes[name] = {
            'exchanges': k, 'rank_hand_matrices': matrices,
            'physical_copy_multiplicity_per_matrix': physical_multiplier,
            'distinct_physical_deals': physical,
        }
        total_new += physical
    assert [classes[name]['distinct_physical_deals'] for name in types] == [
        1469664000, 2204496000, 52907904000, 158723712000]
    assert total_new == 215305776000
    # The H570 class has 0 moved-center stars or only one selected per seat:
    # every final seat is (3,3) or (3,2,1). All H571 centers have a
    # different multiplicity pattern, so the families are disjoint.
    h570 = 45943443000
    total = total_new + h570
    all_physical = factorial(30) // factorial(6)**5
    probability = Fraction(total, all_physical)
    assert probability == Fraction(209435, 1098985223336)
    return {
        'study': 'H571', 'new_star_swapped_winnable_deals': total_new,
        'previous_h570_winnable_deals': h570,
        'disjoint_proved_union_physical_deals': total,
        'total_original_five_player_physical_deals': all_physical,
        'exact_union_probability': str(probability),
        'reciprocal_probability_approximately': float(1 / probability),
        'classes': classes,
        'offline_full_information_only': True,
        'four_and_general_five_universality_unproved': True,
    }


def run_skeptical_development():
    """Many original physical certificate shapes, fresh deterministic choices.

    All 945 pure-monopoly matching structures, 5 centers, 4 exchange shapes.
    Each exercises whole-game five-seat six-round replay and independent
    per-deal stock / multiset assertions in star_schedule().
    """
    rng = Random(20571122016)
    cases = 0
    for pairs in matchings():
        for center in range(5):
            other = [s for s in range(5) if s != center]
            rng.shuffle(other)
            for profile, leaves in (
                ((2, 0), other[:2]),
                ((1, 1), other[:2]),
                ((2, 1), other[:3]),
                ((2, 2), other[:4]),
            ):
                a, b = pairs[center]
                xs = [a] * profile[0] + [b] * profile[1]
                rng.shuffle(xs)
                ys = [rng.choice(pairs[leaf]) for leaf in leaves]
                star_schedule(pairs, center, leaves, xs, ys)
                cases += 1
    assert cases == 945 * 5 * 4
    return {'physical_winning_certificates': cases, **count_new_classes()}


if __name__ == '__main__':
    print('H571_COMPLETE ' + json.dumps(run_skeptical_development(),
                                        sort_keys=True))
