"""H303: exact retrospective final-two-round physical feasibility audit, STANDARD 4/5/6.

This is an OFFLINE full-information bound, never an executable live strategy.
All actual competitors are original game.play policies with own-hand-only input.
For a given public prefix, enumerate every physical one-card-first suffix;
after that first reveal, each active seat has at most one card, so the final
round is determined. Compare that feasible physical upper bound with wins
under each actual independent complete-game policy.
"""
import argparse
import json
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

CUT = {4: 6, 5: 4, 6: 3}       # number of fully public rounds BEFORE two-round suffix
STARTS = {
    4: (2304300400, 2305300400),
    5: (2304300500, 2305300500),
    6: (2304300600, 2305300600),
}
GAMES = 300


def count_forward(target, values):
    """Independent literal original-game rule: advance across unique ranks."""
    counts = Counter(values)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def remaining_after(hands, prefix):
    """Reconstruct physical residual hands, for retrospective audit only."""
    rem = [list(h) for h in hands]
    for _before, moves, _after in prefix:
        for seat, value in moves:
            rem[seat].remove(value)
    return tuple(tuple(h) for h in rem)


def oracle_suffix(target, hands):
    """Return (successes, possibilities, winning first move, winning trace).

    Exact exhaustive last-two-turn omniscient audit; NOT a playable policy.
    hands = true remaining original physical hands, which the live strategy
    must NEVER receive. Assumes at most two cards in each active hand.
    """
    if target > 10:
        return 1, 1, (), ()
    if not hands or any(len(h) > 2 for h in hands):
        raise ValueError("Only at most two final cards per seat")
    actives = tuple(s for s, h in enumerate(hands) if h)
    if not actives:
        return 0, 0, (), ()
    possibilities = successes = 0
    witness = witness_trace = ()
    for values in product(*(sorted(set(hands[s])) for s in actives)):
        possibilities += 1
        moves = tuple(zip(actives, values))
        target2 = count_forward(target, values)
        after_first = [list(h) for h in hands]
        for s, v in moves:
            after_first[s].remove(v)
        suffix = ((target, moves, target2),)
        if target2 <= 10 and any(after_first):
            final_moves = tuple((s, h[0]) for s, h in enumerate(after_first) if h)
            target3 = count_forward(target2, (v for _, v in final_moves))
            suffix += ((target2, final_moves, target3),)
        else:
            target3 = target2
        if target3 > 10:
            successes += 1
            if not witness:
                witness, witness_trace = moves, suffix
    return successes, possibilities, witness, witness_trace


def audit_game(hands, won, trace, players, independent=True):
    """Audit source-game trace against the strongest possible physical suffix.

    Classifies actual failures as terminal-impossible or oracle-rescuable.
    The resulting certificate never affects any contender's choices.
    """
    cut = CUT[players]
    if independent:
        assert (independent_replay(hands, trace) > 10) == won
        assert all(tuple(s for s, _v in moves) ==
                   tuple(i for i, h in enumerate(hands) if len(h) > t)
                   for t, (_before, moves, _after) in enumerate(trace))
    if len(trace) < cut or (len(trace) == cut and won):
        if not won:
            raise AssertionError("Physical game ended before suffix without victory")
        return {"early_win": True, "possible": True, "actual_win": True,
                "missing": False, "choices": 0, "winning_choices": 0,
                "witness": ()}
    prefix = tuple(trace[:cut])
    residual = remaining_after(hands, prefix)
    expected = {4: (2, 2, 1, 1), 5: (2, 2, 2, 2, 2),
                6: (2, 2, 2, 2, 2, 2)}[players]
    if tuple(map(len, residual)) != expected:
        raise AssertionError(("Wrong STANDARD residual, including FOUR unequal",
                              players, tuple(map(len, residual))))
    target = prefix[-1][2]
    winning, choices, first, suffix = oracle_suffix(target, residual)
    possible = bool(winning)
    if won and not possible:
        raise AssertionError("Real victory exceeded exhaustive physical oracle")
    if possible and independent and suffix:
        if independent_replay(hands, prefix + suffix) <= 10:
            raise AssertionError("Oracle's actual full physical witness did not win")
    left = Counter(v for hand in residual for v in hand)
    missing = target <= 10 and any(left[v] == 0 for v in range(target, 11))
    if possible and missing:
        raise AssertionError("Winning despite an exhausted uncounted rank")
    return {"early_win": False, "possible": possible, "actual_win": bool(won),
            "missing": missing, "choices": choices,
            "winning_choices": winning, "witness": first}


def cohort(players, start, games=GAMES, audit=GAMES):
    if players not in CUT or start not in STARTS[players] or not 2 <= games <= GAMES:
        raise ValueError("Only frozen FOUR/FIVE/SIX STANDARD cohorts")
    if not 0 <= audit <= games:
        raise ValueError("Invalid audit")
    arms = {"champion": champion_standard(players)}
    if players == 5:
        from h295_posterior_repair import H295PosteriorRepair
        from h302_reconditioned_five import H302ReconditionedFive
        arms["H295"] = H295PosteriorRepair(5)
        arms["H302"] = H302ReconditionedFive()
    totals = {name: Counter() for name in arms}
    witnesses = {name: {} for name in arms}
    for k in range(games):
        seed = start + k
        hands = deal(players, Random(seed))
        assert tuple(map(len, hands)) == (
            {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}[players])
        prefixes = {}
        for name, policy in arms.items():
            won, trace = play(hands, policy, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
            data = audit_game(hands, won, trace, players, k < audit)
            c = totals[name]
            c["games"] += 1
            c["actual_wins"] += int(won)
            c["oracle_wins"] += int(data["possible"])
            c["physical_impossible_after_prefix"] += int(not data["possible"])
            c["missed_physically_possible_wins"] += int(data["possible"] and not won)
            c["early_wins"] += int(data["early_win"])
            c["exhausted_required_rank"] += int(data["missing"])
            c["suffix_choices_evaluated"] += data["choices"]
            c["successful_suffix_choices"] += data["winning_choices"]
            if not data["possible"] and not won:
                witnesses[name].setdefault("terminal_impossible", seed)
            if data["possible"] and not won:
                witnesses[name].setdefault("missed_feasible", seed)
            if won:
                witnesses[name].setdefault("actual_win", seed)
            prefixes[name] = trace[:CUT[players]]
        if players == 5:
            assert prefixes["H295"] == prefixes["H302"]
            assert totals["H295"]["oracle_wins"] == totals["H302"]["oracle_wins"]
        if (k + 1) % 100 == 0:
            print("H303_PROGRESS",players,start,k+1,flush=True)
    report = {"players":players,"start":start,"games":games,
              "original_standard_one_card":True,
              "oracle_is_forbidden_hindsight_not_a_live_strategy":True,
              "counts":{k:dict(sorted(v.items())) for k,v in totals.items()},
              "witness_seeds":witnesses,
              "no_champion_promotion":True}
    print("H303_COMPLETE "+json.dumps(report,sort_keys=True),flush=True)
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=CUT)
    p.add_argument("start",type=int)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a = p.parse_args()
    cohort(a.players,a.start,a.games,a.audit)
