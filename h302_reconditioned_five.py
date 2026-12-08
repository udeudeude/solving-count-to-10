"""H302: fully reconditioned FIVE posterior after H295's altered four-round opening.

Preserve H295's first FOUR original 30-card turns (H292's rank1/2 codebook
and H295's public second-round repair); replace only the FINAL TWO-CARD
Bayesian team plan. Unlike splicing H216 blindly, enumerate physical original
deals compatible with ACTUAL H295 actions, with exact labeled-card weights.
Live policies inspect only own cards plus attributable public history.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from math import factorial, prod, comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from game import deal, play
from final_round_reservation import independent_replay
from h295_posterior_repair import H295PosteriorRepair
from standard_champions import champion_standard

CAP = 5000
STARTS = (2302305000, 2303305000)
GAMES = 300


@lru_cache(maxsize=96)
def h302_five_plan(public):
    """(tables, physical original-deal weight, exact diagnostics).

    Baseline terminal choices come from H295. All compatible hypothetical
    current private pairs are reconstructed back to six original cards.
    Strict posterior conditioned on the FULL four-round public H295 history.
    """
    public = tuple(public)
    if len(public) != 4 or any(tuple(p for p, _ in moves) !=
                              (0, 1, 2, 3, 4) for _, moves, _ in public):
        raise ValueError("FIVE exact four-round attributable public history required")
    target = public[-1][2]
    spent = Counter(v for _, moves, _ in public for _, v in moves)
    remaining = tuple(3 - spent[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 10:
        raise ValueError("Not a physically legal remaining original 30-card deck")
    if target > 10 or any(remaining[v - 1] == 0 for v in range(target, 11)):
        return (), 0, (0, 0, 0, "physically_unwinnable", 0)
    reference = H295PosteriorRepair(5)
    pool = [v for v in range(1, 11) for _ in range(remaining[v - 1])]
    possibilities = candidate_pairs(pool)
    played = [Counter(v for _, moves, _ in public for p, v in moves if p == seat)
              for seat in range(5)]
    options, divisors = [], []
    for seat in range(5):
        loc, div = [], []
        for pair in possibilities:
            if not prior_play_compatible(reference, pair, public, seat):
                continue
            action = reference(pair, target, public, seat, Random(0))
            if action not in pair:
                raise AssertionError("Illegal H295 hypothetical fallback")
            loc.append((pair, pair.index(action)))
            div.append(prod(factorial(played[seat][v] + pair.count(v))
                            for v in range(1, 11)))
        if not loc:
            raise AssertionError(("No compatible H295 five-player private pair", seat))
        options.append(tuple(loc))
        divisors.append(tuple(div))

    @lru_cache(maxsize=None)
    def count_worlds(seat, left):
        if seat == 5:
            return int(not any(left))
        total = 0
        for pair, _ in options[seat]:
            a, b = pair[0] - 1, pair[1] - 1
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            total += count_worlds(seat + 1, tuple(nxt))
        return total

    nworlds = count_worlds(0, remaining)
    if nworlds == 0:
        raise AssertionError("Actual H295 public history has zero coherent worlds")
    if nworlds > CAP:
        return (), 0, (nworlds, 0, 0, "capped_fallback", 0)

    index_worlds = []
    chosen = [0] * 5
    def enumerate_worlds(seat, left, divisor):
        if seat == 5:
            if any(left):
                raise AssertionError("leftover cards after complete original world")
            numerator = 6**10
            if numerator % divisor:
                raise AssertionError("Nonintegral original physical posterior weight")
            index_worlds.append((tuple(chosen), numerator // divisor))
            return
        for ix, (pair, _) in enumerate(options[seat]):
            a, b = pair[0] - 1, pair[1] - 1
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            chosen[seat] = ix
            enumerate_worlds(seat + 1, tuple(nxt),
                             divisor * divisors[seat][ix])

    enumerate_worlds(0, remaining, 1)
    if len(index_worlds) != nworlds:
        raise AssertionError("World count did not match enumeration")
    mass = sum(w for _, w in index_worlds)
    if not 0 < mass <= factorial(30) // factorial(6)**5:
        raise AssertionError("Impossible original physical posterior mass")

    @lru_cache(maxsize=65536)
    def winner(actions):
        counts = [0] * 10
        for value in actions:
            counts[value - 1] += 1
        return int(win_from_fourth(target, tuple(counts), remaining))

    original = [[action for _, action in opts] for opts in options]
    def world_actions(indexes, tables):
        return tuple(options[seat][indexes[seat]][0][tables[seat][indexes[seat]]]
                     for seat in range(5))
    def score(tables):
        return sum(weight * winner(world_actions(idxs, tables))
                   for idxs, weight in index_worlds)
    def improve(tables, order):
        for _ in range(4):
            flips = 0
            for seat in order:
                gains = [0] * len(options[seat])
                for idxs, weight in index_worlds:
                    ix = idxs[seat]
                    pair, _ = options[seat][ix]
                    if pair[0] == pair[1]:
                        continue
                    now = list(world_actions(idxs, tables))
                    old = winner(tuple(now))
                    now[seat] = pair[1 - tables[seat][ix]]
                    gains[ix] += weight * (winner(tuple(now)) - old)
                for ix, gain in enumerate(gains):
                    if gain > 0:
                        tables[seat][ix] = 1 - tables[seat][ix]
                        flips += 1
            if not flips:
                break
        return tables

    def starting(label):
        if label == "baseline":
            return [row[:] for row in original]
        if label == "low":
            return [[0] * len(opts) for opts in options]
        if label == "high":
            return [[1] * len(opts) for opts in options]
        if label == "inverse":
            return [[1 - x for x in row] for row in original]
        if label == "even_high":
            return [[int(seat % 2 == 0)] * len(opts)
                    for seat, opts in enumerate(options)]
        if label == "odd_high":
            return [[int(seat % 2 == 1)] * len(opts)
                    for seat, opts in enumerate(options)]
        raise ValueError("Invalid frozen portfolio start")

    old_score = score(original)
    best_score, best_tables, best_label = (
        old_score, [row[:] for row in original], "H295")
    for name in ("baseline", "low", "high", "inverse", "even_high", "odd_high"):
        for order in (tuple(range(5)), tuple(reversed(range(5)))):
            trial = improve(starting(name), order)
            got = score(trial)
            if got > best_score:
                best_score, best_tables, best_label = got, trial, name

    if not 0 <= old_score <= best_score <= mass:
        raise AssertionError("Exact posterior optimization regressed")
    changes = sum(best_tables[s][ix] != original[s][ix]
                  for s in range(5) for ix, (pair, _) in enumerate(options[s])
                  if pair[0] != pair[1])
    tables = tuple({pair: pair[best_tables[s][ix]]
                    for ix, (pair, _) in enumerate(options[s])}
                   for s in range(5))
    return tables, mass, (nworlds, old_score, best_score, best_label, changes)


class H302ReconditionedFive:
    def __init__(self):
        self.opening = H295PosteriorRepair(5)

    def __call__(self, hand, target, history, seat, rng):
        fallback = self.opening(hand, target, history, seat, rng)
        if len(history) != 4 or len(hand) != 2:
            return fallback
        tables, _mass, _info = h302_five_plan(tuple(history))
        if not tables:
            return fallback
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("TRUE own pair excluded from H302 coherent posterior",
                                  seat, own))
        move = tables[seat][own]
        if move not in hand:
            raise AssertionError("H302 illegal physical play")
        return move


def exact_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.0
    return min(1.0, 2 * sum(comb(n, k) for k in
                            range(min(rescues, regressions) + 1)) / 2**n)


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("FIVE frozen independent H302 blocks only")
    policies = {"H216": champion_standard(5),
                "H295": H295PosteriorRepair(5),
                "H302": H302ReconditionedFive()}
    sums = Counter()
    examples = {}
    for i in range(games):
        seed = start + i
        cards = deal(5, Random(seed))
        assert tuple(map(len, cards)) == (6,) * 5
        wins, histories = {}, {}
        for name, rule in policies.items():
            won, public = play(cards, rule, Random(seed + 10000000),
                               trace=True, cards_per_turn=1)
            wins[name] = won
            histories[name] = public
            sums[name + "_wins"] += int(won)
            if i < audit:
                assert (independent_replay(cards, public) > 10) == won
                assert all(tuple(s for s, _ in moves) == tuple(range(5))
                           for _, moves, _ in public)
        assert histories["H295"][:4] == histories["H302"][:4]
        sums["whole_trace_changed_H295_vs_H302"] += int(
            histories["H295"] != histories["H302"])
        if len(histories["H302"]) > 4:
            tables, mass, info = h302_five_plan(tuple(histories["H302"][:4]))
            sums["eligible_posteriors"] += int(bool(tables))
            sums["capped_posteriors"] += int(info[3] == "capped_fallback")
            if tables:
                n, before, after, label, changes = info
                assert 0 <= before <= after <= mass
                sums["strict_exact_conditional_gains"] += int(after > before)
                if i < audit:
                    remainder = [list(h) for h in cards]
                    for _, moves, _ in histories["H302"][:4]:
                        for seat, v in moves:
                            remainder[seat].remove(v)
                    for seat in range(5):
                        own = tuple(sorted(remainder[seat]))
                        assert prior_play_compatible(
                            H295PosteriorRepair(5), own,
                            histories["H302"][:4], seat)
                        assert own in tables[seat]
        for base in ("H216", "H295"):
            if wins["H302"] and not wins[base]:
                sums["rescue_vs_" + base] += 1
                examples.setdefault("rescue_vs_" + base, seed)
            elif wins[base] and not wins["H302"]:
                sums["regression_vs_" + base] += 1
                examples.setdefault("regression_vs_" + base, seed)
        if (i + 1) % 50 == 0:
            print("H302_PROGRESS", start, i + 1, dict(sums), flush=True)
    report = {"start": start, "games": games, "players": 5,
              "counts": dict(sorted(sums.items())),
              "paired_exact_p": {
                  b: exact_p(sums["rescue_vs_" + b],
                             sums["regression_vs_" + b]) for b in ("H216", "H295")},
              "witnesses": examples, "unchanged_first_four_H295": True,
              "new_prior": "complete original 30-card physical 4-round H295 posterior",
              "not_a_promoted_champion": True}
    print("H302_COMPLETE " + json.dumps(report, sort_keys=True), flush=True)
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("start", type=int, choices=STARTS)
    p.add_argument("games", nargs="?", type=int, default=GAMES)
    p.add_argument("--audit", type=int, default=GAMES)
    a = p.parse_args()
    cohort(a.start, a.games, a.audit)
