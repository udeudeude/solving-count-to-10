"""H417: retrospective exact *team-switch distance* under original STANDARD rules.

Uses actual opponents' hidden cards ONLY AFTER a game as an omniscient
diagnostic. This is NOT a playable decision rule. The real champion receives
only its own hand, public attributable plays, seat number and random stream.
"""
import argparse
import json
from collections import Counter
from itertools import product
from random import Random

from anonymous_terminal_standard import CUT, advance
from final_round_reservation import independent_replay
from game import deal, play
from standard_champions import champion_standard

STARTS = {
    4: (20405740000, 20405741000),
    5: (20405750000, 20405751000),
    6: (20405760000, 20405761000),
}
GAMES = 300
EXPECTED_HANDS = {4: (2, 2, 1, 1), 5: (2,) * 5, 6: (2,) * 6}

def exact_tail_win(players, target, hands, choices):
    """Independent, explicitly simultaneous physical terminal oracle."""
    if len(hands) != players or len(choices) != players:
        raise ValueError("wrong seats")
    for hand, chosen in zip(hands, choices):
        if chosen not in hand:
            raise ValueError("physically unavailable rank")
    counts = Counter(choices)
    after = target
    while after <= 10 and counts[after] == 1:
        after += 1
    if after > 10:
        return True
    if players == 4:
        return False
    if players not in (5, 6) or any(len(h) != 2 for h in hands):
        raise ValueError("invalid terminal geometry")
    final = Counter()
    for hand, chosen in zip(hands, choices):
        left = list(hand)
        left.remove(chosen)
        assert len(left) == 1
        final[left[0]] += 1
    while after <= 10 and final[after] == 1:
        after += 1
    return after > 10

def oracle_radius(players, target, hands, incumbent):
    """Exhaustive coordination budget required to repair a fixed prefix."""
    if players not in EXPECTED_HANDS or tuple(map(len, hands)) != EXPECTED_HANDS[players]:
        raise ValueError("not a legal penultimate full-row state")
    if len(incumbent) != players or any(a not in h for a, h in zip(incumbent, hands)):
        raise ValueError("incumbent action not physically legal")
    wins = 0
    min_distance = None
    near = None
    total = 0
    for actions in product(*(sorted(set(h)) for h in hands)):
        total += 1
        if not exact_tail_win(players, target, hands, actions):
            continue
        wins += 1
        dist = sum(a != b for a, b in zip(incumbent, actions))
        if min_distance is None or dist < min_distance:
            min_distance, near = dist, actions
    assert total <= {4: 4, 5: 32, 6: 64}[players]
    assert (min_distance is None) == (wins == 0)
    return dict(options=total, winning_options=wins,
                minimum_joint_switches=min_distance,
                nearest_joint_action=near)

def audit_one(players, seed):
    actual = deal(players, Random(seed))
    assert Counter(v for h in actual for v in h) == Counter({v: 3 for v in range(1, 11)})
    lengths = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}[players]
    assert tuple(map(len, actual)) == lengths
    won, history = play(actual, champion_standard(players),
                        Random(seed + 10000000), cards_per_turn=1, trace=True)
    assert (independent_replay(actual, history) > 10) == won
    assert len(history) <= {4: 7, 5: 6, 6: 5}[players]
    assert won or len(history) == {4: 7, 5: 6, 6: 5}[players]
    assert all(tuple(s for s, _ in moves) == tuple(range(players))
               for _before, moves, _after in history)
    if len(history) < CUT[players] + 1:
        assert won, "cannot lose before penultimate row under legal game"
        return dict(seed=seed, champion_won=True, already_won_before_cut=True)
    prefix = history[:CUT[players]]
    remain = [list(h) for h in actual]
    for _before, moves, _after in prefix:
        for seat, rank in moves:
            remain[seat].remove(rank)
    assert tuple(map(len, remain)) == EXPECTED_HANDS[players]
    incumbent = tuple(v for seat, v in history[CUT[players]][1])
    target = prefix[-1][2]
    assert target <= 10
    census = Counter(v for hand in remain for v in hand)
    rank_extinct = any(census[r] == 0 for r in range(target, 11))
    res = oracle_radius(players, target, remain, incumbent)
    assert (res["minimum_joint_switches"] == 0) == bool(won)
    if rank_extinct:
        assert res["winning_options"] == 0
    return dict(seed=seed, champion_won=bool(won),
                already_won_before_cut=False,
                physically_extinct=rank_extinct,
                target=target, incumbent=incumbent,
                **res)

def cohort(players, start, games=GAMES):
    if players not in STARTS or start not in STARTS[players] or not 2 <= games <= GAMES:
        raise ValueError("only preregistered development blocks")
    observed = Counter()
    flags = {k: bytearray(games) for k in
             ("champion_win", "oracle_possible", "radius_one", "radius_two_plus",
              "already_won_before_cut", "extinct")}
    witnesses = {}
    rescued_radius = Counter()
    for k in range(games):
        d = audit_one(players, start + k)
        won = d["champion_won"]
        early = d["already_won_before_cut"]
        possible = won if early else d["winning_options"] > 0
        radius = None if early else d["minimum_joint_switches"]
        extinct = False if early else d["physically_extinct"]
        flags["champion_win"][k] = int(won)
        flags["oracle_possible"][k] = int(possible)
        flags["radius_one"][k] = int(not won and radius == 1)
        flags["radius_two_plus"][k] = int(not won and radius is not None and radius >= 2)
        flags["already_won_before_cut"][k] = int(early)
        flags["extinct"][k] = int(extinct)
        observed["games"] += 1
        observed["champion_wins"] += int(won)
        observed["early_wins"] += int(early)
        observed["oracle_physically_possible"] += int(possible)
        observed["late_winnable_losses"] += int(not won and possible)
        observed["late_unwinnable_losses"] += int(not won and not possible)
        observed["extinct_losses"] += int(not won and extinct)
        observed["scheduling_impossible_losses"] += int(not won and not possible and not extinct)
        if not won and possible:
            rescued_radius[radius] += 1
            key = "radius_" + str(radius)
            if key not in witnesses:
                witnesses[key] = d
        if not won and not possible and "impossible" not in witnesses:
            witnesses["impossible"] = d
        if (k + 1) % 50 == 0:
            print("H417_PROGRESS", players, start, k + 1, flush=True)
    assert observed["games"] == (observed["champion_wins"] +
                                observed["late_winnable_losses"] +
                                observed["late_unwinnable_losses"])
    assert observed["late_winnable_losses"] == sum(rescued_radius.values())
    result = dict(experiment="H417", players=players, start=start, games=games,
        original_deck=True, full_independent_physical_replay=True,
        results=dict(observed), rescue_radii=dict(rescued_radius),
        winner_flags_hex={k: bytes(v).hex() for k, v in flags.items()},
        first_witnesses=witnesses,
        disclaimer="Offline omniscient hindsight feasibility only; no playable-policy victories added; development deals, not untouched holdouts.")
    print("H417_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--players", type=int, choices=tuple(STARTS), required=True)
    ap.add_argument("--start", type=int, required=True)
    ap.add_argument("--games", type=int, default=GAMES)
    args = ap.parse_args()
    cohort(args.players, args.start, args.games)
