"""H367: authentic FOUR 8/8/7/7 exact three-seat terminal coalition.

Five attributable full public rows, two legal full rows remaining.
Every <=2-seat penultimate deviation fails, even with an OMNISCIENT
choice of the two long-seat final cards. All search is OFFLINE.
"""
from collections import Counter
from itertools import product
from random import Random
from game import play
from final_round_reservation import independent_replay

PUBLIC_ROWS = ((1, 2, 3, 4),
               (5, 5, 6, 6),
               (2, 3, 4, 7),
               (3, 4, 7, 8),
               (9, 9, 10, 10))
RESIDUAL = ((2, 9, 8), (8, 1, 5), (10, 7), (1, 6))
LOSING_FIRST = (2, 8, 10, 1)
WINNING_FIRST = (2, 5, 7, 6)
WINNING_LAST = (9, 8, 10, 1)

def target_after(target, plays):
    counts = Counter(plays)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target

def physical_hands():
    hands = [list(RESIDUAL[seat]) +
             [r[seat] for r in PUBLIC_ROWS] for seat in range(4)]
    assert list(map(len, hands)) == [8, 8, 7, 7]
    assert Counter(c for h in hands for c in h) == Counter({
        v: 3 for v in range(1, 11)})
    return hands

def all_continuations():
    original = physical_hands()
    target = 1
    for row in PUBLIC_ROWS:
        target = target_after(target, row)
    assert target == 5
    examined, winners = 0, []
    for first in product(*(tuple(dict.fromkeys(h)) for h in RESIDUAL)):
        rem = [list(h) for h in RESIDUAL]
        for seat, v in enumerate(first):
            rem[seat].remove(v)
        for last in product(*(tuple(dict.fromkeys(h)) for h in rem)):
            examined += 1
            t = target_after(target_after(target, first), last)
            if t > 10:
                winners.append((first, last))
    assert examined == 144
    assert len(winners) == 3, winners
    return winners

def audit():
    winning = all_continuations()
    assert (WINNING_FIRST, WINNING_LAST) in winning
    assert all(first != LOSING_FIRST for first, _last in winning)
    min_changes = min(sum(x != y for x, y in zip(LOSING_FIRST, first))
                      for first, _last in winning)
    assert min_changes == 3
    assert {first for first, _last in winning} == {
        (2, 5, 7, 6), (8, 5, 7, 6)}
    original = physical_hands()

    def chart(first, last):
        def own_only(hand, target, history, seat, rng):
            turn = len(history)
            expected = (PUBLIC_ROWS[turn][seat] if turn < 5
                        else first[seat] if turn == 5 else last[seat])
            return expected if expected in hand else min(hand)
        return own_only

    # Baseline's seventh row is never winning, whatever its choices.
    for name, first, last, expected in (
        ("baseline", LOSING_FIRST, (9, 1, 7, 6), False),
        ("joint", WINNING_FIRST, WINNING_LAST, True),
    ):
        won, hist = play(original, chart(first, last),
                         Random(0), trace=True, cards_per_turn=1)
        assert won == expected, (name, hist)
        assert (independent_replay(original, hist) > 10) == won
        assert len(hist) == 7
        assert tuple(tuple(v for _p, v in row[1])
                     for row in hist[:5]) == PUBLIC_ROWS
    return {"players": 4, "cards_per_hand": [8, 8, 7, 7],
            "full_rounds": 7, "unplayed_cards": 2,
            "initial_public_target_after_five": 5,
            "candidate_first_tail_profiles": 36,
            "total_terminal_continuations": 144,
            "winning_full_continuations": 3,
            "distinct_winning_first_tail_profiles": 2,
            "minimum_changed_seats": min_changes,
            "winning_first_tail": sorted({first for first, _last in winning}),
            "winning_full_sequences": winning}

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), sort_keys=True))
