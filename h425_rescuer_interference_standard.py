"""H425: exact OFFLINE interference between independently successful penultimate repairs.

This is a retrospective physical-hand oracle, NEVER a playable policy.
Uses disjoint prospective original-deck seeds, full champion replay, and an
independently implemented exhaustive terminal evaluator. Four has seven
complete rounds and no eighth action. All early rounds remain original.
"""
import argparse
import json
from collections import Counter
from itertools import combinations, product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h421_pivotality_census_standard import CUT, ROUNDS, tail_win

STARTS = {4: (20406040000, 20406041000),
          5: (20406050000, 20406051000),
          6: (20406060000, 20406061000)}
GAMES = 300


def independently_advance(target, cards):
    c = Counter(cards)
    while target <= 10 and c[target] == 1:
        target += 1
    return target


def independent_tail(players, target, hands, first):
    """A deliberately separate oracle, not a call into H421/H417."""
    if len(first) != players or len(hands) != players:
        raise ValueError("wrong seat count")
    needed = (3, 3, 2, 2) if players == 4 else (2,) * players
    if tuple(map(len, hands)) != needed:
        raise ValueError("wrong penultimate hand sizes")
    remaining = [list(h) for h in hands]
    for hand, card in zip(remaining, first):
        if card not in hand:
            raise ValueError("card absent")
        hand.remove(card)
    after = independently_advance(target, first)
    if after > 10:
        return True
    if players == 4:
        return any(independently_advance(after, last) > 10
                   for last in product(*(sorted(set(h)) for h in remaining)))
    return independently_advance(after, [h[0] for h in remaining]) > 10


