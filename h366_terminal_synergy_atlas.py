"""H366: exact original-deck five/six high-order terminal coordination traps.
Also computes all-count genie-only last-two-round upper bounds, never a
playable informed policy. No actual player's hidden cards are exposed to
other players; all information about worlds is offline mathematical auditing.
"""
from collections import Counter
from itertools import product
from random import Random
from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay

WITNESSES = {
    5: {
        "private_pairs": ((2, 8), (5, 4), (1, 7), (3, 9), (10, 6)),
        "public_rows": ((1, 2, 3, 4, 6), (5, 5, 7, 7, 8),
                        (1, 2, 3, 4, 9), (6, 8, 9, 10, 10)),
        "target": 5, "losing_mask": 3, "winning_mask": 16,
        "minimum_flips": 3, "all_winning_masks": (16, 20, 21, 29),
    },
    6: {
        "private_pairs": ((2, 4), (1, 10), (9, 8),
                          (6, 5), (5, 7), (3, 6)),
        "public_rows": ((1, 2, 3, 5, 6, 7), (4, 1, 2, 3, 8, 9),
                        (4, 7, 8, 9, 10, 10)),
        "target": 5, "losing_mask": 0, "winning_mask": 60,
        "minimum_flips": 4, "all_winning_masks": (60, 61),
    },
}

def advance(target, moves):
    counts = Counter(moves)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target

