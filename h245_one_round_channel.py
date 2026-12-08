"""H245: pre-deadline one-turn obsolete signals: post-game ORIGINAL census.

No challenger policy is installed. Only already-completed champion traces are
audited using private residuals. The local counterfactual certificate freezes
other seats' actions; it is NOT an end-to-end signaling policy or posterior.
"""
import argparse
import json
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay

SIZES = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}
STARTS = {4: (1745400000, 1746400000),
          5: (1745500000, 1746500000),
          6: (1745600000, 1746600000)}
MAX_GAMES = {4: 300, 5: 300, 6: 400}


def advance(target, moves):
    count = Counter(moves)
    while target <= 10 and count[target] == 1:
        target += 1
    return target


def remaining_after(hands, prefix):
    remaining = [list(hand) for hand in hands]
    for _before, moves, _after in prefix:
        for seat, value in moves:
            remaining[seat].remove(value)
    return remaining


def private_monopolies(own, spent, target):
    count = Counter(own)
    return tuple(rank for rank in range(target, 11)
                 if count[rank] > 0 and count[rank]+spent[rank] == 3)


def policy_blind_reference(sizes):
    """Exact uniform remaining-slot geometry, NOT champion-conditioned odds.

    First public round contained exactly one 1 and one 2. Enumerate all ways
    to locate the two residual physical ones and twos among unplayed slots.
    """
    labels = tuple(seat for seat, length in enumerate(sizes)
                   for _ in range(length-1))
    n = len(labels)
    total = positive = 0
    for positions_1 in combinations(range(n), 2):
        s1 = {labels[i] for i in positions_1}
        used = set(positions_1)
        for positions_2 in combinations((i for i in range(n)
                                          if i not in used), 2):
            total += 1
            if s1.intersection(labels[i] for i in positions_2):
                positive += 1
    return positive, total


def one_seat_formula_six():
    return (1 - 2*comb(22, 4)/comb(24, 4)
            + comb(20, 4)/comb(24, 4))


def audit_free_obsolete_substitution(hands, history, round_no, seat, other):
    """Replay an alternative one-round junk choice, compensating later if used.

    A future FIRST use of the substituted-in obsolete card is changed to the
    card originally spent. This produces a legal original-deal history with
    identical public targets for the FIXED actions of every other seat.
    """
    before, row, _after = history[round_no]
    original = dict(row)[seat]
    if not (original < before and other < before and other != original):
        raise AssertionError("counterfactual is not an obsolete alternative")
    seen_later = False
    modified = []
    for r, (target, moves, after) in enumerate(history):
        newrow = []
        for actor, value in moves:
            if actor == seat and r == round_no:
                value = other
            elif actor == seat and r > round_no and not seen_later and value == other:
                value = original
                seen_later = True
            newrow.append((actor, value))
        if advance(target, (v for _s, v in newrow)) != after:
            raise AssertionError("counterfactual counting target changed")
        modified.append((target, tuple(newrow), after))
    if independent_replay(hands, tuple(modified)) != independent_replay(hands, history):
        raise AssertionError("physical original-deal replay changed winner")
    return bool(seen_later)


