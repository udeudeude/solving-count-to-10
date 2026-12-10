"""H446 exact observable conservation law, independent of champion policies."""
from collections import Counter


def verify_conservation(players, prefix):
    if players not in (4, 5, 6):
        raise ValueError("standard four, five, six only")
    if not prefix:
        raise ValueError("requires publicly attributed prefix")
    if any(len(moves) != players or
           tuple(seat for seat, _v in moves) != tuple(range(players))
           for _before, moves, _after in prefix):
        raise ValueError("invalid original full public row")
    shown = Counter(v for _before, moves, _after in prefix for _s, v in moves)
    if any(v<1 or v>10 or copies>3 for v,copies in shown.items()):
        raise ValueError("not an original three-copy physical history")
    target = prefix[-1][2]
    if not 1<=target<=10:
        raise ValueError("ended already")
    unplayed = 30 - players*len(prefix)
    obsolete = sum(3-shown[v] for v in range(1,target))
    live = sum(shown[v]<3 for v in range(target,11))
    surplus = sum(max(0,2-shown[v]) for v in range(target,11))
    if unplayed != obsolete + live + surplus:
        raise AssertionError("physical rank conservation contradicted")
    return dict(unplayed=unplayed,obsolete=obsolete,live=live,
                surplus=surplus,required=11-target,
                extinct=11-target-live,
                no_extinct_identity=(surplus+obsolete
                                     ==unplayed-(11-target)) if live==11-target else None)
