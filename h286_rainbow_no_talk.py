"""H286: exact no-talk FIRST ROUND rank-1/2 rainbow-hyperedge obstruction.

Research-only legal-world constructor and exhaustive arithmetic. This is NOT
an actual-game strategy, not a bound on eventual game victory probability.
Four/five/six STANDARD one-card; THREE omitted.
"""
from collections import Counter
from itertools import combinations, product
from math import comb

SIZES = {4: (8,8,7,7), 5: (6,)*5, 6: (5,)*6}
EXPECTED = {4: (2,4), 5: (4,10), 6: (8,20)}


def original_world(players, owners):
    """The exact original 30-card full deal, with all 1s and 2s in owners.

    Every owner s has the SAME private hand in all worlds containing s.
    Opponent nonowner filler cards vary freely and reveal nothing postdeal.
    """
    if players not in SIZES:
        raise ValueError("one-card primary counts only")
    owners = tuple(sorted(owners))
    if len(owners) != 3 or len(set(owners)) != 3 or not all(
            0 <= s < players for s in owners):
        raise ValueError("exactly three distinct holders required")
    fill = [r for r in range(3,11) for _ in range(3)]
    hand_fill = []
    pos = 0
    for length in SIZES[players]:
        amount = length - 2
        hand_fill.append(fill[pos:pos+amount])
        pos += amount
    extra = fill[pos:]
    hands = []
    for s in range(players):
        if s in owners:
            hands.append([1,2]+hand_fill[s])
        else:
            hands.append(hand_fill[s]+extra[:2])
            extra = extra[2:]
    assert not extra
    assert tuple(map(len,hands)) == SIZES[players]
    assert Counter(x for h in hands for x in h) == Counter({
        r:3 for r in range(1,11)})
    return tuple(tuple(h) for h in hands)


def rainbow_count(marks, owners):
    """marks: one or two or neither from own held [1,2], never two cards."""
    return int(sum(marks[s] == 1 for s in owners)==1
               and sum(marks[s] == 2 for s in owners)==1)


def exhaustive(players):
    if players not in SIZES:
        raise ValueError("unrecognized player count")
    families = tuple(combinations(range(players),3))
    scores = Counter()
    exemplars = {}
    for marks in product((0,1,2), repeat=players):
        count = sum(rainbow_count(marks, owners) for owners in families)
        scores[count] += 1
        exemplars.setdefault(count, marks)
    best = max(scores)
    assert (best,len(families)) == EXPECTED[players]
    return {"players":players, "worlds":len(families),
            "policies":3**players, "best_worlds":best,
            "exact_worst_deal_upper_bound":f"{best}/{len(families)}",
            "score_histogram":dict(sorted(scores.items())),
            "best_example":exemplars[best],
            "max_minimax_sharp_for_family":True}


def replay_first_round(players, marks, owners):
    """Independent original game.play replay; no hidden-hand policy access."""
    from game import play
    physical = original_world(players, owners)
    def lawful(hand, target, history, seat, rng):
        if not history and 1 in hand and 2 in hand:
            if marks[seat] in (1,2):
                return marks[seat]
        return min((v for v in hand if v>=3), default=min(hand))
    _won, history = play(physical, lawful, trace=True, cards_per_turn=1)
    first = history[0]
    counts = Counter(v for _s,v in first[1])
    return int(counts[1]==1 and counts[2]==1), first


if __name__ == "__main__":
    import json
    for n in (4,5,6):
        print("H286_EXACT "+json.dumps(exhaustive(n),sort_keys=True))
