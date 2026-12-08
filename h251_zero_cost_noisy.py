"""H251: resource-neutral NOISY early certificate, FOUR/FIVE/SIX STANDARD.

Acting policy sees its own hand, current public target and privately derived
incumbent action only; no other seat's hidden hand. Unlike H250's fully
authenticated passive channel, H251 tolerates a restricted ambiguous 1.
"""
from collections import Counter
from itertools import combinations_with_replacement


def noisy_action(own, target, baseline):
    """Use a spare OBSOLETE card to suppress false 1 if one is available.

    Public rank 1 implies (own contains target) OR (own has no rank 2..target-1)
    when it is actually played from this preagreed policy. The second disjunct
    is a resource-scarcity certificate, not possession of target.
    """
    if target < 3 or not own or baseline not in own:
        raise ValueError("invalid public target or private action")
    if baseline != 1 or target in own:
        return baseline
    alternatives = sorted(v for v in set(own) if 1 < v < target)
    return alternatives[0] if alternatives else 1


def independent_private_census():
    """Exhaustive UNWEIGHTED bounded hands; no original-deal posterior claims."""
    stats = Counter()
    for size in (4, 5, 6, 7):
        for own in combinations_with_replacement(range(1, 11), size):
            c = Counter(own)
            if c[1] > 2 or c[2] > 2 or max(c.values()) > 3 or 1 not in own:
                continue
            for target in range(3, 11):
                if target in own:
                    continue
                stats["ineligible_baseline_one"] += 1
                a = noisy_action(own, target, 1)
                assert a in own and a < target
                if a == 1:
                    stats["ambiguous_one_no_spare"] += 1
                    assert not any(1 < v < target for v in own)
                else:
                    stats["safe_obsolete_suppression"] += 1
                    assert 1 < a < target
    assert (stats["ineligible_baseline_one"] ==
            stats["ambiguous_one_no_spare"] + stats["safe_obsolete_suppression"])
    return dict(sorted(stats.items()))


if __name__ == "__main__":
    import json
    print("H251_BOUNDED_EXACT "+json.dumps(independent_private_census(),sort_keys=True))
