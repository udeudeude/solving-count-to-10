"""Frozen H642 mask9 FOUR complete-game killer, 30 original deals x two blocks.

Critically: round-seven belief is reconditioned under THIS altered first row,
not borrowed from the actual H384 champion's distinct public policy.
H642 opening statistics alone do not establish any advantage in victories.
"""
import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible, subtract, weight_of_world, winner
from h384_early_slot_coherent_four import H384Opening
from h637_tiered_filler_information import CHART, first_action
from standard_champions import champion_standard

STARTS = (20709040000, 20709050000)
GAMES = 30
LOW_SEATS = frozenset((0, 3))


@dataclass(frozen=True)
class H642NewOpening:
    """First row H637 private certificate / H642 mask9; then FULL H384 opening."""

    def __call__(self, hand, target, history, seat, rng):
        if len(history):
            return H384Opening()(hand, target, history, seat, rng)
        if not 0 <= seat < 4 or not hand or target != 1:
            raise ValueError("original FOUR initial attributable decision only")
        mine = Counter(hand)
        for rank, nominees in enumerate(CHART[4], 1):
            if mine[rank] >= 2 or (mine[rank] == 1 and seat in nominees):
                return rank
        filler = [v for v in mine if v >= 4]
        if filler:
            return min(filler) if seat in LOW_SEATS else max(filler)
        return max(v for v in mine if v <= 3)


