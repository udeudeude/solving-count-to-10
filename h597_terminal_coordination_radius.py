"""H597 exact standard FOUR/FIVE/SIX penultimate-coalition radius atlas.

FROZEN prospective *analysis protocol* H597_FROZEN_TERMINAL_COORDINATION_RADIUS.md.
Retrospective omniscient complete original-deck enumerator; NEVER a live policy.
Does not import H589/H590/H593/H595/H596 exact solvers.
"""
import argparse
import json
from collections import Counter
from itertools import product
from math import prod
from random import Random

from game import deal, play
from standard_champions import champion_standard

ROUNDS = {4: 7, 5: 6, 6: 5}
SOURCES = {4: "four", 5: "five", 6: "six"}
EXPECTED = {4: 12, 5: 15, 6: 30}
SOURCE_FILE = "H595_CAPTURED_H593_VERIFIED_SOURCE.json"


def step(target, row):
    """Independent count implementation; one row contains one rank per seat."""
    frequencies = {}
    for value in row:
        frequencies[value] = frequencies.get(value, 0) + 1
    while target <= 10 and frequencies.get(target, 0) == 1:
        target += 1
    return target


def remove_once(stock, row):
    if len(stock) != len(row):
        raise ValueError("wrong number of simultaneous actors")
    new = [list(hand) for hand in stock]
    for seat, rank in enumerate(row):
        new[seat].remove(rank)
    return tuple(tuple(hand) for hand in new)


def residual(original, history):
    hands = tuple(tuple(hand) for hand in original)
    for _before, moves, _after in history:
        hands = remove_once(hands, tuple(rank for _seat, rank in moves))
    return hands