def inspect(players, hands, history, won):
    if players not in SIZES or tuple(map(len, hands)) != SIZES[players]:
        raise AssertionError("invalid original STANDARD hand sizes")
    if Counter(value for hand in hands for value in hand) != Counter({v:3 for v in range(1,11)}):
        raise AssertionError("invalid original physical deck")
    if bool(independent_replay(hands, history) > 10) != bool(won):
        raise AssertionError("independent replay diverges from original engine")
    target = 1
    for r, (before, moves, after) in enumerate(history):
        if before != target or advance(target, (v for _s, v in moves)) != after:
            raise AssertionError("broken original singleton transition")
        if tuple(s for s, _v in moves) != tuple(
                s for s, length in enumerate(SIZES[players]) if length > r):
            raise AssertionError("wrong simultaneous active seat schedule")
        target = after

    deadline = max(SIZES[players])-3
    stats = Counter(games=1, actual_wins=int(won))
    first = {}
    flags = set()
    if len(history) <= deadline:
        stats["games_ended_by_deadline"] += 1
    if len(history) > 0 and history[0][2] >= 3:
        flags.add("first_round_reached_3")
    if len(history) > 0 and history[0][2] == 3:
        flags.add("first_round_exactly_3")

    for r in range(min(deadline, len(history))):
        before, row, _after = history[r]
        own_hands = remaining_after(hands, history[:r])
        spent = Counter(v for _t, actions, _a in history[:r] for _s,v in actions)
        for seat, played in row:
            own = own_hands[seat]
            if played not in own:
                raise AssertionError("actual play not in own hand")
            obsolete = sorted({v for v in own if v < before})
            monopoly = private_monopolies(own, spent, before)
            can = len(obsolete) >= 2
            free = can and played < before
            parity = can and any(v%2==0 for v in obsolete) and any(
                v%2==1 for v in obsolete)
            if can:
                flags.add("early_candidate")
                stats["early_candidate_seats"] += 1
                stats[f"round_{r}_candidate_seats"] += 1
                first.setdefault("early_candidate", (r, seat, before, tuple(obsolete)))
            if parity:
                stats["early_parity_decodable_seats"] += 1
                flags.add("early_parity_decodable")
            if free:
                flags.add("early_free")
                stats["early_free_seats"] += 1
                first.setdefault("early_free", (r, seat, before, tuple(obsolete)))
                for alternative in obsolete:
                    if alternative == played:
                        continue
                    seen = audit_free_obsolete_substitution(
                        hands, history, r, seat, alternative)
                    stats["fully_replayed_free_counterfactuals"] += 1
                    stats["later_compensating_swap"] += int(seen)
                if 10 in own:
                    flags.add("early_free_sender_10")
                    stats["early_free_sender_10_seats"] += 1
                if monopoly:
                    flags.add("early_free_sender_monopoly")
                    stats["early_free_sender_monopoly_seats"] += 1
                if any((v-1+r)%players == seat for v in monopoly):
                    flags.add("early_free_rotating_monopoly")
            if r == 1:
                if can:
                    flags.add("round1_candidate")
                if free:
                    flags.add("round1_free")
                if can and {1,2}.issubset(obsolete):
                    flags.add("round1_pair_1_2")
                if before == 3:
                    stats["target3_active_seat_rounds"] += 1
                    if can:
                        stats["target3_candidate_seats"] += 1
                    if played in (1,2):
                        stats["target3_public_1_2_actions"] += 1
                        if not {1,2}.issubset(obsolete):
                            stats["target3_mimic_without_pair"] += 1
                            flags.add("target3_mimic")
            if r == 0 and can:
                raise AssertionError("impossible obsolete channel on initial target 1")

    if players == 6 and "early_candidate" in flags:
        assert "round1_candidate" in flags
    if players == 6 and "early_free" in flags:
        assert "round1_free" in flags
    for flag in flags:
        stats[f"games_{flag}"] += 1
        stats[f"{'winning' if won else 'losing'}_{flag}"] += 1
    return stats, first


def cohort(players, start, n):
    if players not in STARTS or start not in STARTS[players] or not 2 <= n <= MAX_GAMES[players]:
        raise ValueError("unregistered count, cohort seed or count")
    stats = Counter()
    witnesses = {}
    for k in range(n):
        seed = start + k
        hands = deal(players, Random(seed))
        won, history = play(hands, champion_standard(players),
                            Random(seed+10000000), trace=True, cards_per_turn=1)
        updates, first = inspect(players, hands, history, won)
        stats.update(updates)
        for key, detail in first.items():
            witnesses.setdefault(key, dict(seed=seed, round=detail[0],
                                           seat=detail[1], target=detail[2],
                                           obsolete=list(detail[3])))
        if (k+1)%50 == 0:
            print("H245_PROGRESS", players, start, k+1, flush=True)
    if stats["games"] != n:
        raise AssertionError("lost a game")
    if stats["games_early_free"] > stats["games_early_candidate"]:
        raise AssertionError("free capacity exceeds candidate capacity")
    out = dict(players=players, start=start, games=n,
               counts=dict(sorted(stats.items())), first_witnesses=witnesses)
    print("H245_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4,5,6))
    parser.add_argument("start", type=int)
    parser.add_argument("games", type=int)
    args = parser.parse_args()
    cohort(args.players,args.start,args.games)
