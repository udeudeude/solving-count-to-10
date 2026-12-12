"""H599: third-order *hypothetical private-type* SIX posterior synergy.

Predeclared in H599_FROZEN_THREE_SEAT_POSTERIOR_SYNERGY.md.
Searches only triples of seat-types that coexist in a positive-mass H196
original-deal posterior world. This is a bounded local optimizer, not
an omniscient row replacement and not a global strategy optimum.
"""
import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h196_bidirectional_six import H196BidirectionalSix
from h438_pair_synergy_six import H438PairSynergySix
from exact_public_team_six import exact_public_team_plan_six
from standard_champions import pre_h191_standard

STARTS = (20589960000, 20589961000)
GAMES = 60


def triple_polish_exact(options, worlds, winner, original_tables, max_swaps=2):
    """Exact third-order Moebius correction, with strict positive improvements.

    Each indexed hypothetical world supplies ONLY six privately possible
    pair-types and its exact original-deal integer likelihood, never the
    acting players' real opponents. A proposed triple changes a full
    preagreed private-type codebook, not just a single omniscient world.
    """
    n = len(options)
    if n < 3 or not 1 <= max_swaps <= 2:
        raise ValueError("three or more seats and one/two triple moves required")
    if len(original_tables) != n or any(
            len(row) != len(opts) for row, opts in zip(original_tables, options)):
        raise ValueError("posterior table shape mismatch")
    tables = [list(x) for x in original_tables]
    for s, opts in enumerate(options):
        for j, (pair, _reference) in enumerate(opts):
            assert len(pair) == 2 and tables[s][j] in (0, 1)
            if pair[0] == pair[1]:
                assert tables[s][j] == 0

    def expected():
        return sum(w * winner(tuple(options[s][ix[s]][0][tables[s][ix[s]]]
                                    for s in range(n))) for ix, w in worlds)

    score = expected()
    accepted = 0
    for _iteration in range(max_swaps):
        single = defaultdict(int)
        pair_mixed = defaultdict(int)
        triple_mixed = defaultdict(int)
        for ix, weight in worlds:
            if weight <= 0 or len(ix) != n:
                raise AssertionError("malformed original physical posterior")
            movable = [s for s in range(n)
                       if options[s][ix[s]][0][0] != options[s][ix[s]][0][1]]
            # All worlds contribute lower-order effects, even when fewer
            # than three seats can change in this particular world.
            baseline_actions = tuple(
                options[s][ix[s]][0][tables[s][ix[s]]] for s in range(n))
            other_actions = tuple(
                options[s][ix[s]][0][1-tables[s][ix[s]]] for s in range(n))
            values = {}
            def value(mask):
                if mask not in values:
                    values[mask] = winner(tuple(
                        other_actions[s] if mask & (1 << s)
                        else baseline_actions[s] for s in range(n)))
                return values[mask]
            v0 = value(0)
            for s in movable:
                key = (s, ix[s])
                single[key] += weight * (value(1 << s) - v0)
            for a, b in combinations(movable, 2):
                ma, mb = 1 << a, 1 << b
                key = ((a, ix[a]), (b, ix[b]))
                pair_mixed[key] += weight * (
                    value(ma | mb) - value(ma) - value(mb) + v0)
            for a, b, c in combinations(movable, 3):
                ma, mb, mc = 1 << a, 1 << b, 1 << c
                key = ((a, ix[a]), (b, ix[b]), (c, ix[c]))
                triple_mixed[key] += weight * (
                    value(ma | mb | mc)
                    - value(ma | mb) - value(ma | mc) - value(mb | mc)
                    + value(ma) + value(mb) + value(mc) - v0)
        # Only cooccurring posterior triples are searched; this is a
        # declared heuristic restriction, not an exhaustive global optimum.
        gain_best, key_best = 0, None
        for key in sorted(triple_mixed):
            a, b, c = key
            gain = (single[a] + single[b] + single[c]
                    + pair_mixed[(a, b)] + pair_mixed[(a, c)]
                    + pair_mixed[(b, c)] + triple_mixed[key])
            if gain > gain_best:
                gain_best, key_best = gain, key
        if key_best is None:
            break
        for seat, kind in key_best:
            tables[seat][kind] ^= 1
        verified = expected()
        if verified != score + gain_best:
            raise AssertionError(("third-order finite difference failed",
                                  score, gain_best, verified, key_best))
        score = verified
        accepted += 1
    return tables, score, accepted


@dataclass(frozen=True)
class H599TripleSix:
    def __call__(self, hand, target, history, seat, rng):
        if len(history) != 3 or len(hand) != 2:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        tables, mass, _stats = exact_public_team_plan_six(
            tuple(history), 10000, 2, "best", "h116", "initial",
            "portfolio", True, True)
        if not tables:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("real own type excluded", seat, own))
        action = tables[seat][own]
        assert action in hand and mass > 0
        return action


