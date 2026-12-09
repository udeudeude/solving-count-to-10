"""H352 prospective paired ORIGINAL physical first-row comparisons, 4/5/6.

THIS IS OPENING-ONLY, not winning a legal complete game. No opponent cards
are supplied to live policies. Each seed gives every arm the same 30 cards.
H352 charter: one rank1 nominee seat0, one rank2 seat1, with one or two
distinct rank3 nominees. Original 7/6/5-round limits remain in game.py.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal
from standard_champions import champion_standard
from h352_three_rank_exact import CAPACITIES, BEST_CHARTS, first_card
from final_round_reservation import independent_replay

STARTS = {
    4: (14162000000, 14163000000),
    5: (14172000000, 14173000000),
    6: (14182000000, 14183000000),
}
GAMES = 5000


def complete_first_row(original, selector, players, seed):
    rng = Random(seed + 10_000_000)
    moves = tuple((p, selector(tuple(hand), 1, (), p, rng))
                  for p, hand in enumerate(original))
    assert tuple(p for p, _ in moves) == tuple(range(players))
    assert all(v in original[p] for p, v in moves)
    ct = Counter(v for _, v in moves)
    target = 1
    while target <= 10 and ct[target] == 1:
        target += 1
    history = ((1, moves, target),)
    assert independent_replay(original, history) == target
    return ct, target, moves


def cohort(players, start, games=GAMES):
    if players not in STARTS or start not in STARTS[players] or not 2 <= games <= GAMES:
        raise ValueError("H352 precommitted disjoint primary STANDARD development only")
    best1, best2 = BEST_CHARTS[players]
    charts = {"H352_one_rank3": best1, "H352_two_rank3": best2,
              "H352_collocated_rank3": (1,)}
    baseline = champion_standard(players)
    selectors = {"champion": baseline}
    for label, chart in charts.items():
        selectors[label] = (
            lambda hand, target, history, seat, rng, ch=chart:
            first_card(hand, seat, players, ch)
        )
    counters = Counter()
    witnesses = {}
    for i in range(games):
        seed = start + i
        original = deal(players, Random(seed))
        assert tuple(map(len, original)) == CAPACITIES[players]
        assert Counter(v for hand in original for v in hand) == Counter(
            {rank: 3 for rank in range(1, 11)})
        records = {}
        for label, selector in selectors.items():
            counts, after, moves = complete_first_row(original, selector, players, seed)
            records[label] = (after >= 4, counts, moves)
            counters[label+"_through3"] += int(after >= 4)
            counters[label+"_rank1_unique"] += int(counts[1] == 1)
            counters[label+"_rank2_unique"] += int(counts[2] == 1)
            counters[label+"_rank3_unique"] += int(counts[3] == 1)
            counters[label+"_rank2_double"] += int(counts[2] == 2)
            counters[label+"_rank3_double"] += int(counts[3] == 2)
            counters[label+"_rank3_triple"] += int(counts[3] == 3)
            counters[label+"_any_rank1_to3_triple"] += int(
                any(counts[rank] == 3 for rank in (1, 2, 3)))
        one, two = (records[label] for label in
                    ("H352_one_rank3", "H352_two_rank3"))
        assert tuple((p, v) for p, v in one[2] if v in (1, 2)) == tuple(
            (p, v) for p, v in two[2] if v in (1, 2))
        for label in charts:
            outcome, _counts, _moves = records[label]
            baseline_outcome = records["champion"][0]
            if outcome and not baseline_outcome:
                counters[label+"_rescue"] += 1
                witnesses.setdefault(label+"_rescue", seed)
            if not outcome and baseline_outcome:
                counters[label+"_regression"] += 1
                witnesses.setdefault(label+"_regression", seed)
        if one[0] and not two[0]:
            counters["one_beats_two"] += 1
            witnesses.setdefault("one_beats_two", seed)
        if two[0] and not one[0]:
            counters["two_beats_one"] += 1
            witnesses.setdefault("two_beats_one", seed)
    output = {"players": players, "start": start, "games": games,
              "focus": "first simultaneous rank1-through-rank3 only",
              "counts": dict(sorted(counters.items())),
              "witnesses": witnesses, "charts": {k: list(v) for k, v in charts.items()},
              "physical_deck": "three of each rank 1..10", "hidden_hand_leak": False,
              "full_game_wins": "NOT MEASURED"}
    print("H352_OPENING_COMPLETE " + json.dumps(output, sort_keys=True),
          flush=True)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4, 5, 6))
    parser.add_argument("start", type=int)
    parser.add_argument("games", type=int, nargs="?", default=GAMES)
    args = parser.parse_args()
    cohort(args.players, args.start, args.games)
