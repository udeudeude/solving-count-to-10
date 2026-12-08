"""H253: zero-useful-expenditure self-preserving positive certificate.

Relative to H251 this adds positive pulses only where the target holder is
already going to spend an obsolete card. No card >= target is ever forced.
"""
from collections import Counter
from itertools import combinations_with_replacement

from h251_zero_cost_noisy import noisy_action


def safe_positive_action(own, target, baseline):
    """Own-hand/public-only action on first postopening turn with target >=3."""
    alternate = noisy_action(own, target, baseline)
    if 1 in own and target in own and baseline < target:
        return 1
    return alternate


def exact_private_census():
    """Synthetic UNWEIGHTED bounded residual private states only."""
    stats = Counter()
    for size in (4,5,6,7):
        for h in combinations_with_replacement(range(1,11),size):
            c=Counter(h)
            if c[1]>2 or c[2]>2 or max(c.values())>3:
                continue
            for t in range(3,11):
                for baseline in set(h):
                    previous=noisy_action(h,t,baseline)
                    newer=safe_positive_action(h,t,baseline)
                    assert newer in h
                    assert (baseline<t)==(newer<t), "useful rank changed"
                    assert (previous==1 and t not in h)==(newer==1 and t not in h)
                    assert not (previous==1 and t in h and newer!=1)
                    stats["triples"]+=1
                    stats["new_true_messages"]+=int(newer==1 and previous!=1)
                    stats["H251_true"]+=int(previous==1 and t in h)
                    stats["H253_true"]+=int(newer==1 and t in h)
                    stats["same_false_messages"]+=int(newer==1 and t not in h)
    return dict(sorted(stats.items()))


if __name__ == "__main__":
    import json
    print("H253_EXACT_PRIVATE "+json.dumps(exact_private_census(),sort_keys=True))