def paired(candidate, control):
    assert len(candidate) == len(control) >= 2
    rescues = sum(bool(x) and not bool(y) for x, y in zip(candidate, control))
    regressions = sum(bool(y) and not bool(x) for x, y in zip(candidate, control))
    m = rescues + regressions
    p = (min(1.0, 2 * sum(comb(m, j)
                         for j in range(min(rescues, regressions) + 1)) / 2**m)
         if m else 1.0)
    return dict(rescues=rescues, regressions=regressions,
                delta_pp=100*(rescues-regressions)/len(candidate),
                exact_two_sided_p=p)


def cohort(start, games=GAMES):
    if start not in STARTS or games != GAMES:
        raise ValueError("only frozen H599 physical development cohorts")
    flags = {name: bytearray(games) for name in ("H196", "H438", "H599")}
    counts = Counter()
    first = {}
    for k in range(games):
        seed = start + k
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,)*6
        assert Counter(v for h in physical for v in h) == Counter(
            {v: 3 for v in range(1, 11)})
        traces = {}
        for name, policy in (("H196", H196BidirectionalSix()),
                             ("H438", H438PairSynergySix()),
                             ("H599", H599TripleSix())):
            won, hist = play(physical, policy, Random(seed + 10000000),
                             trace=True, cards_per_turn=1)
            assert len(hist) <= 5 and (won or len(hist) == 5)
            assert all(tuple(s for s, _v in moves) == tuple(range(6))
                       for _t, moves, _after in hist)
            assert (independent_replay(physical, hist) > 10) == won
            flags[name][k] = int(won)
            traces[name] = hist
        assert traces["H196"][:3] == traces["H438"][:3] == traces["H599"][:3]
        counts["traces_changed_H599_vs_H196"] += (
            traces["H599"] != traces["H196"])
        counts["traces_changed_H599_vs_H438"] += (
            traces["H599"] != traces["H438"])
        if len(traces["H196"]) > 3:
            public = tuple(traces["H196"][:3])
            older, mass0, stats0 = exact_public_team_plan_six(
                public, 10000, 2, "best", "h116", "initial", "portfolio")
            pair, mass1, stats1 = exact_public_team_plan_six(
                public, 10000, 2, "best", "h116", "initial", "portfolio", True)
            three, mass2, stats2 = exact_public_team_plan_six(
                public, 10000, 2, "best", "h116", "initial",
                "portfolio", True, True)
            assert bool(older) == bool(pair) == bool(three)
            assert mass0 == mass1 == mass2 and (
                stats0[2] <= stats1[2] <= stats2[2])
            if three:
                counts["eligible"] += 1
                counts["strict_posterior_gain_over_pair"] += (
                    stats2[2] > stats1[2])
                counts["strict_posterior_gain_over_H196"] += (
                    stats2[2] > stats0[2])
                counts["posterior_worlds"] += stats2[0]
                counts["accepted_triple_flips"] += (
                    (stats2[3] - stats1[3]) // 3)
                # Validate all six true private types are in public support.
                residual = [list(h) for h in physical]
                for _t, moves, _after in public:
                    for s, v in moves:
                        residual[s].remove(v)
                for s in range(6):
                    actual = tuple(sorted(residual[s]))
                    assert actual in three[s], (seed, s, actual)
            else:
                counts["fallback"] += 1
        for candidate in ("H438", "H599"):
            for control in ("H196", "H438"):
                if candidate == control:
                    continue
                if flags[candidate][k] and not flags[control][k]:
                    first.setdefault(candidate + "_rescues_" + control, seed)
                if flags[control][k] and not flags[candidate][k]:
                    first.setdefault(candidate + "_regresses_" + control, seed)
        if (k+1) % 10 == 0:
            print("H599_PROGRESS", start, k+1, flush=True)
    out = dict(experiment="H599", players=6, start=start, games=games,
               wins={k:sum(v) for k,v in flags.items()},
               comparison={name:paired(flags[name],flags["H196"])
                           for name in ("H438", "H599")},
               H599_vs_H438=paired(flags["H599"],flags["H438"]),
               flags_hex={name:bytes(v).hex() for name,v in flags.items()},
               mechanism=dict(counts), first_witnesses=first,
               scope="Frozen SIX development original 30-card games, no hidden hands, no untouched championship holdouts, exact posterior nonregression is not pointwise outcome nonregression.")
    print("H599_COMPLETE " + json.dumps(out, sort_keys=True), flush=True)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--games", type=int, default=GAMES)
    args = parser.parse_args()
    cohort(args.start, args.games)
