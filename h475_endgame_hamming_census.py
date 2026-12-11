"""H475: exact all-response-player binary hypercube of ORIGINAL STANDARD endgames.

Only the live H384/H398/H196 champion chooses cards, from own hand and full
public history. The oracle gets hands exclusively AFTER the game's transcript
has been completed, solely to compute a fixed-prefix upper bound. It is NOT
a legal playable agent and is not a championship challenger.
"""
import argparse
import json
from collections import Counter
from itertools import product
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

PHASE = {4: 6, 5: 4, 6: 3}
LIMIT = {4: 7, 5: 6, 6: 5}
STARTS = {n: (20408200000 + 10000*n, 20408201000 + 10000*n)
          for n in (4, 5, 6)}
GAMES = 300


def advance(start, played):
    """Independent original simultaneous SINGLETON update."""
    counts = Counter(played)
    at = start
    while at <= 10 and counts[at] == 1:
        at += 1
    return at


def residual_after_prefix(original, history, phase):
    rem = [list(h) for h in original]
    for before, moves, after in history[:phase]:
        for seat, card in moves:
            assert card in rem[seat], (seat, card, moves)
            rem[seat].remove(card)
    return tuple(tuple(sorted(h)) for h in rem)


def terminal_score(players, target, residual, response):
    """Score a single CHOSEN response row and forced final FIVE/SIX row."""
    if len(residual) != players or len(response) != players:
        raise ValueError("one card must be chosen per active seat")
    after = []
    for hand, card in zip(residual, response):
        if card not in hand:
            raise ValueError("chosen response must occur in own residual hand")
        remainder = list(hand)
        remainder.remove(card)
        after.append(remainder)
    at = advance(target, response)
    if at > 10:
        return True
    if players == 4:
        # Exactly seven rows. The two long seats' remaining cards do not play.
        return False
    if any(len(h) != 1 for h in after):
        raise AssertionError("FIVE/SIX response must leave one forced card each")
    return advance(at, [h[0] for h in after]) > 10


def hypercube(players, target, residual, actual_response):
    """Exhaust all 2^d distinct-rank responses, distance from REAL champion."""
    expected = (2, 2, 1, 1) if players == 4 else (2,)*players
    if tuple(len(h) for h in residual) != expected:
        raise ValueError("incorrect original physical response hand sizes")
    if len(actual_response) != players:
        raise ValueError("incorrect actual attributed response")
    choices = tuple(tuple(sorted(set(h))) for h in residual)
    if any(card not in hand for card, hand in zip(actual_response, residual)):
        raise ValueError("actual response not in own physical hand")
    free = tuple(j for j, vals in enumerate(choices) if len(vals) == 2)
    if len(free) > 6 or any(len(vals) not in (1, 2) for vals in choices):
        raise AssertionError("only binary distinct choices permitted")
    actual = sum((1 << i) for i, seat in enumerate(free)
                 if actual_response[seat] == choices[seat][1])
    winning = []
    for mask in range(1 << len(free)):
        lookup = {seat: (mask >> i) & 1 for i, seat in enumerate(free)}
        actions = tuple(vals[lookup.get(seat, 0)]
                        for seat, vals in enumerate(choices))
        if terminal_score(players, target, residual, actions):
            winning.append(mask)
    distance = min(((mask ^ actual).bit_count() for mask in winning),
                   default=None)
    # Full observed response is one of the enumerated profiles. Its outcome
    # must agree exactly, even when duplicate physical ranks are present.
    assert terminal_score(players, target, residual, actual_response) == (
        actual in winning)
    nearest = (min(winning, key=lambda mask: ((mask ^ actual).bit_count(), mask))
               if winning else None)
    return {
        "dimension": len(free),
        "vertices": 1 << len(free),
        "winning_count": len(winning),
        "actual_mask": actual,
        "distance": distance,
        "nearest_mask": nearest,
        "free_seats": free,
        "winning_masks": tuple(winning),
    }


