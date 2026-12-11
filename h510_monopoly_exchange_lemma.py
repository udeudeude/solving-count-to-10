"""H510 exact temporal exchange dominance for fixed future simultaneous ranks.

Entire schedule is a mathematical offline object. It is NOT a live player
receiving opponents' hands. The proof needs only rank-unique masks.
"""
from itertools import product

def frontier(start, masks):
    target=start
    for unique in masks:
        while target in unique:
            target+=1
            if target>10:
                return target
    return target

def exchange(start, masks, late):
    """Move the only currently playable t from later row into initial row.

    At original first row the singleton t is absent; no OTHER seat can play
    t. All unique-present indicators of ranks >t stay unchanged when the
    monopolist swaps its initially obsolete card with a later t.
    """
    if not 1<=start<=8 or not 1<=late<len(masks):
        raise ValueError("invalid t or time")
    old=tuple(frozenset(m) for m in masks)
    if start in old[0] or any(start in old[i] for i in range(late)):
        raise ValueError("t must first appear in later row")
    if start not in old[late]:
        raise ValueError("later row must have singleton target")
    new=[set(s) for s in old]
    new[0].add(start)
    new[late].remove(start)
    return frontier(start,old),frontier(start,new)

def exhaustive_mask_proof(max_rounds=7):
    """All histories of higher-rank singleton masks in first 7 rounds.

    Exact boolean-mask enumeration, 2 ranks * R binary variables, all
    possible later target positions; no imposed original deck weights.
    """
    if not 2<=max_rounds<=7:raise ValueError("unsupported horizon")
    checked=strict=0
    for h in range(2,max_rounds+1):
        for bits in range(1<<(2*h)):
            masks=[]
            for i in range(h):
                row=set()
                if (bits>>(2*i))&1:row.add(9)
                if (bits>>(2*i+1))&1:row.add(10)
                masks.append(row)
            for late in range(1,h):
                old=[set(row) for row in masks]
                old[late].add(8)
                prior,changed=exchange(8,old,late)
                assert changed>=prior,(h,bits,late,prior,changed)
                checked+=1
                strict+=changed>prior
    return {"checked":checked,"strictly_more_progress":strict,
            "regressions":0,"max_rounds":max_rounds}

def source_original_terminal_witness():
    """Reuse independently constructed H509 legal FIVE residual as stress."""
    # Target8, seat0 owns the only 8 (other two were publicly spent).
    # One card per seat per row, two compulsory remaining rounds.
    base=(frozenset(),frozenset((8,)))
    changed=(frozenset((8,9,10)),frozenset())
    assert frontier(8,base)==9
    assert frontier(8,changed)==11
    return True

if __name__=="__main__":
    print("H510_EXACT_MASKS",exhaustive_mask_proof())
    print("H510_ORIGINAL_WITNESS",source_original_terminal_witness())
