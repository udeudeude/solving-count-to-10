"""H516 separately FROZEN original STANDARD 4/5/6 two-channel coalition opening.

FIRST ROW ONLY, no full-game claim. Every selected card uses own hand,
fixed seat label, target one, pre-agreed public chart or independent private
coin. No hidden hands or postdeal communication.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal
from h514_opening_contention import choose_open as h514_choose_open
from h513_private_contention_thinning import closed_form_best

BLOCKS = {n: (20409900000 + n * 10000, 20409901000 + n * 10000)
          for n in (4, 5, 6)}
MODES = ("champion", "h513_private", "h515_low", "h515_high",
         "rank12_low", "rank12_high")


def charts(n):
    if n == 4:
        return (0,), (1, 2)
    if n in (5, 6):
        return (0, 1), (2, 3)
    raise ValueError("only original 4/5/6 STANDARD")


def choose_original(hands, n, seed, mode):
    """One attributable private card per active player, fixed legal predeal chart."""
    if mode in ("champion", "h513_private"):
        baseline_mode = ("champion" if mode == "champion"
                         else "optimal_private")
        return h514_choose_open(hands, n, seed, baseline_mode,
                                closed_form_best(n))
    if mode not in MODES:
        raise ValueError("unknown H516 frozen opening")
    s1, s2 = charts(n)
    highest = mode.endswith("high")
    moves = []
    for seat, hand in enumerate(hands):
        assert hand
        if seat in s1 and 1 in hand:
            choice = 1
        elif mode.startswith("rank12") and seat in s2 and 2 in hand:
            choice = 2
        else:
            allowed = [r for r in hand if r >= 3] if mode.startswith(
                "rank12") else [r for r in hand if r != 1]
            if not allowed:
                # Six cards in one FIVE hand might be three 1s + three 2s;
                # the rules still require a physical card. Public chart says
                # prefer lower of unavoidable 1 and 2.
                allowed = list(hand)
            choice = max(allowed) if highest else min(allowed)
        assert choice in hand
        moves.append((seat, choice))
    return tuple(moves)


def score_physical(hands, moves):
    """Independent one-row full-rank evaluator, without game.play implementation."""
    n = len(hands)
    assert tuple(s for s, r in moves) == tuple(range(n))
    ranks = Counter()
    for seat, rank in moves:
        assert rank in hands[seat]
        ranks[rank] += 1
    target = 1
    while target <= 10 and ranks[target] == 1:
        target += 1
    deaths = tuple(v for v in range(target, 11) if ranks[v] == 3)
    return {
        "target": target,
        "through_one": int(target >= 2),
        "through_two": int(target >= 3),
        "through_three": int(target >= 4),
        "rank1_spent": ranks[1],
        "rank2_spent": ranks[2],
        "first_row_public_rank_death": int(bool(deaths)),
        "death_ranks": deaths,
    }


def paired_p(a, b):
    k = a + b
    if not k:
        return 1.0
    return min(1.0, 2 * sum(comb(k, i) for i in range(min(a, b) + 1))
               / (2 ** k))


def trial(n, start, games=500):
    if n not in BLOCKS or start not in BLOCKS[n] or not 2 <= games <= 500:
        raise ValueError("Only six newly preregistered H516 original seed blocks")
    flags = {m: {k: bytearray(games) for k in
                 ("through_one", "through_two", "through_three",
                  "first_row_public_rank_death")}
             for m in MODES}
    targets = {m: Counter() for m in MODES}
    copies = {m: Counter() for m in MODES}
    examples = {}
    for j in range(games):
        seed = start + j
        hands = deal(n, Random(seed))
        expected = [8, 8, 7, 7] if n == 4 else [30 // n] * n
        assert list(map(len, hands)) == expected
        assert Counter(v for hand in hands for v in hand) == Counter({
            r: 3 for r in range(1, 11)})
        observed = {}
        for mode in MODES:
            moves = choose_original(hands, n, seed, mode)
            result = score_physical(hands, moves)
            observed[mode] = (moves, result)
            for metric in flags[mode]:
                flags[mode][metric][j] = result[metric]
            targets[mode][str(result["target"])] += 1
            copies[mode][str(result["rank1_spent"]) + "ones"] += 1
            copies[mode][str(result["rank2_spent"]) + "twos"] += 1
        a = observed["champion"][1]["through_two"]
        for mode in MODES[1:]:
            b = observed[mode][1]["through_two"]
            if b != a:
                status = "better" if b > a else "worse"
                examples.setdefault(mode + "_" + status, {
                    "seed": seed,
                    "champion": observed["champion"][0],
                    "challenger": observed[mode][0],
                    "champion_score": observed["champion"][1],
                    "challenger_score": observed[mode][1],
                })
        if (j + 1) % 100 == 0:
            print("H516_PROGRESS", n, start, j + 1, flush=True)
    counts = {
        m: {key: sum(bits) for key, bits in flags[m].items()}
        for m in MODES
    }
    paired = {}
    for mode in MODES[1:]:
        paired[mode] = {}
        for metric in ("through_one", "through_two", "through_three",
                       "first_row_public_rank_death"):
            c, a = flags[mode][metric], flags["champion"][metric]
            better = sum(u and not v for u, v in zip(c, a))
            worse = sum(v and not u for u, v in zip(c, a))
            paired[mode][metric] = {
                "better": better, "worse": worse, "net": better - worse,
                "p": paired_p(better, worse),
            }
            assert better - worse == counts[mode][metric] - counts[
                "champion"][metric]
    out = {
        "experiment": "H516", "players": n, "start": start, "games": games,
        "first_row_metrics": counts,
        "against_champion": paired,
        "target_after_first_row": {m: dict(c) for m, c in targets.items()},
        "rank_1_2_cards_spent": {m: dict(c) for m, c in copies.items()},
        "examples": examples,
        "flags_hex": {
            mode: {metric: bytes(bits).hex()
                   for metric, bits in metrics.items()}
            for mode, metrics in flags.items()
        },
        "status": "LOCAL ORIGINAL physical opening only; NO complete-game wins "
                  "and NO holdouts",
    }
    print("H516_COMPLETE " + json.dumps(out, sort_keys=True), flush=True)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--games", type=int, default=500)
    args = parser.parse_args()
    trial(args.players, args.start, args.games)
