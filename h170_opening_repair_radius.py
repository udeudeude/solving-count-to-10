"""H170: exact retrospective opening repair radius for FOUR/FIVE/SIX STANDARD.

All candidate deviations are OFFLINE counterfactuals using the full physical
deal. They are NOT playable policies or evidence of possible post-deal
communication. Every subsequent baseline action is recomputed from its own
hand and the newly visible public history, without accessing opponents' hands.
"""
import argparse
from collections import Counter
from itertools import combinations
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h134_prefix_ceiling_standard import CUT, advance, omniscient_two_rounds
from h150_fanout_prefix_ceiling import fatal_public_rank, opening_only
from standard_champions import champion_standard


def modified_prefix(physical, players, policy, changes=()):
    """Recompute legal simultaneous turns, with explicit offline overrides.

    changes: ((round_index, seat, value), ...). All other decisions use the
    original fixed champion rule, now conditioned on the changed public past.
    """
    if players not in CUT or len(physical) != players:
        raise ValueError("FOUR/FIVE/SIX STANDARD only")
    change_map = {(r, s): v for r, s, v in changes}
    if len(change_map) != len(changes) or any(
        not 0 <= r < CUT[players] or not 0 <= s < players
        for r, s in change_map
    ):
        raise ValueError("invalid or duplicate override")
    residual = [list(hand) for hand in physical]
    target, history = 1, []
    applied = set()
    for round_index in range(CUT[players]):
        if target > 10:
            break
        actions = []
        for seat, hand in enumerate(residual):
            if not hand:
                continue
            normal = policy(tuple(hand), target, tuple(history), seat, Random(0))
            value = change_map.get((round_index, seat), normal)
            if not isinstance(value, int) or value not in hand:
                raise ValueError(("nonphysical override", round_index, seat, value))
            actions.append((seat, value))
            if (round_index, seat) in change_map:
                applied.add((round_index, seat))
        assert len(actions) == players, "all opening seats must be active"
        for seat, value in actions:
            residual[seat].remove(value)
        after = advance(target, (v for _s, v in actions))
        history.append((target, tuple(actions), after))
        target = after
    if applied != set(change_map):
        raise ValueError("attempt to override a round after early victory")
    return target, tuple(history), tuple(tuple(h) for h in residual)


def available_at_round(physical, baseline_history):
    """Original private menus at each observed baseline simultaneous turn."""
    remaining = [list(hand) for hand in physical]
    for round_index, (_target, moves, _after) in enumerate(baseline_history):
        yield round_index, tuple(tuple(sorted(set(h))) for h in remaining)
        for seat, value in moves:
            remaining[seat].remove(value)


def opening_is_possible(state):
    target, history, residual = state
    if fatal_public_rank(target, history):
        return False
    return omniscient_two_rounds(target, residual)


def single_repair(physical, players, policy, baseline):
    """Exact radius-one search across EVERY executed opening round and seat.

    The terminal feasibility oracle may inspect the physical residual hands;
    it never influences the live policy. Stop upon one repair, because the
    question is existence rather than counting all possible repairs.
    """
    trials = 0
    for rnd, menus in available_at_round(physical, baseline[1]):
        target, moves, _after = baseline[1][rnd]
        used = dict(moves)
        for seat in range(players):
            for card in menus[seat]:
                if card == used[seat]:
                    continue
                trial = modified_prefix(
                    physical, players, policy, ((rnd, seat, card),))
                trials += 1
                if opening_is_possible(trial):
                    return (rnd, seat, used[seat], card), trials, trial
    return None, trials, None


def first_round_pair_repair(physical, players, policy, baseline):
    """Exact search of TWO different seats changing their FIRST-round cards.

    Called only when the entire radius-one search is negative. Thus any
    successful witness is a genuine two-action opening repair relative to
    the fixed champion response policy, though not a playable strategy.
    """
    if not baseline[1]:
        return None, 0, None
    used = dict(baseline[1][0][1])
    menus = [sorted(set(h)) for h in physical]
    trials = 0
    for a, b in combinations(range(players), 2):
        for x in menus[a]:
            if x == used[a]:
                continue
            for y in menus[b]:
                if y == used[b]:
                    continue
                trial = modified_prefix(
                    physical, players, policy, ((0, a, x), (0, b, y)))
                trials += 1
                if opening_is_possible(trial):
                    return (a, used[a], x, b, used[b], y), trials, trial
    return None, trials, None