def construct_physical(w):
    n = len(w["private_pairs"])
    original = [list(w["private_pairs"][i]) +
                [row[i] for row in w["public_rows"]] for i in range(n)]
    assert Counter(v for hand in original for v in hand) == Counter(
        {r: 3 for r in range(1, 11)})
    assert sorted(map(len, original)) == [30 // n] * n
    return original

def terminal_outcome(target, pairs, mask):
    current = [pair[(mask >> i) & 1] for i, pair in enumerate(pairs)]
    leftover = [pair[1 - ((mask >> i) & 1)] for i, pair in enumerate(pairs)]
    return advance(advance(target, current), leftover) > 10

def certify(w):
    hands = construct_physical(w)
    n = len(hands)
    target = 1
    for row in w["public_rows"]:
        target = advance(target, row)
    assert target == w["target"], (n, target)
    wins = tuple(m for m in range(1 << n)
                 if terminal_outcome(target, w["private_pairs"], m))
    assert wins == w["all_winning_masks"], (n, wins)
    losing = w["losing_mask"]
    assert not terminal_outcome(target, w["private_pairs"], losing)
    assert terminal_outcome(target, w["private_pairs"], w["winning_mask"])
    distance = min((losing ^ m).bit_count() for m in wins)
    assert distance == w["minimum_flips"], (n, distance)
    for changed in range(distance):
        assert not any((losing ^ m).bit_count() == changed for m in wins)

    # Public precommitted round/seat charter. Every invocation is given only
    # own remaining hand, current target, attributable public history and seat.
    # The example is a constructed original deal, NOT a universal game policy.
    def make_policy(mask):
        def policy(hand, present_target, history, seat, rng):
            round_index = len(history)
            if round_index < len(w["public_rows"]):
                desired = w["public_rows"][round_index][seat]
            elif round_index == len(w["public_rows"]):
                desired = w["private_pairs"][seat][(mask >> seat) & 1]
            else:
                desired = w["private_pairs"][seat][1 - ((mask >> seat) & 1)]
            return desired if desired in hand else min(hand)
        return policy

    summary = {}
    for label, mask in (("baseline", losing), ("winning", w["winning_mask"])):
        won, history = play(hands, make_policy(mask), Random(0),
                            trace=True, cards_per_turn=1)
        assert (independent_replay(hands, history) > 10) == won
        assert won == (label == "winning")
        assert len(history) == len(w["public_rows"]) + 2
        assert tuple(tuple(v for _p, v in row[1]) for row in history[
            :len(w["public_rows"])]) == w["public_rows"]
        summary[label] = {"won": won, "targets": tuple(
            (r[0], r[2]) for r in history),
            "last_two": tuple(tuple(v for _p, v in r[1])
                              for r in history[-2:])}
    return {"players": n, "winning_profiles": len(wins),
            "all_profiles": 1 << n, "minimum_joint_changes": distance,
            "baseline": summary["baseline"], "winning": summary["winning"]}

def oracle_two_rounds(residual, target, baseline_next):
    """Full-hand offline counterfactual. NEVER call this in a live policy.

    FOUR original after five rows has 3/3/2/2 remaining; only TWO rows
    may be played, so the two long seats finish with one UNUSED card each.
    FIVE/SIX have exactly two cards per seat remaining.
    """
    n = len(residual)
    assert n in (4, 5, 6)
    assert sorted(map(len, residual)) == (
        [2, 2, 3, 3] if n == 4 else [2] * n)
    best = n + 1
    for choices in product(*(sorted(set(h)) for h in residual)):
        mid = advance(target, choices)
        distance = sum(a != b for a, b in zip(choices, baseline_next))
        if mid > 10:
            best = min(best, distance)
            continue
        remaining = [list(h) for h in residual]
        for i, value in enumerate(choices):
            remaining[i].remove(value)
        for last in product(*(sorted(set(h)) for h in remaining)):
            if advance(mid, last) > 10:
                best = min(best, distance)
                break
    return None if best == n + 1 else best

def original_deal_atlas(players, start, count):
    """Matched real champion prefixes; omniscient headroom is not achievable."""
    assert players in (4, 5, 6) and 0 < count <= 1000
    rounds = {4: 7, 5: 6, 6: 5}[players]
    cutoff = rounds - 2
    tally = Counter()
    witnesses = {}
    policy = champion_standard(players)
    for k in range(count):
        seed = start + k
        physical = deal(players, Random(seed))
        won, hist = play(physical, policy, Random(seed + 7500000),
                         trace=True, cards_per_turn=1)
        assert (independent_replay(physical, hist) > 10) == won
        assert len(hist) <= rounds
        if not won:
            assert len(hist) == rounds
        tally["actual_wins"] += won
        if len(hist) < cutoff + 1:
            assert won
            tally["already_won_before_tail"] += 1
            continue
        prefix = hist[:cutoff]
        remaining = [list(h) for h in physical]
        for _before, moves, _after in prefix:
            for seat, value in moves:
                remaining[seat].remove(value)
        baseline_next = tuple(v for seat, v in hist[cutoff][1])
        assert tuple(seat for seat, _v in hist[cutoff][1]) == tuple(
            range(players))
        distance = oracle_two_rounds(remaining, prefix[-1][2],
                                     baseline_next)
        tally["investigated"] += 1
        if distance is not None:
            tally["oracle_possible"] += 1
            if not won:
                tally["genie_only_rescues"] += 1
                tally["minimum_changed_first_tail_seats_%d" % distance] += 1
                witnesses.setdefault("genie_only_rescue", seed)
                if distance >= 3:
                    witnesses.setdefault("three_plus_changes", seed)
        else:
            tally["oracle_impossible"] += 1
            assert not won
            witnesses.setdefault("oracle_impossible", seed)
    return {"players": players, "start": start, "games": count,
            "stats": dict(sorted(tally.items())), "witness_seeds": witnesses,
            "warning": "oracle uses actual hidden hands offline and is NOT playable"}

if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit", type=int, default=0,
                        help="fresh original development deals per count")
    parser.add_argument("--offset", type=int, default=0,
                        help="nonoverlapping original seed block offset")
    args = parser.parse_args()
    print(json.dumps({"H366_constructions": [certify(WITNESSES[n])
                       for n in (5, 6)]}, sort_keys=True), flush=True)
    if args.audit:
        for n, seed in ((4, 20243660000), (5, 20253660000),
                        (6, 20263660000)):
            print(json.dumps(original_deal_atlas(n, seed + args.offset, args.audit),
                             sort_keys=True), flush=True)