def inspect(players, seed):
    """Reconstruct true unplayed cards only AFTER champion's physical game."""
    original = deal(players, Random(seed))
    sizes = (8, 8, 7, 7) if players == 4 else (30 // players,) * players
    assert tuple(map(len, original)) == sizes
    assert Counter(v for h in original for v in h) == Counter({v: 3 for v in range(1, 11)})
    won, history = play(original, champion_standard(players),
                        Random(seed + 10000000), cards_per_turn=1, trace=True)
    assert (independent_replay(original, history) > 10) == won
    assert len(history) <= ROUNDS[players]
    assert won or len(history) == ROUNDS[players]
    assert all(tuple(p for p, _v in moves) == tuple(range(players))
               for _before, moves, _after in history)
    if won:
        return dict(seed=seed, won=True)
    cut = CUT[players]
    assert len(history) >= cut + 1
    prefix = history[:cut]
    hands = [list(h) for h in original]
    for _before, moves, _after in prefix:
        for seat, value in moves:
            hands[seat].remove(value)
    target = prefix[-1][2]
    incumbent = tuple(v for _s, v in history[cut][1])
    post_feasible = independent_tail(players, target, hands, incumbent)
    # FOUR may lose at the seventh row despite an already winning
    # possible seventh-row schedule following exactly its sixth action.
    # Those are FINAL-choice failures, not penultimate rescue problems.
    assert not post_feasible or players == 4
    options = tuple(tuple(sorted(set(h))) for h in hands)

    # Cross-check the independent oracle against H421 on EVERY physical
    # joint first-round action, not just the selected successful examples.
    possible = False
    min_radius = None
    for first in product(*options):
        ours = independent_tail(players, target, hands, first)
        assert ours == tail_win(players, target, hands, first)
        if ours:
            possible = True
            distance = sum(x != y for x, y in zip(first, incumbent))
            min_radius = distance if min_radius is None else min(min_radius, distance)
    assert min_radius is None or min_radius >= 0
    assert (min_radius == 0) == post_feasible
    if post_feasible:
        return dict(seed=seed, won=False, oracle=True,
                    min_radius=0, terminal_only=True, rescuers=0,
                    winning_unilateral_actions=0, pairs={}, witness=None)

    flips = {}
    for seat, choices in enumerate(options):
        f = []
        for candidate in choices:
            if candidate == incumbent[seat]:
                continue
            first = list(incumbent)
            first[seat] = candidate
            if independent_tail(players, target, hands, first):
                f.append(candidate)
        if f:
            flips[seat] = tuple(f)
    assert bool(flips) == (min_radius == 1)
    pairs = Counter()
    witness = None
    for a, b in combinations(sorted(flips), 2):
        for va, vb in product(flips[a], flips[b]):
            first = list(incumbent)
            first[a], first[b] = va, vb
            same_rank = va == vb
            success = independent_tail(players, target, hands, first)
            pairs["trials"] += 1
            pairs["compatible" if success else "interference"] += 1
            pairs["same_rank_compatible" if success and same_rank else
                  "same_rank_interference" if same_rank else
                  "distinct_rank_compatible" if success else
                  "distinct_rank_interference"] += 1
            if not success and witness is None:
                witness = dict(seed=seed, target=target, players=players,
                    incumbent=incumbent, original=original, prefix=prefix,
                    remaining=hands, seats=(a, b),
                    individually_winning=(va, vb), combined=tuple(first),
                    same_rank=same_rank)
    return dict(seed=seed, won=False, oracle=possible,
                min_radius=min_radius, terminal_only=False, rescuers=len(flips),
                winning_unilateral_actions=sum(map(len, flips.values())),
                pairs=dict(pairs), witness=witness)


def cohort(players, start, games=GAMES):
    if players not in STARTS or start not in STARTS[players] or not 2 <= games <= GAMES:
        raise ValueError("unfrozen count or seed")
    counts = Counter()
    flags = {k: bytearray(games) for k in
             ("champion", "oracle", "one_seat", "multi_rescuer",
              "interference", "distinct_interference", "terminal_only")}
    first_witness = None
    for i in range(games):
        outcome = inspect(players, start + i)
        win = outcome["won"]
        oracle = win or outcome["oracle"]
        one = not win and outcome["min_radius"] == 1
        multi = one and outcome["rescuers"] >= 2
        p = outcome.get("pairs", {})
        flags["terminal_only"][i] = int(not win and outcome["min_radius"] == 0)
        flags["champion"][i] = int(win)
        flags["oracle"][i] = int(oracle)
        flags["one_seat"][i] = int(one)
        flags["multi_rescuer"][i] = int(multi)
        flags["interference"][i] = int(p.get("interference", 0) > 0)
        flags["distinct_interference"][i] = int(p.get("distinct_rank_interference", 0) > 0)
        counts["games"] += 1
        counts["champion_wins"] += int(win)
        counts["oracle_possible"] += int(oracle)
        counts["one_seat_rescuable_losses"] += int(one)
        counts["terminal_only_losing"] += int(not win and outcome["min_radius"] == 0)
        counts["multi_rescuer_losses"] += int(multi)
        counts["two_plus_only_losses"] += int(not win and outcome["min_radius"] is not None and outcome["min_radius"] >= 2)
        counts["impossible_losses"] += int(not oracle)
        counts["interference_games"] += int(p.get("interference", 0) > 0)
        counts["distinct_interference_games"] += int(p.get("distinct_rank_interference", 0) > 0)
        for key, value in p.items():
            counts["pair_"+key] += value
        if first_witness is None and outcome.get("witness"):
            first_witness = outcome["witness"]
        if (i + 1) % 50 == 0:
            print("H425_PROGRESS", players, start, i + 1, flush=True)
    assert counts["games"] == games
    assert counts["oracle_possible"] >= counts["champion_wins"] + counts["one_seat_rescuable_losses"]
    assert (counts["champion_wins"] + counts["terminal_only_losing"] +
            counts["one_seat_rescuable_losses"] + counts["two_plus_only_losses"] +
            counts["impossible_losses"] == games)
    assert counts["multi_rescuer_losses"] >= counts["interference_games"]
    assert counts["pair_trials"] == counts["pair_compatible"] + counts["pair_interference"]
    assert counts["pair_interference"] == (counts["pair_same_rank_interference"] +
                                            counts["pair_distinct_rank_interference"])
    out = dict(experiment="H425", players=players, start=start, games=games,
               frozen_primary_original_decks=True, replay_all_champion_games=True,
               independently_crosschecked_all_joint_actions=True,
               counts=dict(counts),
               flags_hex={k:bytes(v).hex() for k,v in flags.items()},
               first_interference_witness=first_witness,
               note="True private hands used ONLY offline after champion play. H425 is a retrospective diagnostic; no playable gains or virgin holdouts.")
    print("H425_COMPLETE " + json.dumps(out, sort_keys=True), flush=True)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    ap.add_argument("--start", type=int, required=True)
    ap.add_argument("--games", type=int, default=GAMES)
    args = ap.parse_args()
    cohort(args.players, args.start, args.games)