@lru_cache(maxsize=256)
def h642_coherent_plan(public):
    """Exact ORIGINAL-30-card initial likelihood under the H642 changed opening.

    No actual hidden cards appear here. The input consists solely of six
    publicly attributable rows. Return contingent tables for long seats 0/1.
    """
    public = tuple(public)
    if len(public) != 6 or any(
        tuple(s for s, _v in moves) != (0, 1, 2, 3)
        for _t, moves, _u in public
    ):
        raise ValueError("six full attributable FOUR rows required")
    spent = Counter(v for _t, moves, _u in public for _s, v in moves)
    remaining = tuple(3 - spent[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 6:
        raise ValueError("invalid original 30-card residual pool")
    opening = H642NewOpening()
    pairs = tuple(pair for pair in combinations_with_replacement(range(1, 11), 2)
                  if subtract(remaining, pair) is not None)
    singles = tuple((v,) for v in range(1, 11) if remaining[v-1])
    allowed = tuple(tuple(h for h in (pairs if seat < 2 else singles)
                          if compatible(public, seat, h, opening))
                    for seat in range(4))
    if any(not a for a in allowed):
        raise AssertionError("H642 changed-opening original posterior empty")
    worlds = []
    for h0 in allowed[0]:
        l0 = subtract(remaining, h0)
        for h1 in allowed[1]:
            l1 = subtract(l0, h1)
            if l1 is None:
                continue
            for h2 in allowed[2]:
                l2 = subtract(l1, h2)
                if l2 is None:
                    continue
                for h3 in allowed[3]:
                    l3 = subtract(l2, h3)
                    if l3 is None or any(l3):
                        continue
                    hands = (h0, h1, h2, h3)
                    weight = weight_of_world(public, hands, remaining, "initial")
                    payoffs = tuple(winner(public[-1][2], *hands, a, b)
                                    for a in h0 for b in h1)
                    assert weight > 0 and len(payoffs) == 4
                    worlds.append((h0, h1, weight, payoffs))
    if not worlds:
        raise AssertionError("no changed-opening physical four-seat world")

    types = {seat: sorted({w[seat] for w in worlds}) for seat in (0, 1)}
    grouped = {seat: defaultdict(list) for seat in (0, 1)}
    for w in worlds:
        grouped[0][w[0]].append(w)
        grouped[1][w[1]].append(w)

    def initialize(label):
        flags = {"low": (0, 0), "high": (1, 1),
                 "low_high": (0, 1), "high_low": (1, 0)}[label]
        return {s: {h: flags[s] for h in types[s]} for s in (0, 1)}

    def score(actions):
        return sum(weight * payoff[2*actions[0][h0] + actions[1][h1]]
                   for h0, h1, weight, payoff in worlds)

    def improve(actions, order):
        for _ in range(4):
            changed = 0
            for seat in order:
                for hand in types[seat]:
                    if hand[0] == hand[1]:
                        continue
                    values = [0, 0]
                    for h0, h1, weight, payoff in grouped[seat][hand]:
                        other = actions[1-seat][h1 if seat == 0 else h0]
                        for action in (0, 1):
                            idx = 2*action + other if seat == 0 else 2*other + action
                            values[action] += weight * payoff[idx]
                    if values[0] != values[1]:
                        new = int(values[1] > values[0])
                        changed += (actions[seat][hand] != new)
                        actions[seat][hand] = new
            if not changed:
                break
        return actions

    best = initialize("low")
    best_score = score(best)
    for label in ("low", "high", "low_high", "high_low"):
        for order in ((0, 1), (1, 0)):
            candidate = improve(initialize(label), order)
            value = score(candidate)
            if value > best_score:
                best, best_score = candidate, value
    mass = sum(w[2] for w in worlds)
    assert 0 <= best_score <= mass
    return ({seat: {h: h[best[seat][h]] for h in types[seat]}
             for seat in (0, 1)}, (len(worlds), mass, best_score))


@dataclass(frozen=True)
class H642CoherentFour:
    def __call__(self, hand, target, history, seat, rng):
        if len(history) < 6:
            return H642NewOpening()(hand, target, history, seat, rng)
        if len(history) != 6 or seat not in (0, 1) or len(hand) == 1:
            if len(hand) == 1:
                return hand[0]
            raise ValueError("only seventh legal four-seat row expected")
        if len(hand) != 2:
            raise AssertionError("long FOUR seat must hold two cards")
        tables, _stats = h642_coherent_plan(tuple(history))
        private = tuple(sorted(hand))
        if private not in tables[seat]:
            raise AssertionError(("changed original posterior omitted OWN hand",
                                  seat, private))
        selected = tables[seat][private]
        assert selected in hand
        return selected


def paired(new, old):
    r = sum(a and not b for a,b in zip(new,old))
    l = sum(b and not a for a,b in zip(new,old))
    m = r+l
    p = min(1.0, 2*sum(comb(m,j) for j in range(min(r,l)+1))/2**m) if m else 1.0
    return {"rescues":r, "regressions":l,
            "delta_percentage_points":100*(r-l)/len(new), "exact_p":p}


def residual_after(original, rows):
    left = [list(h) for h in original]
    for _t, moves, _u in rows:
        for seat, value in moves:
            left[seat].remove(value)
    return tuple(tuple(sorted(h)) for h in left)


def cohort(start, games=GAMES):
    if start not in STARTS or games != GAMES:
        raise ValueError("only two frozen 30-deal killer blocks")
    flags = {k:bytearray() for k in ("H384", "H642_coherent")}
    diagnostics = Counter()
    first = {}
    for i in range(games):
        seed = start+i
        original = deal(4, Random(seed))
        assert tuple(map(len, original)) == (8, 8, 7, 7)
        assert Counter(x for h in original for x in h) == Counter(
            {rank: 3 for rank in range(1, 11)})
        histories = {}
        for name, policy in (("H384", champion_standard(4)),
                             ("H642_coherent", H642CoherentFour())):
            won, history = play(original, policy, Random(seed+10000000),
                                trace=True, cards_per_turn=1)
            assert len(history) <= 7 and (won or len(history) == 7)
            assert (independent_replay(original, history) > 10) == won
            assert all(tuple(s for s, _v in moves) == (0, 1, 2, 3)
                       for _t, moves, _u in history)
            flags[name].append(int(won))
            histories[name] = history
        candidate = histories["H642_coherent"]
        actions = dict(candidate[0][1])
        for seat in range(4):
            count = tuple(Counter(original[seat])[v] for v in range(1, 11))
            expected = first_action(count, seat, 4,
                                    "low" if seat in LOW_SEATS else "high")
            assert actions[seat] == expected, ("H642 chart mismatch", seed, seat)
        if len(candidate) >= 7 and candidate[5][2] <= 10:
            private = residual_after(original, candidate[:6])
            tables, stats = h642_coherent_plan(candidate[:6])
            assert stats[0] > 0 and stats[1] >= stats[2] >= 0
            for seat in (0, 1):
                assert private[seat] in tables[seat], ("private leak/support", seed, seat)
            diagnostics["coherent_last_row"] += 1
            diagnostics["posterior_worlds"] += stats[0]
        if histories["H384"][0] != candidate[0]:
            diagnostics["first_row_changed"] += 1
            first.setdefault("first_different_opening", seed)
        if flags["H642_coherent"][-1] and not flags["H384"][-1]:
            first.setdefault("first_rescue", seed)
        if flags["H384"][-1] and not flags["H642_coherent"][-1]:
            first.setdefault("first_regression", seed)
    result = {"experiment":"campaign_H642_coherent_FOUR",
              "start":start, "games":games,
              "wins":{k:sum(v) for k,v in flags.items()},
              "paired":paired(flags["H642_coherent"], flags["H384"]),
              "flags_hex":{k:bytes(v).hex() for k,v in flags.items()},
              "first_witnesses":first, "diagnostics":dict(diagnostics),
              "all_original_30_card_seven_round_games_replayed":True,
              "new_opening_original_likelihood_reconstructed":True,
              "championship_holdouts_used":False}
    print("CAMPAIGN_H642_COHERENT "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",required=True,type=int,choices=STARTS)
    ap.add_argument("--games",type=int,default=GAMES)
    a=ap.parse_args()
    cohort(a.start,a.games)
