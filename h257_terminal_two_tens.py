"""H257: PUBLIC predeal anticollision for exactly TWO remaining tens at penultimate target 10.

All initial 30 cards and prior attributed actions remain standard. The policy
inspects only its OWN hand, public current target/history, public predeal draw,
and player ID; no other private card is consulted. This is a prospective
paired actual-victory experiment, not an omniscient planner.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import comb
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h256_terminal_ten_public_lottery import check_original, paired_exact_p, CUT

CAPACITY = {4: (2, 2, 1, 1), 5: (2,)*5, 6: (2,)*6}
ELECT = {4: 1, 5: 2, 6: 3}
STARTS = {4: (1781400000, 1782400000),
          5: (1781500000, 1782500000),
          6: (1781600000, 1782600000)}
GAMES = {4: 1200, 5: 1000, 6: 1000}


def all_public_subsets(players):
    if players not in CAPACITY:
        raise ValueError("only FOUR/FIVE/SIX STANDARD")
    # After six FOUR rounds only seats 0 and 1 have final cards.
    eligible = (0, 1) if players == 4 else tuple(range(players))
    return tuple(combinations(eligible, ELECT[players]))


def public_subset(players, seed):
    subsets = all_public_subsets(players)
    return subsets[Random(seed).randrange(len(subsets))]


def rank_ten_two_decision(own, player, chosen):
    """Return a legal card based on own residual hand and PUBLIC subset."""
    if not own or 10 not in own:
        raise ValueError("holder required")
    if len(own) == 1 or own.count(10) == 2 or player in chosen:
        return 10
    return next(v for v in own if v != 10)


def private_two_terminal_geometry(players):
    """Exact P(win | private allocation), averaged only over public predeal draw.

    Does NOT average over actual card deals or policy-conditioned histories.
    """
    capacities = CAPACITY[players]
    subsets = all_public_subsets(players)
    by_allocation = {}
    for allocation in product(*(range(c + 1) for c in capacities)):
        if sum(allocation) != 2:
            continue
        good = 0
        for chosen in subsets:
            now = sum(m == 2 or (m == 1 and (capacities[i] == 1 or i in chosen))
                      for i, m in enumerate(allocation))
            good += int(now == 1)
        by_allocation[allocation] = Fraction(good, len(subsets))
    return by_allocation


class H257LastTwoTens:
    def __init__(self, players, chosen, base=None):
        if players not in CAPACITY or chosen not in all_public_subsets(players):
            raise ValueError("invalid count/public election")
        self.players = players
        self.chosen = tuple(chosen)
        self.base = champion_standard(players) if base is None else base

    def __call__(self, hand, target, history, player, rng):
        if len(hand) == 1:
            return hand[0]
        if len(history) != CUT[self.players] or target != 10 or 10 not in hand:
            return self.base(hand, target, history, player, rng)
        public_discarded_tens = sum(v == 10 for _, actions, _ in history
                                    for _, v in actions)
        if public_discarded_tens != 1:
            return self.base(hand, target, history, player, rng)
        return rank_ten_two_decision(hand, player, self.chosen)


def cohort(players, start, games):
    if players not in STARTS or start not in STARTS[players] or not 2 <= games <= GAMES[players]:
        raise ValueError("unregistered cohort")
    lengths = (8, 8, 7, 7) if players == 4 else (30 // players,) * players
    counts = Counter()
    witnesses = {}
    for j in range(games):
        seed = start + j
        hands = deal(players, Random(seed))
        if tuple(map(len, hands)) != lengths or Counter(x for h in hands for x in h) != Counter({v:3 for v in range(1,11)}):
            raise AssertionError("physical 30-card deck invariant")
        chosen = public_subset(players, seed + 8_200_000_000)
        baseline, before = play(hands, champion_standard(players),
                                Random(seed + 10_000_000), trace=True,
                                cards_per_turn=1)
        contender, after = play(hands, H257LastTwoTens(players, chosen),
                                Random(seed + 10_000_000), trace=True,
                                cards_per_turn=1)
        check_original(players, hands, before, baseline)
        check_original(players, hands, after, contender)
        cut = CUT[players]
        if before[:cut] != after[:cut]:
            raise AssertionError("changed control prefix")
        trigger = (len(before) > cut and before[cut][0] == 10
                   and sum(v == 10 for _, moves, _ in before[:cut]
                           for _, v in moves) == 1)
        if not trigger and (before != after or baseline != contender):
            raise AssertionError("nontrigger intervention")
        if trigger:
            now = sum(v == 10 for _, v in after[cut][1])
            if contender != (now == 1):
                raise AssertionError("two remaining tens counting disagree")
            counts["trigger_champion_wins"] += int(baseline)
            counts["trigger_contender_wins"] += int(contender)
            witnesses.setdefault("trigger", seed)
        counts["games"] += 1
        counts["champion_wins"] += int(baseline)
        counts["contender_wins"] += int(contender)
        counts["trigger_games"] += int(trigger)
        counts["changed_traces"] += int(before != after)
        counts["rescues"] += int(contender and not baseline)
        counts["regressions"] += int(baseline and not contender)
        if contender and not baseline:
            witnesses.setdefault("rescue", seed)
        if baseline and not contender:
            witnesses.setdefault("regression", seed)
        if (j + 1) % 100 == 0:
            print("H257_PROGRESS", players, start, j+1, flush=True)
    result = {"players": players, "start": start, "games": games,
              "counts": dict(sorted(counts.items())), "witnesses": witnesses,
              "paired_two_sided_p": paired_exact_p(counts["rescues"], counts["regressions"])}
    print("H257_COMPLETE", json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("players", type=int, choices=(4,5,6))
    ap.add_argument("start", type=int)
    ap.add_argument("games", type=int)
    a = ap.parse_args()
    cohort(a.players, a.start, a.games)