def cohort(players, start, games=GAMES):
    if (players not in STARTS or start not in STARTS[players]
            or not 2 <= games <= GAMES):
        raise ValueError("only preregistered original development seeds")
    counts = Counter()
    flags = {name: bytearray(games) for name in
             ("champion", "oracle", "one_flip", "two_flips")}
    witnesses = {}
    for k in range(games):
        seed = start + k
        original = deal(players, Random(seed))
        expected = (8, 8, 7, 7) if players == 4 else (30 // players,)*players
        assert tuple(map(len, original)) == expected
        assert Counter(v for hand in original for v in hand) == Counter(
            {r: 3 for r in range(1, 11)})
        won, history = play(original, champion_standard(players),
                            Random(seed+10000000), cards_per_turn=1,
                            trace=True)
        assert (independent_replay(original, history) > 10) == won
        assert len(history) <= LIMIT[players]
        assert won or len(history) == LIMIT[players]
        assert all(tuple(seat for seat, _rank in moves)
                   == tuple(range(players))
                   for _before, moves, _after in history)
        flags["champion"][k] = int(won)
        counts["games"] += 1
        counts["champion_wins"] += int(won)
        if len(history) <= PHASE[players]:
            assert won, "game cannot stop before response except on win"
            counts["early_wins"] += 1
            for name in ("oracle", "one_flip", "two_flips"):
                flags[name][k] = 1
            continue

        phase = PHASE[players]
        rem = residual_after_prefix(original, history, phase)
        start_target, moves, _after = history[phase]
        assert start_target == history[phase-1][2]
        actual = tuple(rank for _seat, rank in moves)
        result = hypercube(players, start_target, rem, actual)
        dist = result["distance"]
        assert (dist == 0) == won, (seed, players, won, result)
        counts["phase_reached"] += 1
        counts["possible_vertex_profiles"] += result["vertices"]
        counts["winning_vertex_profiles"] += result["winning_count"]
        counts["dimensions_" + str(result["dimension"])] += 1
        if won:
            counts["phase_champion_wins"] += 1
        elif dist is None:
            counts["loss_impossible_fixed_prefix"] += 1
        elif dist == 1:
            counts["loss_repair_distance_1"] += 1
        else:
            assert dist >= 2
            counts["loss_repair_distance_2plus"] += 1
            counts["loss_repair_distance_" + str(dist)] += 1
        if dist is not None:
            counts["positions_physically_winnable"] += 1
            counts["winning_basin_size_" + str(min(result["winning_count"], 8))] += 1
        flags["oracle"][k] = int(dist is not None)
        flags["one_flip"][k] = int(dist is not None and dist <= 1)
        flags["two_flips"][k] = int(dist is not None and dist <= 2)
        label = ("already_won" if won else "impossible" if dist is None
                 else "distance_"+str(dist))
        if label not in witnesses:
            witnesses[label] = {
                "seed": seed, "target": start_target,
                "actual_play": actual, "response_hands_after_game": rem,
                "dimension": result["dimension"],
                "winning_profiles": result["winning_count"],
                "nearest_mask": result["nearest_mask"],
                "actual_mask": result["actual_mask"]
            }
        if (k+1)%50 == 0:
            print("H475_PROGRESS", players, start, k+1, flush=True)
    assert counts["games"] == games
    assert counts["phase_reached"] + counts["early_wins"] == games
    assert (counts["phase_champion_wins"] +
            counts["loss_repair_distance_1"] +
            counts["loss_repair_distance_2plus"] +
            counts["loss_impossible_fixed_prefix"] +
            counts["early_wins"]) == games
    assert all(a <= b <= c <= d for a,b,c,d in zip(
        flags["champion"], flags["one_flip"], flags["two_flips"],
        flags["oracle"]))
    answer = {
        "experiment": "H475",
        "players": players,
        "start": start,
        "games": games,
        "champion": {4:"H384",5:"H398",6:"H196"}[players],
        "original_deal_and_fully_replayed": True,
        "observations": dict(counts),
        "wins": {name: sum(values) for name,values in flags.items()},
        "flags_hex": {name: bytes(values).hex() for name,values in flags.items()},
        "witnesses": witnesses,
        "caution": "Oracle computed OFFLINE after champion play; not a "
                   "playable strategy or whole-game upper bound."
    }
    print("H475_COMPLETE " + json.dumps(answer, sort_keys=True), flush=True)
    return answer


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, choices=(4,5,6), required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--games", type=int, default=GAMES)
    opt = parser.parse_args()
    cohort(opt.players, opt.start, opt.games)
