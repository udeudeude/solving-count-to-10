"""H449 deterministic publicly observable signal; no conditional-information gain.

This file makes the information-theoretic no-new-information theorem
executable for any legal attributed original-deck prefix.
"""
from collections import Counter


def reconstruct_public_surplus(prefix):
    """Independent of H444/H445 source and every hidden physical hand."""
    if not prefix:
        raise ValueError("a public prefix is required")
    target=prefix[-1][2]
    if not 1<=target<=10:
        raise ValueError("already finished")
    public=Counter()
    for before,moves,after in prefix:
        if not 1<=before<=10 or after<before or after>11:
            raise ValueError("invalid public target")
        for seat,rank in moves:
            if not 1<=rank<=10:
                raise ValueError("invalid visible card")
            public[rank]+=1
    if any(public[v]>3 for v in public):
        raise ValueError("more than three publicly shown rank copies")
    return sum(2-min(2,public[v]) for v in range(target,11))


def augmented_strategy_equivalent(hand,target,history,seat,rng,augmented_strategy):
    """Compute S from P, with no added input from anybody else's secret hand.

    This constructs the exact original-history equivalent of a strategy
    that accepts S as a separate parameter.
    """
    if history and history[-1][2]!=target:
        raise ValueError("current public target inconsistent with public rows")
    if not history:
        # Initial 30-card state: all ten ranks retain two surplus copies.
        signal=20
    else:
        signal=reconstruct_public_surplus(history)
    return augmented_strategy(hand,target,history,seat,rng,signal)
