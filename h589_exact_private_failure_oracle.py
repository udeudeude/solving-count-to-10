"""H589: exact *offline* perfect-information suffix oracle for STANDARD 4/5/6.

Can an independently verified legal H588 first-deviation prefix be rescued by
arbitrary future coordination? This oracle receives all residual hands ONLY in
postgame analysis. It must never be imported into a live hidden-hand policy.

Completeness: every win assigns each still-needed rank a counting row and
actual holder; these rows are nondecreasing, each row has at most one reserved
rank per seat, and all other cards avoid that rank's designated row. Conversely
a matching of all residual seat-row slots constructs a win. Stalled counting
rows and FOUR's two unused cards are admitted.
"""
import argparse
import json
from collections import Counter
from itertools import combinations_with_replacement, product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h588_self_occlusion_guard import H588Guard, first_change_certificate, residual


def advance(target, row, top_rank=10):
    counts = Counter(row)
    while target <= top_rank and counts[target] == 1:
        target += 1
    return target


def exact_suffix(hands, target, rounds, top_rank=10, statistics=None):
    """Return full round-by-round physical witness or None if impossible.

    Computes an EXACT mathematical decision, not a Monte Carlo rollout.
    Each seat plays one card in every remaining legal round. Extra cards in
    seats 0 and 1 of FOUR are permitted to remain unused.
    """
    hands = tuple(tuple(hand) for hand in hands)
    n = len(hands)
    assert 1 <= target <= top_rank + 1 and rounds >= 0
    assert all(1 <= v <= top_rank for h in hands for v in h)
    if statistics is not None:
        statistics.clear()
        statistics.update(time_words=0, owner_leaves=0)
    if target > top_rank:
        return ()
    if rounds == 0 or any(len(h) < rounds for h in hands):
        return None
    stocks = [Counter(h) for h in hands]
    for rank in range(target, top_rank + 1):
        if not any(stock[rank] for stock in stocks):
            return None
    if top_rank - target + 1 > n * rounds:
        return None

    ranks = list(range(target, top_rank + 1))
    possible_owners = {v: tuple(s for s in range(n) if stocks[s][v])
                       for v in ranks}

    def construct(times, designated):
        rows = [[None] * n for _ in range(rounds)]
        for row, seat, rank in designated:
            if rows[row][seat] is not None:
                return None
            rows[row][seat] = rank
        # Match each seat's free rows to distinct physical cards. Every
        # unreserved card of a future rank forbids only its counting row.
        for seat in range(n):
            remaining = stocks[seat].copy()
            for row in range(rounds):
                rank = rows[row][seat]
                if rank is not None:
                    remaining[rank] -= 1
                    if remaining[rank] < 0:
                        return None
            free = [row for row in range(rounds) if rows[row][seat] is None]
            cards = sorted(remaining.elements())
            if len(cards) < len(free):
                return None
            matched = [-1] * len(cards)

            def augment(row, seen):
                for idx, value in enumerate(cards):
                    if idx in seen:
                        continue
                    if value >= target and times[value - target] == row:
                        continue
                    seen.add(idx)
                    if matched[idx] < 0 or augment(matched[idx], seen):
                        matched[idx] = row
                        return True
                return False

            if not all(augment(row, set()) for row in free):
                return None
            for idx, row in enumerate(matched):
                if row >= 0:
                    assert rows[row][seat] is None
                    rows[row][seat] = cards[idx]

        out = tuple(tuple(row) for row in rows)
        assert all(all(v is not None for v in row) for row in out)
        used = [Counter(out[r][s] for r in range(rounds))
                for s in range(n)]
        assert all(not (used[s] - stocks[s]) for s in range(n))
        t = target
        for row in out:
            t = advance(t, row, top_rank)
        if t <= top_rank:
            raise AssertionError("Constructed counting appointments failed")
        return out

    for times in combinations_with_replacement(range(rounds), len(ranks)):
        row_groups = Counter(times)
        if max(row_groups.values()) > n:
            continue
        if statistics is not None:
            statistics["time_words"] += 1
        seat_row = [[False] * rounds for _ in range(n)]
        designated = []

        def search(pos):
            if pos == len(ranks):
                if statistics is not None:
                    statistics["owner_leaves"] += 1
                return construct(times, designated)
            rank, row = ranks[pos], times[pos]
            for seat in possible_owners[rank]:
                if seat_row[seat][row]:
                    continue
                seat_row[seat][row] = True
                designated.append((row, seat, rank))
                candidate = search(pos + 1)
                if candidate is not None:
                    return candidate
                designated.pop()
                seat_row[seat][row] = False
            return None

        winning = search(0)
        if winning is not None:
            return winning
    return None


