"""H507 independent exact rank-count geometry for H506 current-target monopoly.

No champion or game-module imports. Pure arithmetic validates the local theorem,
FOUR final-turn safety and real-card-bounded FIVE/SIX counterexamples showing
that improved immediate progress can lose a game that waiting would win.
"""
from collections import Counter
from itertools import product


def counted_after(target, ranks):
    counts=Counter(ranks)
    while counts[target]==1 and target<=10:
        target+=1
    return target


def two_rows(target, first, second):
    t=counted_after(target, first)
    if t>10:
        return True, (t,)
    t=counted_after(t,second)
    return t>10,(counted_after(target,first),t)


def witness(players):
    if players not in (5,6):
        raise ValueError("FIVE or SIX only")
    # All residual ranks respect the true 3-copy original deck bound.
    # Target 8; two copies of 8 publicly spent; player 0 privately holds
    # the third. First row may waste seat 0's rank 9, preserving its 8
    # for the compulsory final row. Switching to 8 counts it sooner,
    # but forces two 9s into the same final row, losing the count.
    hands=[(8,9),(1,9),(2,10),(3,4),(5,6)]
    if players==6:
        hands.append((7,7))
    first_control=(9,1,2,3,5)+((7,) if players==6 else ())
    first_override=(8,1,2,3,5)+((7,) if players==6 else ())
    final_control=(8,9,10,4,6)+((7,) if players==6 else ())
    final_override=(9,9,10,4,6)+((7,) if players==6 else ())
    # Construct a complete original three-copies-per-rank 30-card deal.
    # The preceding publicly attributable rows reach target 8 legally.
    prefix = (
        ((6,3,1,2,9), (7,8,4,8,5), (3,4,5,7,6), (2,10,7,10,1))
        if players==5 else
        ((2,4,6,10,5,8), (1,4,10,8,2,3), (3,5,6,1,9,7))
    )
    whole=Counter(x for row in prefix for x in row)
    whole.update(x for h in hands for x in h)
    assert whole==Counter({r:3 for r in range(1,11)})
    assert len(prefix)==(4 if players==5 else 3)
    assert all(len(prefix)+len(h)==30//players for h in hands)
    public_target=1
    for row in prefix:
        public_target=counted_after(public_target,row)
    assert public_target==8
    residual=Counter(x for h in hands for x in h)
    assert len(hands)==players and all(len(h)==2 for h in hands)
    assert max(residual.values())<=3
    assert residual[8]==1
    assert all(first_control[s] in hands[s] and
               first_override[s] in hands[s] for s in range(players))
    assert all(tuple(sorted((first_control[s],final_control[s])))==
               tuple(sorted(hands[s])) for s in range(players))
    assert all(tuple(sorted((first_override[s],final_override[s])))==
               tuple(sorted(hands[s])) for s in range(players))
    control, trace_control=two_rows(8,first_control,final_control)
    changed, trace_changed=two_rows(8,first_override,final_override)
    assert control is True and changed is False
    assert trace_control==(8,11) and trace_changed==(9,9)
    return {"players":players, "original_deck_prefix":prefix,
            "full_30_card_deal_verified":True, "control_win":control,
            "monopoly_override_win":changed,
            "control_targets":trace_control,
            "override_targets":trace_changed}


def exhaustive_four_last_row():
    """All 4^3 rank arrangements for other seats when owner alone owns t."""
    checked=0
    for t in range(1,11):
        for proposal in range(1,11):
            if proposal==t: continue
            for others in product((1,3,7,10),repeat=3):
                if t in others: continue
                original=counted_after(t,(proposal,)+others)>10
                altered=counted_after(t,(t,)+others)>10
                assert not original  # FOUR has no eighth row
                assert not (original and not altered)
                checked+=1
    return checked


if __name__=="__main__":
    for n in (5,6):
        print("H507_TWO_ROW_WITNESS",witness(n))
    print("H507_FOUR_FINAL_EXHAUSTIVE",exhaustive_four_last_row())
