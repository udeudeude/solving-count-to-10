"""Independent Boolean cut-satisfiability formulation of terminal victory.

This is a research AUDITOR, never a playable policy: it receives all
remaining private pairs, which an actual player does not know.
"""
from collections import Counter
from itertools import product


def cut_witnesses(residual, target, bits):
    """All public-number split points at which a terminal profile wins.

    For a split c, the first simultaneous round must have exactly one
    copy of each integer target..c-1; the final round must have exactly
    one copy of each c..10. Other cards may collide or be obsolete.
    """
    players=len(residual)
    if players not in (5,6) or any(len(h)!=2 for h in residual):
        raise ValueError("FIVE/SIX STANDARD residual physical pairs required")
    if not 1<=target<=10 or len(bits)!=players or any(b not in (0,1) for b in bits):
        raise ValueError("invalid terminal target or binary action vector")
    a=Counter(residual[p][bits[p]] for p in range(players))
    b=Counter(residual[p][1-bits[p]] for p in range(players))
    return tuple(c for c in range(target,12)
                 if all(a[v]==1 for v in range(target,c))
                 and all(b[v]==1 for v in range(c,11)))


def satisfiable_profiles(residual,target):
    """Winning profiles, computed without calling advance() or play()."""
    players=len(residual)
    if players not in (5,6):
        raise ValueError("five/six only")
    good={}
    for bits in product((0,1),repeat=players):
        cuts=cut_witnesses(residual,target,bits)
        if cuts:
            good[bits]=cuts
    return good
