"""H568: independent unrestricted FOUR/FIVE original-deal rainbow winning certificates.

Three deliberately hostile ownership families that PROVE fixed adjacent-rank
pair grouping can fail, but do NOT inherently block standard wins.
Runs H563's exact full-game solver, not H566/H567 pair grouping.
This is an OFFLINE full-information oracle, NOT a private-hand policy.
"""
from collections import Counter
from random import Random
import json

from game import play
from h563_exact_open_hands import exact_schedule


def adversarial_hands(family, games=400):
    if family not in ("four_two_seam", "five_stranded", "five_global"):
        raise ValueError(family)
    rng = Random(20601271 if family == "five_global" else 20601270)
    # Reproduce the already completed exploratory FOUR and FIVE sequences.
    if family == "five_stranded":
        for _ in range(400):
            remaining = [r for r in range(1, 11)
                         if r not in (2,3,6,7) for _ in range(3)]
            rng.shuffle(remaining)
    for i in range(games):
        if family == "four_two_seam":
            rest = [r for r in range(1, 11)
                    if r not in (2,3,6,7) for _ in range(3)]
            rng.shuffle(rest)
            hands = [
                [2,2,2,3,3,3]+rest[:2],
                [6,6,6,7,7,7]+rest[2:4],
                rest[4:11], rest[11:18]]
        elif family == "five_stranded":
            rest = [r for r in range(1, 11)
                    if r not in (1,4) for _ in range(3)]
            rng.shuffle(rest)
            hands = [[1,1,1,4,4,4]] + [
                rest[j*6:(j+1)*6] for j in range(4)]
        else:
            rest = [r for r in range(1, 11)
                    if r not in (3,4,8,9) for _ in range(3)]
            rng.shuffle(rest)
            hands = [
                [4,4,4,8,8,8], [3,3,3,9,9,9]] + [
                rest[j*6:(j+1)*6] for j in range(3)]
        assert Counter(r for h in hands for r in h) == Counter(
            {r:3 for r in range(1,11)})
        assert tuple(map(len,hands)) == (
            (8,8,7,7) if family == "four_two_seam" else (6,)*5)
        yield i, hands


def study(family, games=400, time_limit=3.0):
    if not 1 <= games <= 400:
        raise ValueError("at most 400 frozen adversarial deals")
    statuses = Counter()
    actual_winners = 0
    unresolved = []
    for index, hands in adversarial_hands(family, games):
        result = exact_schedule(hands, rainbow=True, time_limit=time_limit)
        statuses[result["status"]] += 1
        rows = result["schedule"]
        if rows is not None:
            assert all(len(set(row)) == len(row) for row in rows)
            def plan(hand, target, history, player, rng):
                rank = rows[len(history)][player]
                assert rank in hand
                return rank
            assert play(hands, plan, Random(1000+index), cards_per_turn=1)
            actual_winners += 1
        elif len(unresolved) < 5:
            unresolved.append({"index": index, "hands": hands,
                               "status": result["status"]})
    output = {"study": "H568", "family": family, "games": games,
              "status": dict(sorted(statuses.items())),
              "independently_game_replayed_wins": actual_winners,
              "unresolved_or_proved_infeasible": unresolved,
              "full_game_not_pair_group_restriction": True,
              "omniscient_offline_not_legal_policy": True,
              "original_deck_no_championship_holdouts": True}
    print("H568_COMPLETE " + json.dumps(output, sort_keys=True), flush=True)
    return output


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--family", required=True,
                   choices=("four_two_seam","five_stranded","five_global"))
    p.add_argument("--games", type=int, default=400)
    p.add_argument("--timeout", type=float, default=3.0)
    args = p.parse_args()
    study(args.family, args.games, args.timeout)