def brute_tiny(hands, target, rounds, top_rank):
    """Independent fully enumerated reference, for skeptical tiny-world tests."""
    if target > top_rank:
        return True
    if rounds == 0 or any(len(h) < rounds for h in hands):
        return False
    for row in product(*(sorted(set(h)) for h in hands)):
        t = advance(target, row, top_rank)
        if t > top_rank:
            return True
        new = [list(h) for h in hands]
        for seat, rank in enumerate(row):
            new[seat].remove(rank)
        if brute_tiny(tuple(tuple(h) for h in new), t, rounds - 1, top_rank):
            return True
    return False


def independent_witness(original, prefix, rows):
    """Reconstruct and replay postgame mathematical rows with actual owners."""
    history = list(prefix)
    t = history[-1][2] if history else 1
    for row in rows:
        if t > 10:
            break
        next_t = advance(t, row)
        history.append((t, tuple(enumerate(row)), next_t))
        t = next_t
    assert t > 10
    assert independent_replay(original, tuple(history)) > 10
    return tuple(history)


def audit_count(players, first_seed, games=300):
    assert players in (4, 5, 6)
    all_rounds = {4: 7, 5: 6, 6: 5}[players]
    counts = Counter()
    examples = {}
    cases = []
    for k in range(games):
        seed = first_seed + k
        initial = deal(players, Random(seed))
        baseline_won, baseline = play(initial, champion_standard(players),
                                       Random(seed + 10_000_000), trace=True)
        variants = {}
        for mode in ("bridge", "shelter"):
            won, history = play(initial, H588Guard(players, mode),
                                Random(seed + 10_000_000), trace=True)
            assert not (baseline_won and not won)
            i, changed = first_change_certificate(initial, baseline, history)
            if i is None:
                continue
            assert changed and not baseline_won
            counts[mode + "_changed"] += 1
            prefix = history[:i+1]
            stock = residual(initial, prefix)
            target = prefix[-1][2]
            left = all_rounds - len(prefix)
            stats = {}
            rows = exact_suffix(stock, target, left, statistics=stats)
            possible = rows is not None
            if possible:
                independent_witness(initial, prefix, rows)
                counts[mode + "_omnisciently_rescuable"] += 1
            else:
                counts[mode + "_omnisciently_impossible"] += 1
            missing = [v for v in range(target, 11)
                       if all(v not in h for h in stock)]
            if missing:
                counts[mode + "_publicly_missing_rank"] += 1
            record = dict(seed=seed, mode=mode, first_changed_round=i+1,
                target_after_new_row=target, rounds_left=left,
                changed=[(s, before, after, list(g)) for s,before,after,g in changed],
                open_hand_suffix_exists=possible, missing_future_ranks=missing,
                counting_rows=(rows if possible else None), oracle_stats=stats)
            cases.append(record)
            examples.setdefault(mode + ("_possible" if possible else "_impossible"), record)
        if (k+1) % 50 == 0:
            print("H589_PROGRESS",players,first_seed,k+1,flush=True)

    result = dict(experiment="H589", players=players, first_seed=first_seed,
         games=games, actual_champion_games=games,
         changed_counts=dict(counts), cases=cases, first_examples=examples,
         status="EXACT offline mathematical reachability, NOT a legal playing policy",
         no_championship_holdouts=True)
    print("H589_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=300)
    args=parser.parse_args()
    audit_count(args.players,args.start,args.games)
