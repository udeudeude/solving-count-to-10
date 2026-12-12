"""H593: exact first irreversible FULL-ROW champion failure atlas, FOUR/FIVE/SIX.

This is an OFFLINE forensic experiment. The exact_suffix oracle is never passed
to an actual playing policy. Public histories are player-attributable and
strategies remain own-hand-only. Physical cards and 7/6/5 standard limits apply.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h588_self_occlusion_guard import residual
from h589_exact_private_failure_oracle import exact_suffix, advance, independent_witness

CAP = {4: 7, 5: 6, 6: 5}
LENGTHS = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}


def remaining_state(original, history, length):
    """Offline residual state; never imported into any playing policy."""
    assert 0 <= length <= len(history)
    left = residual(original, history[:length])
    t = history[length-1][2] if length else 1
    return left, t, CAP[len(original)] - length


def publicly_missing(played_prefix, target):
    spent = Counter(v for _, moves, _ in played_prefix for _, v in moves)
    return tuple(v for v in range(target, 11) if spent[v] == 3)


def first_fatal(original, history, verify=True):
    """Find first prefix with NO perfect-information win, in log2 queries.

    For the fixed observed trajectory, feasibility is monotone: a winning
    continuation after row i implies one before row i by replicating that row.
    H586 proves all initial original 4/5/6 deals are fully winnable.
    """
    n = len(original)
    assert n in CAP and tuple(map(len, original)) == LENGTHS[n]
    if history[-1][2] > 10:
        return None
    assert len(history) == CAP[n] and history[-1][2] <= 10
    memo = {0: (True, None)}
    checks = []

    def feasible(k):
        if k not in memo:
            left, target, rounds = remaining_state(original, history, k)
            stats = {}
            witness = exact_suffix(left, target, rounds, statistics=stats)
            memo[k] = (witness is not None, witness)
            checks.append(dict(prefix=k, possible=witness is not None,
                               time_words=stats["time_words"],
                               owner_leaves=stats["owner_leaves"]))
        return memo[k][0]

    lo, hi = 0, len(history)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if feasible(mid):
            lo = mid
        else:
            hi = mid
    k = hi
    assert feasible(k-1) and not feasible(k)
    if verify and k>1:
        earlier = memo[k-1][1]
        if earlier is None:
            left, target, rounds = remaining_state(original, history, k-1)
            earlier = exact_suffix(left, target, rounds)
        assert earlier is not None
        independent_witness(original, history[:k-1], earlier)
    target_before = history[k-1][0]
    target_after = history[k-1][2]
    before_missing = publicly_missing(history[:k-1], target_before)
    after_missing = publicly_missing(history[:k], target_after)
    assert not before_missing, "cannot be mathematically feasible with a missing needed rank"
    return dict(round=k, target_before=target_before, target_after=target_after,
                after_missing=after_missing, rank_silent=(not after_missing),
                checks=checks, oracle_calls=len(checks))


def first_public_death(history):
    for k, (_target, _moves, after) in enumerate(history, 1):
        if publicly_missing(history[:k], after):
            return k
    return None


def single_seat_repairs(original, history, fatal):
    """Exhaust a finite set of physical single-seat changes at fatal row.

    Result is strictly retrospective. No live player receives other hands.
    To avoid falsifying a 'no one-seat repair' claim, all possibilities are
    checked, including cards that slow counting in this same round.
    """
    k = fatal["round"]
    left_before, target, rounds = remaining_state(original, history, k-1)
    old_row = tuple(v for _, v in history[k-1][1])
    assert len(old_row) == len(original)
    assert advance(target, old_row) == fatal["target_after"]
    attempted = 0
    successes = []
    by_target = Counter()
    earliest = None
    for seat in range(len(original)):
        for value in sorted(set(left_before[seat]) - {old_row[seat]}):
            trial = list(old_row)
            trial[seat] = value
            trial = tuple(trial)
            new_target = advance(target, trial)
            new_stock = [list(h) for h in left_before]
            for actor, rank in enumerate(trial):
                new_stock[actor].remove(rank)
            if new_target > 10:
                witness = ()
            else:
                witness = exact_suffix(new_stock, new_target, rounds - 1)
            attempted += 1
            if witness is None:
                continue
            before = tuple(history[:k-1])
            first_row = (target, tuple(enumerate(trial)), new_target)
            independent_witness(original, before + (first_row,), witness)
            change = dict(seat=seat, from_rank=old_row[seat], to_rank=value,
                          new_target=new_target,
                          slower=(new_target < fatal["target_after"]),
                          full_winner_rows=(trial,) + tuple(witness))
            successes.append(change)
            by_target["slower" if change["slower"] else
                      ("equal" if new_target == fatal["target_after"] else "faster")] += 1
            if earliest is None:
                earliest = change
    return dict(all_single_seat_options_checked=attempted,
                successful_single_seat_changes=len(successes),
                action_progress_categories=dict(by_target),
                first_success=earliest,
                first_slower_success=next((x for x in successes if x["slower"]), None),
                no_single_seat_repair_proved=(len(successes) == 0))


def study(players, start, games, repairs=0, verify=10):
    if players not in CAP or not (1 <= games <= 10000):
        raise ValueError("only FOUR/FIVE/SIX original STANDARD trials")
    if not (0 <= repairs <= games and 0 <= verify <= games):
        raise ValueError("invalid audit/sample size")
    total = Counter()
    first = {}
    distributions = Counter()
    cases = []
    repair_cases = []
    outcomes = bytearray()
    for j in range(games):
        seed = start + j
        original = deal(players, Random(seed))
        assert tuple(map(len, original)) == LENGTHS[players]
        assert Counter(v for hand in original for v in hand) == Counter({v:3 for v in range(1, 11)})
        won, history = play(original, champion_standard(players),
                            Random(seed + 10000000), cards_per_turn=1, trace=True)
        assert all(tuple(s for s, _ in moves) == tuple(range(players))
                   for _, moves, _ in history)
        assert len(history) <= CAP[players] and (won or len(history) == CAP[players])
        outcomes.append(int(won))
        if j<verify:
            assert (independent_replay(original, history)>10) == won
        if won:
            total["champion_wins"] += 1
            continue
        total["champion_losses"] += 1
        fatal = first_fatal(original, history, verify=(j<verify))
        assert fatal is not None
        death = first_public_death(history)
        assert death is None or fatal["round"] <= death
        dist_key = f"round_{fatal['round']}"
        distributions[dist_key] += 1
        total["rank_silent"] += int(fatal["rank_silent"])
        total["publicly_missing_at_first_fatal"] += int(not fatal["rank_silent"])
        total["oracle_queries"] += fatal["oracle_calls"]
        if fatal["rank_silent"]:
            first.setdefault("first_silent", dict(seed=seed, **fatal))
        else:
            first.setdefault("first_public_death", dict(seed=seed, **fatal))
        entry = dict(seed=seed, fatal_round=fatal["round"], target_before=fatal["target_before"],
                     target_after=fatal["target_after"],
                     after_missing=list(fatal["after_missing"]), rank_silent=fatal["rank_silent"],
                     first_public_death=death, oracle_calls=fatal["oracle_calls"])
        cases.append(entry)
        if len(repair_cases) < repairs:
            repair = single_seat_repairs(original, history, fatal)
            repair_entry = dict(**entry, **repair)
            repair_cases.append(repair_entry)
            total["repair_cases"] += 1
            total["repair_cases_with_single_success"] += int(
                repair["successful_single_seat_changes"]>0)
            total["repair_cases_with_slower_success"] += int(
                repair["first_slower_success"] is not None)
            first.setdefault("first_repair", repair_entry)
            if repair["first_slower_success"] is not None:
                first.setdefault("first_slower_rescue", repair_entry)
        if (j+1)%20 == 0:
            print("H593_PROGRESS", players, start, j+1, flush=True)
    output = dict(experiment="H593", players=players, start=start, games=games,
        champion="H384" if players==4 else ("H398" if players==5 else "H196"),
        wins=sum(outcomes), losses=games-sum(outcomes),
        first_mathematical_failure_rounds=dict(distributions),
        totals=dict(total), sample_cases=cases,
        finite_one_seat_exhaustions=repair_cases,
        first_examples=first, flags_hex=outcomes.hex(),
        caveat="Original STANDARD, all residual cards only in offline complete oracle; strictly retrospective, no changed strategy or untouched holdouts, no 3-player optimization.")
    print("H593_RESULT "+json.dumps(output,sort_keys=True), flush=True)
    return output


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--players", type=int, required=True, choices=[4,5,6])
    ap.add_argument("--start", type=int, required=True)
    ap.add_argument("--games", type=int, default=120)
    ap.add_argument("--repairs", type=int, default=0)
    ap.add_argument("--verify", type=int, default=10)
    args=ap.parse_args()
    study(args.players,args.start,args.games,args.repairs,args.verify)
