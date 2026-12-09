"""Exact H326 filler comparison; rank-multiset null, not game probabilities.

A nonowner has exactly one still-needed current-target card and must choose a
different own card. Each other rank appears at most three times in the deck.
Independent combinations and integer-composition enumerators must agree.
"""
from itertools import combinations_with_replacement
from collections import Counter

def first_method(n):
    total, diff, witness = 0, 0, None
    for target in range(1, 11):
        others_allowed = [v for v in range(1, 11) if v != target]
        for others in combinations_with_replacement(others_allowed, n-1):
            counts = Counter(others)
            if max(counts.values()) > 3:
                continue
            obsolete = min(others, key=lambda v: (v>=target, -counts[v], v))
            duplicate = min(others, key=lambda v: (-counts[v], v>=target, v))
            total += 1
            if obsolete != duplicate:
                diff += 1
                if witness is None:
                    witness = (target, (target,) + others, obsolete, duplicate)
    return total, diff, witness

def independent_count_vectors(n):
    total, diff = 0, 0
    for target in range(1, 11):
        counts = [0] * 11
        def visit(rank, remaining):
            nonlocal total, diff
            if rank == 11:
                if remaining:
                    return
                total += 1
                best_old, best_dup = None, None
                old_key, dup_key = None, None
                for value in range(1, 11):
                    if not counts[value]:
                        continue
                    a = (int(value >= target), -counts[value], value)
                    b = (-counts[value], int(value >= target), value)
                    if old_key is None or a < old_key:
                        best_old, old_key = value, a
                    if dup_key is None or b < dup_key:
                        best_dup, dup_key = value, b
                assert best_old is not None and best_dup is not None
                diff += int(best_old != best_dup)
                return
            if rank == target:
                visit(rank+1, remaining)
            else:
                for qty in range(min(3, remaining)+1):
                    counts[rank] = qty
                    visit(rank+1, remaining-qty)
                counts[rank] = 0
        visit(1, n-1)
    return total, diff

EXPECTED = {
    3: (450, 0), 4: (1650, 120), 5: (4860, 750),
    6: (12060, 2472), 7: (25980, 5880)
}

def verify():
    for size, expected in EXPECTED.items():
        a = first_method(size)
        b = independent_count_vectors(size)
        assert a[:2] == b == expected, (size, a, b)
        print("H328_FILLER", size, a[0], a[1], a[2], flush=True)
    return EXPECTED

if __name__ == "__main__":
    verify()