def independent_physical_replay(original, rows):
    """Independent original-rules checker, not calling game.play or H589.

    Intentional duplication guards against false or forged winning witnesses.
    """
    n = len(original)
    if n not in ROUNDS:
        raise AssertionError("standard player counts only")
    assert tuple(map(len, original)) == ((8, 8, 7, 7) if n == 4
                                        else (30//n,) * n)
    assert Counter(rank for hand in original for rank in hand) == Counter(
        {r: 3 for r in range(1, 11)})
    assert 1 <= len(rows) <= ROUNDS[n]
    hands = tuple(tuple(hand) for hand in original)
    target = 1
    for row in rows:
        assert target <= 10, "no phantom rounds after success"
        assert len(row) == n and all(rank in hands[s] for s, rank in enumerate(row))
        hands = remove_once(hands, row)
        target = step(target, row)
    assert target > 10, "reported suffix does not actually win"
    assert n != 4 or len(rows) <= 7, "FOUR must never invent eighth row"
    return target


def spent_missing(history, after):
    counts = Counter(value for _before, moves, _after in history
                     for _seat, value in moves)
    return tuple(v for v in range(after, 11) if counts[v] == 3)


def enumerate_tail(stock, target, old_penultimate):
    """Exhaust ALL distinct physical 2-row joint choice combinations.

    FOUR: before row6 hands 3/3/2/2, after row6 2/2/1/1.
    FIVE: before row5 hands 2 each, final singleton.
    SIX: before row4 hands 2 each, final singleton.
    """
    n = len(stock)
    assert n in ROUNDS and all(len(h) >= 2 for h in stock)
    options = [sorted(set(h)) for h in stock]
    num_all = prod(map(len, options))
    assert num_all <= {4: 36, 5: 32, 6: 64}[n]
    seen = Counter()
    winners = []
    total_terminal_winners = 0
    for row in product(*options):
        distance = sum(a != b for a, b in zip(row, old_penultimate))
        t = step(target, row)
        if t > 10:
            suffix = (row,)
            number_of_final_wins = 1
        else:
            left = remove_once(stock, row)
            available = [sorted(set(h)) for h in left]
            final_rows = product(*available)
            winners_for_row = [last for last in final_rows
                               if step(t, last) > 10]
            number_of_final_wins = len(winners_for_row)
            suffix = (row, winners_for_row[0]) if winners_for_row else None
        seen[distance] += 1
        if suffix is None:
            continue
        total_terminal_winners += number_of_final_wins
        winners.append((distance, t, row, suffix, number_of_final_wins))
    assert sum(seen.values()) == num_all
    assert winners, "the pre-fatal two-row suffix must be mathematically winnable"
    min_dist = min(item[0] for item in winners)
    assert min_dist >= 1, "original champion penultimate already had winning completion"
    minimal = [w for w in winners if w[0] == min_dist]
    champion_after = step(target, old_penultimate)
    tempo = lambda w: ("slower" if w[1] < champion_after else
                       "faster" if w[1] > champion_after else "equal")
    tempos = Counter(tempo(w) for w in minimal)
    example = min(minimal, key=lambda w: (w[2], w[3]))
    slow = next((w for w in minimal if tempo(w) == "slower"), None)
    return dict(min_distance=min_dist,
                legal_joint_rows=num_all,
                winning_joint_rows=len(winners),
                winning_final_sequences=total_terminal_winners,
                all_joint_rows_by_distance=dict(sorted(seen.items())),
                minimal_winning_joint_rows=len(minimal),
                min_distance_tempos=dict(tempos),
                champion_penultimate=list(old_penultimate),
                champion_target_after=champion_after,
                winning_suffix=[list(r) for r in example[3]],
                slower_minimum_suffix=([list(r) for r in slow[3]]
                                       if slow else None),
                winning_rows_by_distance=dict(sorted(Counter(w[0] for w in winners).items())))


def case_original(players, seed, source_record):
    assert players in ROUNDS
    cap = ROUNDS[players]
    assert source_record["fatal_round"] == cap - 1
    physical = deal(players, Random(seed))
    lengths = (8,8,7,7) if players == 4 else (30//players,) * players
    assert tuple(map(len, physical)) == lengths
    won, trace = play(physical, champion_standard(players),
                      Random(seed + 10_000_000), trace=True, cards_per_turn=1)
    assert not won and len(trace) == cap
    assert all(tuple(s for s, _v in actions) == tuple(range(players))
               for _before, actions, _after in trace)
    penultimate = trace[cap-2]
    assert penultimate[2] == source_record["target_after"]
    assert penultimate[0] == source_record["target_before"]
    assert bool(source_record["rank_silent"]) == (
        len(spent_missing(trace[:cap-1], penultimate[2])) == 0)
    assert list(spent_missing(trace[:cap-1], penultimate[2])) == source_record["after_missing"]
    # The frozen baseline winner flag is also independently verified.
    independent_physical_rows = [tuple(r for _s,r in actions) for
                                 _before,actions,_after in trace]
    own_target = 1
    for (before, _choices, after), row in zip(trace, independent_physical_rows):
        assert before == own_target
        own_target = step(own_target, row)
        assert after == own_target
    assert own_target <= 10
    prefix = trace[:cap-2]
    stock = residual(physical, prefix)
    for s in range(players):
        assert tuple(sorted(stock[s])) == tuple(sorted(
            tuple(physical[s])[0:0] + stock[s]))
    old_row = independent_physical_rows[cap-2]
    out = enumerate_tail(stock, penultimate[0], old_row)
    # First-fatal means no winning FINAL row exists after unchanged
    # penultimate actions: this is tested rather than trusted.
    assert 0 not in out["winning_rows_by_distance"]
    rows = independent_physical_rows[:cap-2] + [
        tuple(row) for row in out["winning_suffix"]]
    independent_physical_replay(physical, rows)
    if out["slower_minimum_suffix"]:
        rows_slow = independent_physical_rows[:cap-2] + [
            tuple(row) for row in out["slower_minimum_suffix"]]
        independent_physical_replay(physical, rows_slow)
    return dict(seed=seed, players=players,
                first_fatal_round=cap-1,
                rank_silent=source_record["rank_silent"],
                public_missing=source_record["after_missing"],
                first_target=penultimate[0], **out)


def source_cases(players):
    with open(SOURCE_FILE, encoding="utf-8") as f:
        source = json.load(f)
    segment = source["source"][SOURCES[players]]
    assert segment["players"] == players and segment["games"] == 120
    assert segment["start"] == 20589300000 + players*10000
    cases = [x for x in segment["sample_cases"]
             if x["fatal_round"] == ROUNDS[players]-1]
    assert len(cases) == EXPECTED[players], (players, len(cases))
    return cases


def study(players):
    assert players in ROUNDS
    cases = []
    table = Counter()
    first = {}
    for record in source_cases(players):
        result = case_original(players, record["seed"], record)
        cases.append(result)
        mode = "silent" if result["rank_silent"] else "visible"
        d = result["min_distance"]
        table["total"] += 1
        table[mode] += 1
        table["min_distance_"+str(d)] += 1
        table[mode+"_min_distance_"+str(d)] += 1
        table["at_least_two"] += (d>=2)
        table[mode+"_at_least_two"] += (d>=2)
        table["at_least_three"] += (d>=3)
        table[mode+"_slower_minimum"] += (
            "slower" in result["min_distance_tempos"])
        table[mode+"_faster_minimum"] += (
            "faster" in result["min_distance_tempos"])
        table["winning_joint_rows"] += result["winning_joint_rows"]
        table["all_joint_rows"] += result["legal_joint_rows"]
        first.setdefault(mode+"_example", result["seed"])
        if d >= 2:
            first.setdefault(mode+"_coalition", result["seed"])
        if d >= 3:
            first.setdefault(mode+"_large_coalition", result["seed"])
        if "slower" in result["min_distance_tempos"]:
            first.setdefault(mode+"_slower_minimum", result["seed"])
    result = dict(experiment="H597", players=players,
                  cases_from_frozen_first_fatal_source=len(cases),
                  totals=dict(sorted(table.items())),
                  first_seeds=first, cases=cases,
                  scope="Exact retrospective 2-row enumeration. Not a legal private-hand policy, general win rate, independent population sample or new champion. No untouched championship holdouts.")
    print("H597_COMPLETE "+json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    argp = argparse.ArgumentParser()
    argp.add_argument("--players", type=int, choices=(4,5,6), required=True)
    args = argp.parse_args()
    study(args.players)
