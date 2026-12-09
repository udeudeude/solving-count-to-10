"""H313: exact random first-round extinction null and original-game champion opening census.

STANDARD FOUR/FIVE/SIX only. Proposed policies see own hand + public history,
never actual opponents' cards. The full original deal is inspected solely by
the experimenter after privately executable first-round actions.
"""
import argparse
import json
from collections import Counter
from fractions import Fraction
from math import comb, sqrt
from random import Random

from game import deal, play, random_policy
from standard_champions import champion_standard

PLAYERS = (4, 5, 6)
STARTS = {4: 2613130400, 5: 2613130500, 6: 2613130600}
GAMES = 10000
AUDIT = 12


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def exact_uniform_opening(players):
    """Exactly weighted original 30-card physical rank-slot probabilities.

    If each active seat chooses one of its own cards uniformly, the selected
    physical CARD IDENTITIES have the law of a uniformly random players-subset
    of the 30 labeled cards, including unequal hands. Selected POSITION sets
    are constrained to one position per seat and are NOT uniform. Uniform
    shuffled card identities conditional on any position selection give the
    stated exact rank law. Inclusion-exclusion counts rank triples.
    """
    if players not in PLAYERS:
        raise ValueError("STANDARD first-round 4/5/6 only")
    n = players
    den = choose(30, n)
    future = sum((-1) ** (j + 1) * choose(9, j) *
                 choose(30 - 3*j, n - 3*j)
                 for j in range(1, n // 3 + 1))
    any_three = sum((-1) ** (j + 1) * choose(10, j) *
                    choose(30 - 3*j, n - 3*j)
                    for j in range(1, n // 3 + 1))
    rank_one = 3 * choose(27, n - 1)
    rank_one_safe = sum((-1) ** j * 3 * choose(9, j) *
                        choose(27 - 3*j, n - 1 - 3*j)
                        for j in range((n - 1) // 3 + 1))
    fractions = dict(
        future_rank_triple=Fraction(future, den),
        any_rank_triple=Fraction(any_three, den),
        uniquely_count_rank_one=Fraction(rank_one, den),
        uniquely_count_one_without_future_triple=Fraction(rank_one_safe, den))
    if not all(0 <= x <= 1 for x in fractions.values()):
        raise AssertionError(fractions)
    return fractions


def private_first_round(hands, policy, seed):
    """Call each actual policy with only its OWN physical cards and no history."""
    rng = Random(seed)
    actions = []
    for seat, hand in enumerate(hands):
        action = policy(tuple(hand), 1, (), seat, rng)
        if not isinstance(action, int) or action not in hand:
            raise AssertionError(("Invalid private one-card action", seat, action))
        actions.append((seat, action))
    return tuple(actions)


def summarize_round(actions):
    ranks = Counter(v for _, v in actions)
    return {
        "rank_one_unique": int(ranks[1] == 1),
        "rank_one_collision": int(ranks[1] > 1),
        "rank_one_all_lost": int(ranks[1] == 3),
        "future_rank_triple": int(any(ranks[r] == 3 for r in range(2, 11))),
        "any_rank_triple": int(any(ranks[r] == 3 for r in range(1, 11))),
        "rank_one_unique_and_future_safe":
            int(ranks[1] == 1 and not any(ranks[r] == 3 for r in range(2,11))),
        "future_triples_count": sum(ranks[r] == 3 for r in range(2,11)),
    }


def cohort(players, start, games=GAMES, audit=AUDIT):
    if players not in PLAYERS or start != STARTS[players]:
        raise ValueError("Unfrozen STANDARD players or seed start")
    if not 1 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("Invalid experiment size")
    baseline = champion_standard(players)
    counts = {"champion": Counter(), "uniform": Counter()}
    discordance = Counter()
    witnesses = {}
    sizes = (8, 8, 7, 7) if players == 4 else (30//players,)*players
    for i in range(games):
        seed = start + i
        hands = deal(players, Random(seed))
        if tuple(map(len,hands)) != sizes or Counter(
            v for h in hands for v in h) != Counter(
                {r: 3 for r in range(1, 11)}):
            raise AssertionError("Original physical thirty-card deck")
        bseed, rseed = seed + 10000000, seed + 20000000
        b = private_first_round(hands, baseline, bseed)
        r = private_first_round(hands, random_policy, rseed)
        bc, rc = summarize_round(b), summarize_round(r)
        counts["champion"].update(bc)
        counts["uniform"].update(rc)
        for key in ("future_rank_triple", "rank_one_unique"):
            if bc[key] != rc[key]:
                direction = ("champion_yes_uniform_no" if bc[key] else
                             "uniform_yes_champion_no")
                discordance[key + "_" + direction] += 1
                witnesses.setdefault(key + "_" + direction, seed)
        if i < audit:
            # Original one-card engine, not another invocation of first-round
            # decision code, checks attributable sequence and actual result.
            for name, policy, first, randseed in (
                ("champion", baseline, b, bseed),
                ("uniform", random_policy, r, rseed),
            ):
                _, history = play(hands, policy, Random(randseed),
                                  trace=True, cards_per_turn=1)
                if history[0][0] != 1 or history[0][1] != first:
                    raise AssertionError(("Original-game first-round mismatch",
                                          name, players, seed, history[0]))
                t = 1
                singleton = {v for _, v in first
                             if sum(x == v for _, x in first) == 1}
                while t in singleton:
                    t += 1
                if history[0][2] != t:
                    raise AssertionError("Original-game progress mismatch")
        if (i+1) % 2500 == 0:
            print("H313_PROGRESS", players, start, i+1, flush=True)
    exact = exact_uniform_opening(players)
    if games == GAMES:
        for field, name in (
            ("future_rank_triple", "future_rank_triple"),
            ("rank_one_unique", "uniquely_count_rank_one"),
        ):
            p = float(exact[name])
            deviation = abs(counts["uniform"][field] - games*p)
            if deviation > 7 * sqrt(games*p*(1-p)):
                raise AssertionError(("Uniform null exceeds seven sigma",
                                      field, players, deviation))
    result = {
        "players": players, "start": start, "games": games,
        "exact_uniform": {k: {"numerator": v.numerator,
                              "denominator": v.denominator,
                              "probability": float(v)}
                          for k, v in exact.items()},
        "observed_first_round": {
            name: dict(sorted(c.items())) for name, c in counts.items()},
        "paired_discordance": dict(sorted(discordance.items())),
        "witness_seeds": witnesses,
        "independent_original_engine_first_round_audits": audit,
        "one_card_private_hands_public_attributable_plays": True,
        "full_game_victories_measured": False,
        "untouched_championship_holdouts_used": False
    }
    print("H313_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=PLAYERS)
    p.add_argument("start", type=int)
    p.add_argument("games", nargs="?", type=int, default=GAMES)
    p.add_argument("--audit", type=int, default=AUDIT)
    args = p.parse_args()
    cohort(args.players, args.start, args.games, args.audit)
