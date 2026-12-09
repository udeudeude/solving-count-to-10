"""H329 exact reachable STANDARD SIX equivalence of both H326 filler modes.

Two independent enumerations and original-engine mirrors verify the
pointwise theorem. No new championship holdouts or THREE computation.
"""
from collections import Counter
from itertools import combinations_with_replacement
from random import Random
import json

from game import deal, play
from h326_middle_round_pair_cert import H326Opening, H326CoherentSix, h326_plan
from final_round_reservation import independent_replay


def verify_first_row():
    valid = eligible_second = 0
    for row in combinations_with_replacement(range(1, 11), 6):
        counts = Counter(row)
        if any(c > 3 for c in counts.values()):
            continue
        unique = {v for v, qty in counts.items() if qty == 1}
        target = next((v for v in range(1, 11) if v not in unique), 11)
        valid += 1
        if target <= 10 and counts[target] == 1:
            eligible_second += 1
    assert valid == 4455 and eligible_second == 0
    return valid, eligible_second


def verify_third_hand():
    configs = differences = 0
    for target in range(1, 11):
        for others in combinations_with_replacement(
                [v for v in range(1, 11) if v != target], 2):
            counts = Counter(others)
            obsolete = min(others, key=lambda v: (v >= target, -counts[v], v))
            duplicate = min(others, key=lambda v: (-counts[v], v >= target, v))
            configs += 1
            differences += int(obsolete != duplicate)
    assert (configs, differences) == (450, 0)
    return configs, differences


def original_game_mirror(n=500, full_n=12):
    full = guarded = 0
    for i in range(n):
        seed = 3921060000 + i
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,) * 6
        assert Counter(v for h in physical for v in h) == Counter(
            {v: 3 for v in range(1, 11)})
        traces = []
        for mode in ("obsolete", "duplicate"):
            won, trace = play(physical, H326Opening(mode),
                              Random(seed + 10000000), cards_per_turn=1,
                              trace=True)
            assert (independent_replay(physical, trace) > 10) == won
            traces.append((won, trace))
        assert traces[0] == traces[1], ("unequal early policies", seed)
        if len(traces[0][1]) > 1:
            first_counts = Counter(v for _seat, v in traces[0][1][0][1])
            second_target = traces[0][1][1][0]
            assert first_counts[second_target] != 1
        if len(traces[0][1]) > 2:
            trace = traces[0][1]
            target = trace[2][0]
            spent = Counter(v for _before, moves, _after in trace[:2]
                            for _seat, v in moves)
            guarded += int(spent[target] == 1)
        if i < full_n:
            complete = []
            for mode in ("obsolete", "duplicate"):
                won, trace = play(physical, H326CoherentSix(mode),
                                  Random(seed + 10000000), cards_per_turn=1,
                                  trace=True)
                assert (independent_replay(physical, trace) > 10) == won
                complete.append((won, trace))
            assert complete[0] == complete[1], ("unequal full games", seed)
            full += 1
            if len(complete[0][1]) > 3:
                public = tuple(complete[0][1][:3])
                assert h326_plan(public, "obsolete") == h326_plan(
                    public, "duplicate"), ("posterior mismatch", seed)
    return {"original_deals": n, "identical_full_games": full,
            "third_round_eligible_transcripts": guarded}


def verify():
    first, second = verify_first_row()
    hand, disagreement = verify_third_hand()
    original = original_game_mirror()
    result = {"exact_first_row_multisets": first,
              "eligible_second_round_count": second,
              "third_round_singleton_hand_multisets": hand,
              "third_round_filler_disagreements": disagreement,
              "original_engine_mirror": original,
              "theorem": "H326 modes coincide on every reachable original SIX STANDARD game",
              "untouched_championship_holdouts_used": False}
    print("H329_EQUIVALENCE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    verify()
