"""H451 public exact renewal law for obsolete filler cards, FOUR/FIVE/SIX.

An exact conservation theorem on LEGAL original-deck public attributed rows.
No player policy observes unplayed opponents' cards. This module accepts
public prefixes only and can be checked against private physical hands
retrospectively in skeptical tests.
"""
from collections import Counter


def public_obsolete(prefix):
    """Count unplayed obsolete cards from complete public history only."""
    counts = Counter(v for _t, moves, _after in prefix for _seat,v in moves)
    target = prefix[-1][2] if prefix else 1
    if not 1 <= target <= 11 or any(
            counts[v] > 3 for v in range(1,11)):
        raise ValueError("invalid original public prefix")
    return sum(3-counts[v] for v in range(1,target))


def renewal_step(prefix, row, players):
    """Prove exactly next_bank = previous_bank - spent + harvested."""
    if players not in (4,5,6):
        raise ValueError("STANDARD only")
    old_target = prefix[-1][2] if prefix else 1
    before, moves, after = row
    if (before != old_target or not 1 <= before <= 10
            or not before <= after <= 11):
        raise ValueError("illegal target progression")
    if tuple(s for s,_ in moves) != tuple(range(players)):
        raise ValueError("incomplete or nonattributable simultaneous row")
    if any(not 1<=v<=10 for _s,v in moves):
        raise ValueError("illegal rank")
    old_counts = Counter(v for _t,old_moves,_a in prefix
                         for _s,v in old_moves)
    row_counts = Counter(v for _s,v in moves)
    counts = old_counts + row_counts
    if any(counts[v]>3 for v in range(1,11)):
        raise ValueError("physical rank multiplicity violated")
    unique = {v for v,c in row_counts.items() if c == 1}
    inferred = before
    while inferred in unique:
        inferred+=1
    if inferred != after:
        raise ValueError("fake progression: unique chain does not agree")
    previous_bank = public_obsolete(prefix)
    obsolete_spent = sum(v<before for _s,v in moves)
    harvested = sum(3-counts[v] for v in range(before,after))
    next_bank = public_obsolete(tuple(prefix)+(row,))
    if next_bank != previous_bank-obsolete_spent+harvested:
        raise AssertionError("obsolete renewal identity failure")
    if harvested > 2*(after-before):
        raise AssertionError("unique counting chain cannot harvest >2 per rank")
    return dict(before=before,after=after,
                previous=previous_bank,spent=obsolete_spent,
                harvested=harvested,next=next_bank,
                progressed=after-before)


def audit_history(history, players):
    """Recheck every original physical public row's exact renewal identity."""
    if players not in (4,5,6):
        raise ValueError("STANDARD only")
    rows=[]
    for i,row in enumerate(history):
        rows.append(renewal_step(history[:i],row,players))
    if len(history) > {4:7,5:6,6:5}[players]:
        raise ValueError("extra original-deck STANDARD round")
    return tuple(rows)