def source_replay(physical, players, policy, changes, expected):
    """Separate original game engine verifies counterfactual public prefix."""
    mapping = {(r, s): v for r, s, v in changes}
    def changed(hand, target, history, seat, rng):
        # Counterfactual opening histories are intentionally OUTSIDE the
        # champion's frozen posterior support. Never run that planner on
        # incompatible evidence: a legal anonymous terminal suffices here.
        if len(history) >= CUT[players]:
            return min(hand)
        original = policy(hand, target, history, seat, rng)
        return mapping.get((len(history), seat), original)
    won, trace = play(
        physical, changed, Random(1), trace=True, cards_per_turn=1)
    assert trace[:len(expected[1])] == expected[1]
    assert (independent_replay(physical, trace) > 10) == won
    assert tuple(map(len, physical)) == (
        (8, 8, 7, 7) if players == 4 else (30//players,)*players)
    for round_index, (_t, moves, _end) in enumerate(trace):
        assert tuple(seat for seat, _v in moves) == tuple(
            seat for seat, hand in enumerate(physical)
            if len(hand) > round_index)
    assert not won or opening_is_possible(expected)


def cohort(players, start, n, audit=4, pair_cap=24):
    if players not in CUT or n < 2 or audit < 0 or pair_cap < 0:
        raise ValueError("FOUR/FIVE/SIX, n >= 2, nonnegative audit/cap")
    policy = champion_standard(players)
    counts = Counter()
    witnesses = {}
    for i in range(n):
        seed = start + i
        physical = deal(players, Random(seed))
        baseline = modified_prefix(physical, players, policy)
        assert baseline == opening_only(physical, players, policy)
        base_possible = opening_is_possible(baseline)
        counts["deals"] += 1
        counts["opening_feasible"] += int(base_possible)
        counts["opening_infeasible"] += int(not base_possible)
        counts["public_fatal"] += int(fatal_public_rank(*baseline[:2]))
        if i < audit:
            source_replay(physical, players, policy, (), baseline)
        if base_possible:
            continue
        single, evaluated, revised = single_repair(
            physical, players, policy, baseline)
        counts["one_action_evaluations"] += evaluated
        if single is not None:
            r, s, old, new = single
            counts["one_action_rescuable"] += 1
            counts["first_repair_round_" + str(r+1)] += 1
            category = ("yield_target" if old == baseline[1][r][0]
                        else "play_target" if new == baseline[1][r][0]
                        else "other")
            counts["one_action_" + category] += 1
            if "one_action" not in witnesses:
                witnesses["one_action"] = (seed, single)
                source_replay(physical, players, policy,
                              ((r, s, new),), revised)
        else:
            counts["single_unrepairable"] += 1
            if counts["pair_probed"] < pair_cap:
                counts["pair_probed"] += 1
                pair, pair_trials, pair_state = first_round_pair_repair(
                    physical, players, policy, baseline)
                counts["two_action_evaluations"] += pair_trials
                if pair is not None:
                    counts["pair_rescuable"] += 1
                    if "pair_only" not in witnesses:
                        witnesses["pair_only"] = (seed, pair)
                        a, _old_a, x, b, _old_b, y = pair
                        source_replay(
                            physical, players, policy,
                            ((0, a, x), (0, b, y)), pair_state)
                else:
                    counts["pair_unrepairable"] += 1
                    witnesses.setdefault("pair_unrepairable", seed)
        if (i+1) % 100 == 0:
            print("H170_PROGRESS", players, start, i+1, dict(counts),
                  flush=True)
    assert counts["opening_feasible"] + counts["opening_infeasible"] == n
    assert counts["one_action_rescuable"] + counts["single_unrepairable"] == (
        counts["opening_infeasible"])
    assert counts["pair_rescuable"] + counts["pair_unrepairable"] == (
        counts["pair_probed"])
    print("H170_REPAIR", players, start, n,
          "counts", dict(counts), "witnesses", witnesses, flush=True)
    return counts, witnesses


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("players", type=int, choices=(4, 5, 6))
    ap.add_argument("start", type=int)
    ap.add_argument("count", type=int)
    ap.add_argument("--audit", type=int, default=4)
    ap.add_argument("--pair-cap", type=int, default=24)
    a = ap.parse_args()
    cohort(a.players, a.start, a.count, a.audit, a.pair_cap)
