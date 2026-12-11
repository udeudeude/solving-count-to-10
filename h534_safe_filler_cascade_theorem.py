"""H534: exact cascade-reversal lemma for privately safe SECOND-ROW fillers.

No game strategy is promoted here. Exhaustive bounded rank-mask implications
plus complete original-deck reachable FIVE witnesses of STRICT new fatality.
"""
from collections import Counter
from itertools import product

ORIGINAL_FIVE_OBSOLETE=(
 (1,3,1,1,2,2),
 (2,4,3,3,5,5),
 (4,5,6,6,6,7),
 (4,7,7,8,8,9),
 (9,8,9,10,10,10),
)
ORIGINAL_FIVE_DUPLICATE=(
 (1,3,6,6,1,1),
 (2,4,2,2,3,3),
 (4,5,5,5,6,7),
 (4,7,7,8,8,9),
 (9,8,9,10,10,10),
)
FIRST_ROW=(1,2,4,4,9)
CONTROL_SECOND=(3,4,5,7,8)


def target_after(row_counts):
    target=3
    while target<=5 and row_counts[target]==1:
        target+=1
    return target


def bounded_exhaustion_atlas(players,kind):
    """Enumerate ALL admissible public rank-3/4/5 masks plus other seat plays.

    Obsolete substitution means seat0's rank3 is replaced by a privately held
    rank below3. Duplicate substitution chooses rank5 while leaving another
    owned rank5 unplayed. This is a restriction, not an original-deal claim.
    """
    if players not in (4,5,6) or kind not in ("obsolete","duplicate"):
        raise ValueError("only frozen STANDARD sizes and safety mechanisms")
    cases=0
    new_fatal=0
    example=None
    for prior in product(range(4),repeat=3):
        if prior[0]>2:
            continue  # actor still owns an unplayed target3
        for other in product(range(players),repeat=3):
            if sum(other)>players-1:
                continue
            baseline_row={r:other[r-3]+int(r==3) for r in (3,4,5)}
            alternative_row={r:other[r-3]+int(r==5 and kind=="duplicate")
                             for r in (3,4,5)}
            before={r:prior[r-3] for r in (3,4,5)}
            spent0={r:before[r]+baseline_row[r] for r in (3,4,5)}
            spent1={r:before[r]+alternative_row[r] for r in (3,4,5)}
            if max(spent0.values())>3 or max(spent1.values())>3:
                continue
            if kind=="duplicate" and spent1[5]>2:
                continue  # still privately owns a second rank5 afterward
            t0=target_after(baseline_row)
            t1=target_after(alternative_row)
            dead0={r for r in (3,4,5) if r>=t0 and spent0[r]==3}
            dead1={r for r in (3,4,5) if r>=t1 and spent1[r]==3}
            new=dead1-dead0
            # Stronger containment: not physically exhausted at target3
            # or substituted future5. Any newly fatal rank WAS counted
            # by the unchanged control row but is not counted anymore.
            assert 3 not in new
            assert kind!="duplicate" or 5 not in new
            assert all(t1<=r<t0 for r in new)
            cases+=1
            if new:
                new_fatal+=1
                if example is None:
                    example=dict(prior=prior,other=other,
                                 baseline_after=t0,alternative_after=t1,
                                 newly_fatal=tuple(sorted(new)))
    return dict(players=players,kind=kind,checked=cases,
                newly_fatal_cases=new_fatal,first_example=example)


def legal_original_witness(kind):
    """Original 30-card deal and TWO actually playable simultaneous rows."""
    if kind not in ("obsolete","duplicate"):
        raise ValueError("invalid witness kind")
    hands=ORIGINAL_FIVE_OBSOLETE if kind=="obsolete" else ORIGINAL_FIVE_DUPLICATE
    assert tuple(map(len,hands))==(6,)*5
    assert Counter(x for h in hands for x in h)==Counter({
        x:3 for x in range(1,11)})
    played=Counter(FIRST_ROW)
    assert played[1]==1 and played[2]==1 and played[4]==2
    assert sum(x==3 for x in FIRST_ROW)==0
    for seat in range(5):
        assert FIRST_ROW[seat] in hands[seat]
        assert CONTROL_SECOND[seat] in hands[seat]
    swapped=1 if kind=="obsolete" else 6
    assert swapped in hands[0]
    if kind=="duplicate":
        assert hands[0].count(6)>=2
    original_second=Counter(CONTROL_SECOND)
    changed_second=Counter((swapped,)+CONTROL_SECOND[1:])
    assert original_second[3]==1 and original_second[4]==1
    assert target_after(original_second)==6
    assert target_after(changed_second)==3
    original_public=played+original_second
    changed_public=played+changed_second
    assert original_public[4]==3==changed_public[4]
    assert 4<6 and 4>=3  # original rank4 counted, changed rank4 fatal
    return dict(kind=kind,original_hands=hands,first_row=FIRST_ROW,
                champion_second=CONTROL_SECOND,
                alternative_second=(swapped,)+CONTROL_SECOND[1:],
                baseline_target=6,candidate_target=3,
                extra_fatal_rank=4)


def exact_report():
    rows=[bounded_exhaustion_atlas(n,kind)
          for n in (4,5,6) for kind in ("obsolete","duplicate")]
    for row in rows:
        print("H534_EXACT",row,flush=True)
    for kind in ("obsolete","duplicate"):
        print("H534_PHYSICAL",legal_original_witness(kind),flush=True)
    return rows


if __name__=="__main__":
    exact_report()
