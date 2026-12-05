"""Exact but UNPLAYABLE two-round coordination ceiling for FIVE/SIX STANDARD.

For n=5 or 6 the first 30/n-2 complete rounds leave two cards in each
seat.  The omniscient auditor enumerates all 2**n binary simultaneous
choices, then the final forced card in each hand.  This is a diagnostic
conditional on the prearranged opening, NOT a legal strategy.  The
real playable policies never receive opponents' private residuals.
"""
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import advance, independent_replay
from last_copy_shield_standard import paired
from policy_conditioned_posterior import ConditionedFifth, actual_shield
from conditioned_spare_six import ConditionedSpareSix


def opening_length(players):
    if players not in (5, 6):
        raise ValueError("only equal-hand five/six-player STANDARD")
    return 30 // players - 2


def physical_two_card_state(initial, public_prefix):
    """Outside-auditor only: reconstruct all residual hands from actual deal."""
    players = len(initial)
    cutoff = opening_length(players)
    if len(public_prefix) != cutoff:
        raise ValueError("requires the complete specified public prefix")
    if Counter(v for h in initial for v in h) != Counter(
            {v: 3 for v in range(1, 11)}):
        raise ValueError("invalid physical deck")
    if any(len(h) != 30 // players for h in initial):
        raise ValueError("not the standard equal-hand distribution")
    state = [list(h) for h in initial]
    target = 1
    for before, moves, after in public_prefix:
        if before != target or tuple(p for p, _ in moves) != tuple(range(players)):
            raise ValueError("non-attributable or inconsistent public round")
        for p, v in moves:
            if v not in state[p]:
                raise ValueError("public play not in original physical hand")
            state[p].remove(v)
        target = advance(target, (v for _, v in moves))
        if target != after:
            raise ValueError("public target inconsistent with singleton counting")
    if any(len(h) != 2 for h in state):
        raise AssertionError("two-card terminal inventory mismatch")
    return tuple(tuple(h) for h in state), target


def winning_terminal_profiles(residual, target):
    """All winning bit vectors; exactly 2**players possibilities are examined.

    Physical value duplicates deliberately retain two labeled choices.
    This has no influence on existence, but correctly describes how a
    uniformly random choice among physical cards behaves.
    """
    players = len(residual)
    opening_length(players)
    if target > 10 or not all(len(h) == 2 for h in residual):
        raise ValueError("requires live two-card terminal state")
    winners = []
    for bits in product((0, 1), repeat=players):
        first = [residual[p][bits[p]] for p in range(players)]
        after = advance(target, first)
        second = [residual[p][1 - bits[p]] for p in range(players)]
        if after > 10 or advance(after, second) > 10:
            winners.append(bits)
    return tuple(winners)


def cohort(players, start, n, audit=12):
    if n < 2:
        raise ValueError("need paired study")
    cutoff = opening_length(players)
    shield = actual_shield(players)
    challenger = (ConditionedFifth(shield) if players == 5
                  else ConditionedSpareSix(shield, "high"))
    arms = {"shield": shield, "specialist": challenger}
    wins = {name: bytearray(n) for name in arms}
    oracle = bytearray(n)
    histogram = Counter()
    by_target = Counter()
    first = {}
    for i in range(n):
        seed = start+i
        initial = deal(players, Random(seed))
        traces = {}
        for name, policy in arms.items():
            won, hist = play(initial, policy, Random(seed+10_000_000),
                             trace=True, cards_per_turn=1)
            wins[name][i] = won
            traces[name] = hist
            if i < audit:
                assert (independent_replay(initial, hist) > 10) == won, (
                    players, seed, name)
                assert all(tuple(p for p, _ in moves) ==
                           tuple(range(players)) for _, moves, _ in hist)
        old = traces["shield"]
        new = traces["specialist"]
        assert new[:cutoff] == old[:cutoff], (
            "policies differ before terminal choice", players, seed)
        if len(old) <= cutoff:
            assert wins["shield"][i] == wins["specialist"][i] == 1
            oracle[i] = 1
            histogram["already_won"] += 1
            continue
        residual, target = physical_two_card_state(initial, old[:cutoff])
        assert target <= 10
        choices = winning_terminal_profiles(residual, target)
        k = len(choices)
        histogram[k] += 1
        by_target[(target, "live")] += 1
        by_target[(target, "salvageable")] += bool(k)
        oracle[i] = bool(k)
        assert not ((wins["shield"][i] or wins["specialist"][i])
                    and not oracle[i]), ("oracle bound violated", seed)
        if k and not wins["specialist"][i]:
            first.setdefault("specialist_missed_possible", seed)
        if k == 1:
            first.setdefault("unique_solution", seed)
        if k == 0:
            first.setdefault("irreversible_opening_loss", seed)
    r,l,d,h = paired(wins["specialist"],wins["shield"])
    assert not any((a or b) and not u for a,b,u in
                   zip(wins["shield"],wins["specialist"],oracle))
    print("TERMINAL_CEILING", players,start,n,
          "wins", {k:sum(v) for k,v in wins.items()},
          "omniscient",sum(oracle),
          "already_won",histogram["already_won"],
          "live",n-histogram["already_won"],
          "unsalvageable",histogram[0],
          "unique_solution",histogram[1],
          "profile_histogram",dict(sorted(
              (k,v) for k,v in histogram.items() if isinstance(k,int))),
          "by_target",dict(sorted((str(k),v) for k,v in by_target.items())),
          "first",first, flush=True)
    print("TERMINAL_CEILING_PAIRED", players,start,n,
          "specialist_vs_shield",r,l,
          "delta_pp",round(100*d,6),"half95_pp",round(100*h,6),
          "oracle_vs_specialist_gap",sum(oracle)-sum(wins["specialist"]),
          "gap_pp",round(100*(sum(oracle)-sum(wins["specialist"]))/n,6),
          flush=True)
    return wins,oracle,histogram


if __name__=="__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--audit",type=int,default=12)
    a = parser.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
