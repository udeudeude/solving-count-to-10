"""H134: exact omniscient terminal feasibility ceiling after legal STANDARD openings.

OFFLINE AUDITOR ONLY, never a playable policy: the oracle is deliberately
given the full residual physical hands and MUST NOT feed any such information
into the strategy deciding live play. This quantifies early physical exhaustion
versus the later decentralized coordination problem for 4/5/6 players.
"""
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from standard_champions import (
    pre_h154_four, pre_h141_five, pre_h129_four, pre_h127_five, pre_h126_six,
    pre_h160_standard,
)

CUT = {4: 6, 5: 4, 6: 3}
OPENINGS = {4: pre_h129_four, 5: pre_h127_five, 6: pre_h126_six}


def advance(target, values):
    counts = Counter(values)
    unique = {rank for rank, amount in counts.items() if amount == 1}
    while target in unique:
        target += 1
    return target


def common_prefix(hands, players, seed):
    """Play the publicly agreed original champion opening, not its endgame.

    This reproduces the source engine's simultaneous, attributed one-card
    selections without making expensive terminal optimization calls.
    """
    if players not in CUT:
        raise ValueError("primary STANDARD player counts only")
    own = [list(h) for h in hands]
    reference = OPENINGS[players]()
    target, history = 1, []
    for rnd in range(CUT[players]):
        if target > 10:
            break
        selections = []
        for seat, hand in enumerate(own):
            if not hand:
                continue
            value = reference(tuple(hand), target, tuple(history), seat,
                              Random(seed + 10000000))
            if not isinstance(value, int) or value not in hand:
                raise AssertionError(("illegal reference choice", players, seat))
            selections.append((seat, value))
        for seat, value in selections:
            own[seat].remove(value)
        after = advance(target, (v for _seat, v in selections))
        history.append((target, tuple(selections), after))
        target = after
    return target, tuple(history), tuple(tuple(h) for h in own)


def omniscient_two_rounds(target, residual):
    """Exact finite upper bound on physically feasible success.

    Requires at most two cards per seat, and at most two remaining turns.
    Returns whether SOME centralized selector of these *actual* hands could
    win in the remaining rounds. The true game has no such selector.
    """
    if target > 10:
        return True
    if any(len(hand) > 2 for hand in residual):
        raise ValueError("must be a two-round terminal state")
    active = [p for p, hand in enumerate(residual) if hand]
    if not active:
        return False
    # After the six-round FOUR cutoff, only the seventh FULL round is legal.
    # Each of the first two players has two cards but must leave one unplayed.
    if len(residual) == 4:
        return any(advance(target, actions) > 10 for actions in
                   product(*(sorted(set(residual[p])) for p in active)))
    for actions in product(*(sorted(set(residual[p])) for p in active)):
        after = advance(target, actions)
        if after > 10:
            return True
        remaining = [list(hand) for hand in residual]
        for seat, action in zip(active, actions):
            remaining[seat].remove(action)
        final = [hand[0] for hand in remaining if hand]
        if advance(after, final) > 10:
            return True
    return False


def missing_rank_certificate(target, history):
    """A fully spent yet unattained rank makes reaching 11 impossible."""
    if target > 10:
        return False
    shown = Counter(v for _before, moves, _after in history
                    for _seat, v in moves)
    return any(shown[rank] == 3 for rank in range(target, 11))


def cohort(players, start, n, audit=8):
    if players not in CUT or n < 2 or audit < 0:
        raise ValueError("FOUR/FIVE/SIX, at least two physical deals")
    stats = Counter()
    witness = {}
    for i in range(n):
        seed = start + i
        physical = deal(players, Random(seed))
        target, public, residual = common_prefix(physical, players, seed)
        sizes = tuple(map(len, residual))
        if target <= 10:
            assert len(public) == CUT[players], (seed, len(public))
            assert all(v <= 2 for v in sizes), (seed, sizes)
            if players == 4:
                assert sizes == (2, 2, 1, 1), sizes
        certificate = missing_rank_certificate(target, public)
        feasible = omniscient_two_rounds(target, residual)
        if certificate:
            assert not feasible, ("missing rank incorrectly feasible", seed)
        stats["physical_deals"] += 1
        stats["already_won_by_cutoff"] += int(target > 10)
        if target <= 10:
            stats["still_playing_at_cutoff"] += 1
            stats["missing_rank_impossible"] += int(certificate)
            stats["omniscient_impossible"] += int(not feasible)
            stats["omniscient_feasible"] += int(feasible)
            stats["other_impossibility"] += int(not feasible and not certificate)
            if certificate:
                witness.setdefault("missing_rank", seed)
            elif not feasible:
                witness.setdefault("nontrivial_physical_impossibility", seed)
            else:
                witness.setdefault("omniscient_feasible", seed)
        if i < audit:
            actual, transcript = play(
                physical, (pre_h141_five() if players==5 else
                            pre_h154_four() if players==4 else
                            pre_h160_standard(6)),
                rng=Random(seed + 10000000), trace=True, cards_per_turn=1)
            assert transcript[:len(public)] == public, (
                "frozen opening differs from confirmed champion",
                players, seed, public, transcript)
            assert not actual or feasible, (
                "actual champion wins impossible under omniscient ceiling",
                players, seed)
            stats["audited_champion_wins"] += int(actual)
        if (i + 1) % 1000 == 0:
            print("H134_PROGRESS", players, start, i + 1,
                  dict(stats), flush=True)
    assert (stats["already_won_by_cutoff"]
            + stats["omniscient_impossible"]
            + stats["omniscient_feasible"] == n)
    print("H134_RESULT", players, start, n, dict(stats),
          "witnesses", witness, flush=True)
    return stats


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4, 5, 6))
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=8)
    a = p.parse_args()
    cohort(a.players, a.start, a.count, a.audit)
