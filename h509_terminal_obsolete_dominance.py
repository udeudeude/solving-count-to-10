"""H509 exact final-selectable obsolete-claim theorem, FIVE/SIX STANDARD.

Independent scalar simultaneous rank scorer; no original champion or game
imports. Distinguishes pointwise no-regression if the monopoly holder's
replaced card is obsolete from regressive FUTURE-card substitutions (H507).
Constructive new FIVE/SIX original physical DEALS show strict possible rescue.
"""
from collections import Counter
from itertools import product


def count(start, row):
    copies=Counter(row)
    while start<=10 and copies[start]==1:
        start+=1
    return start


def terminal_choice(target, first, compulsory):
    intermediate=count(target,first)
    return (intermediate>10 or count(intermediate,compulsory)>10,
            intermediate, count(intermediate,compulsory)
            if intermediate<=10 else intermediate)


PREFIX={
    5: ((6,10,1,4,7), (1,4,3,2,8), (9,5,6,3,8),
        (7,10,5,9,2)),
    6: ((10,1,3,6,2,7), (5,9,6,8,8,4),
        (3,4,7,10,5,9)),
}
RESIDUAL={
    5: ((1,8),(9,2),(10,3),(4,5),(6,7)),
    6: ((1,8),(9,2),(10,3),(4,5),(6,7),(1,2)),
}
BASE_FIRST={
    5: (1,9,10,4,6),
    6: (1,9,10,4,6,1),
}
BETTER_FIRST={
    5: (8,9,10,4,6),
    6: (8,9,10,4,6,1),
}
BASE_FINAL={
    5: (8,2,3,5,7),
    6: (8,2,3,5,7,2),
}


def original_strict_rescue_witness(players):
    if players not in (5,6):
        raise ValueError("FIVE/SIX only")
    prefix=PREFIX[players]
    residual=RESIDUAL[players]
    all_cards=[r for row in prefix for r in row]
    all_cards.extend(r for hand in residual for r in hand)
    assert len(all_cards)==30
    assert Counter(all_cards)==Counter({r:3 for r in range(1,11)})
    assert all(len(prefix)+len(h)==30//players for h in residual)
    target=1
    trace=[]
    for row in prefix:
        new=count(target,row)
        trace.append((target,new))
        target=new
    assert target==8
    before=BASE_FIRST[players]
    after=BETTER_FIRST[players]
    final=BASE_FINAL[players]
    assert all(tuple(sorted((before[i],final[i])))==
               tuple(sorted(residual[i])) for i in range(players))
    assert after[0]==8 and before[0]==1
    baseline=terminal_choice(target,before,final)
    changed=count(target,after)
    assert baseline==(False,8,9)
    assert changed==11
    return {"players":players,"prefix_targets":tuple(trace),
            "full_original_deck":True,
            "baseline_win":baseline[0],
            "obsolete_claim_win":changed>10}


def exhaustive_obsolete_no_regression(players):
    """Enumerate all bounded-rank paired residual hands in a rich small class.

    Target8, actor alone holds 8 with other card1. Other seats privately own
    two ranks drawn from (1,7,9,10); any true original-deck-multiplicity
    violation is rejected before scoring. Proven theorem is general, not
    dependent on this restricted enumeration.
    """
    if players not in (5,6):raise ValueError("FIVE/SIX")
    allowed=(1,7,9,10)
    checked=control_wins=rescue=regression=0
    for others in product(product(allowed,repeat=2),repeat=players-1):
        physical=Counter((1,8)+tuple(x for pair in others for x in pair))
        if any(v>3 for v in physical.values()):
            continue
        first=(1,)+tuple(pair[0] for pair in others)
        last=(8,)+tuple(pair[1] for pair in others)
        changed_first=(8,)+first[1:]
        changed_last=(1,)+last[1:]
        baseline=terminal_choice(8,first,last)[0]
        treatment=terminal_choice(8,changed_first,changed_last)[0]
        checked+=1
        control_wins+=baseline
        rescue+=treatment and not baseline
        regression+=baseline and not treatment
        assert not(baseline and not treatment), (
            players,others,"terminal obsolete no-regression theorem")
    assert checked>1000
    return {"players":players,"checked":checked,
            "baseline_winning":control_wins,
            "rescues":rescue,"regressions":regression}


if __name__=="__main__":
    for n in (5,6):
        print("H509_STRICT_RESCUE",original_strict_rescue_witness(n))
        print("H509_EXHAUSTIVE",exhaustive_obsolete_no_regression(n))
