"""H256: public negative-correlation lottery for the penultimate rank-10 round.

FOUR's k=3 rule is a pointwise, deterministic victory certificate. FIVE/SIX
use a publicly sampled uniform subset, chosen before the deal independently
of all private cards. Only the penultimate decision changes; final actions
are compulsory, so no altered-history posterior is needed.
"""
import argparse
import json
from collections import Counter
from itertools import product, combinations
from fractions import Fraction
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

CUT = {4: 6, 5: 4, 6: 3}
DRAW = {4: 0, 5: 2, 6: 3}
CAPACITY = {4: (2, 2, 1, 1), 5: (2,) * 5, 6: (2,) * 6}
STARTS = {4: (1771400000, 1772400000),
          5: (1771500000, 1772500000),
          6: (1771600000, 1772600000)}
GAMES = {4: 600, 5: 500, 6: 500}


def public_lottery(players, public_seed):
    """A genuinely public, predeal shared draw; not the deal's hidden RNG."""
    if players not in DRAW:
        raise ValueError("FOUR/FIVE/SIX only")
    return tuple(sorted(Random(public_seed).sample(range(players), DRAW[players])))


def successful_ten_terminal(k, played_now):
    """At target 10, only rank 10 matters; the final round is compulsory."""
    return played_now == 1 or k - played_now == 1


def rank_ten_decision(own, player, players, chosen):
    """Own cards + publicly selected seats only, never an opponent's hand."""
    if not own or player not in range(players) or 10 not in own:
        raise ValueError("target-10 holder only")
    count = own.count(10)
    if count >= 2 or len(own) == 1 or player in chosen:
        return 10
    return next(x for x in own if x != 10)


class H256LastTenLottery:
    def __init__(self, players, chosen, base_policy=None):
        if players not in CUT or tuple(sorted(set(chosen))) != tuple(chosen) or (
            len(chosen) != DRAW[players] or any(i not in range(players) for i in chosen)
        ):
            raise ValueError("invalid players or public subset")
        self.players = players
        self.chosen = tuple(chosen)
        self.base = base_policy if base_policy is not None else champion_standard(players)

    def __call__(self, hand, target, history, player, rng):
        # Every player has exactly one card in the final round, so there is
        # no Bayesian decision to make after the modified public prefix.
        if len(hand) == 1:
            return hand[0]
        if len(history) != CUT[self.players] or target != 10:
            return self.base(hand, target, history, player, rng)
        shown = sum(value == 10 for _, moves, _ in history for _, value in moves)
        if shown != 0:
            return self.base(hand, target, history, player, rng)
        if 10 not in hand:
            return self.base(hand, target, history, player, rng)
        return rank_ten_decision(hand, player, self.players, self.chosen)


def exact_geometry(players, copies=3):
    """Independent combinatorial proof, no game engine or champion used.

    Enumerate every physically possible allocation of copies across the
    penultimate private hands, and every equally likely PUBLIC subset.
    """
    if players not in CUT or copies not in (1, 2, 3):
        raise ValueError("invalid count/remaining copies")
    capacities = CAPACITY[players]
    subsets = list(combinations(range(players), DRAW[players]))
    allocations = [a for a in product(*(range(cap + 1) for cap in capacities))
                   if sum(a) == copies]
    by_case = {}
    for allocation in allocations:
        success = 0
        for chosen in subsets:
            now = sum(
                m >= 2 or (m == 1 and (capacities[i] == 1 or i in chosen))
                for i, m in enumerate(allocation))
            success += int(successful_ten_terminal(copies, now))
        by_case[allocation] = Fraction(success, len(subsets))
    return {"players": players, "copies": copies,
            "minimum": min(by_case.values()),
            "cases": len(by_case), "by_allocation": by_case}


def paired_exact_p(rescues, regressions):
    """Exact two-sided McNemar/sign-test p; no independence claim for seats."""
    n = rescues + regressions
    if not n:
        return 1.0
    return min(1.0, 2 * sum(comb(n, x) for x in range(min(rescues, regressions)+1))
               / (2 ** n))


def check_original(players, hands, history, won):
    if (independent_replay(hands, history) > 10) != won:
        raise AssertionError("original physical replay mismatch")
    for r, (_, actions, _) in enumerate(history):
        active = tuple(i for i, hand in enumerate(hands) if len(hand) > r)
        if tuple(i for i, _ in actions) != active:
            raise AssertionError("one card per active attributable seat")


def cohort(players, start, games):
    if players not in STARTS or start not in STARTS[players] or (
        not 2 <= games <= GAMES[players]
    ):
        raise ValueError("unregistered count/seed/size")
    counts = Counter()
    witnesses = {}
    for offset in range(games):
        seed = start + offset
        hands = deal(players, Random(seed))
        lengths = (8, 8, 7, 7) if players == 4 else (30 // players,) * players
        if tuple(map(len, hands)) != lengths or (
            Counter(v for hand in hands for v in hand)
            != Counter({v: 3 for v in range(1, 11)})
        ):
            raise AssertionError("invalid original deck")
        chosen = public_lottery(players, seed + 8_000_000_000)
        control, prior = play(hands, champion_standard(players),
                              Random(seed + 10_000_000), trace=True,
                              cards_per_turn=1)
        contender, after = play(hands, H256LastTenLottery(players, chosen),
                                 Random(seed + 10_000_000), trace=True,
                                 cards_per_turn=1)
        check_original(players, hands, prior, control)
        check_original(players, hands, after, contender)
        cut = CUT[players]
        if prior[:cut] != after[:cut]:
            raise AssertionError("unchanged original-game pre-cut history drift")
        trigger = len(prior) > cut and prior[cut][0] == 10 and not any(
            v == 10 for _, actions, _ in prior[:cut] for _, v in actions)
        if not trigger and (prior != after or control != contender):
            raise AssertionError("candidate changed an unregistered trajectory")
        counts["games"] += 1
        counts["champion_wins"] += int(control)
        counts["contender_wins"] += int(contender)
        counts["trigger_games"] += int(trigger)
        counts["rescues"] += int(contender and not control)
        counts["regressions"] += int(control and not contender)
        counts["changed_traces"] += int(prior != after)
        if trigger:
            counts["trigger_champion_wins"] += int(control)
            counts["trigger_contender_wins"] += int(contender)
            j = sum(v == 10 for _, v in after[cut][1])
            if contender != successful_ten_terminal(3, j):
                raise AssertionError("terminal counting theorem disagrees with engine")
            if players == 4 and not contender:
                raise AssertionError("FOUR deterministic certificate failed")
            if not control and contender:
                witnesses.setdefault("rescue", seed)
            if control and not contender:
                witnesses.setdefault("regression", seed)
            witnesses.setdefault("trigger", seed)
        if offset and (offset+1) % 100 == 0:
            print("H256_PROGRESS", players, start, offset+1, flush=True)
    if players == 4 and counts["regressions"]:
        raise AssertionError("FOUR certificate regressed")
    result = {"players": players, "start": start, "games": games,
              "counts": dict(sorted(counts.items())),
              "witnesses": witnesses,
              "paired_two_sided_p": paired_exact_p(counts["rescues"],
                                                   counts["regressions"])}
    print("H256_COMPLETE", json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("players", type=int, choices=(4,5,6))
    ap.add_argument("start", type=int)
    ap.add_argument("games", type=int)
    args = ap.parse_args()
    cohort(args.players, args.start, args.games)
