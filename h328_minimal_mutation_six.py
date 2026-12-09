"""H328 prospective SIX minimal-mutation private-pair charter.

One physical card per active SIX seat, publicly attributable simultaneous plays.
Keep H317 first round. In middle rounds, retain H323's own-hand intended move
unless one already-spent target copy makes collision control necessary:
 - nominated owner and private both-survivors holder claim the target;
 - a singleton nonowner substitutes ONLY when old action was target.
No other player's hidden hand is examined. Original-deck posterior uses a NEW
h328_minimal identifier, never H326's incompatible altered opening.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random
import argparse
import json

from game import deal, play
from h317_six_rank_firewall import H317Opening, H317CoherentSix
from h323_middle_round_codesign import H323Opening, H323CoherentSix
from h326_middle_round_pair_cert import H326CoherentSix, check_certificate_trace
from standard_champions import champion_standard
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from h322_temporal_failure_atlas import examine, death_by

STARTS = (3821060000, 3822060000)
GAMES = 300
CAP = 10000


@dataclass(frozen=True)
class H328Opening:
    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0 <= seat < 6:
            raise ValueError("H328 requires an active SIX own hand")
        if not history:
            return H317Opening("duplicate_cyclic")(
                hand, target, history, seat, rng)
        intended = H323Opening("certificate")(
            hand, target, history, seat, rng)
        if len(history) >= 3 or target > 10:
            return intended
        spent = Counter(v for _before, moves, _after in history
                        for _seat, v in moves)
        if spent[target] != 1 or target not in hand:
            return intended
        owner = (target - 1 + len(history)) % 6
        if seat == owner or hand.count(target) == 2:
            return target
        assert hand.count(target) == 1 and len(hand) >= 3
        if intended != target:
            # Core hypothesis: do NOT mutate a move that was already safe.
            return intended
        alternatives = [v for v in hand if v != target]
        assert alternatives
        counts = Counter(hand)
        return min(alternatives,
                   key=lambda v: (v >= target, -counts[v], v))


@lru_cache(maxsize=200)
def h328_plan(public):
    if len(public) != 3:
        raise ValueError("H328 three-round public cutoff required")
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h328_minimal",
        "initial", "portfolio")


@dataclass(frozen=True)
class H328CoherentSix:
    def __call__(self, hand, target, history, seat, rng):
        if len(history) != 3 or len(hand) != 2:
            return H328Opening()(hand, target, history, seat, rng)
        tables, mass, stats = h328_plan(tuple(history))
        if not tables:
            return H328Opening()(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H328 real private pair omitted", seat, own))
        if not 0 <= stats[1] <= stats[2] <= mass:
            raise AssertionError("H328 conditional objective unexpectedly lower")
        move = tables[seat][own]
        if move not in hand:
            raise AssertionError("H328 chose card outside own hand")
        return move


def exact_paired_p(rescues, regressions):
    n = rescues + regressions
    return (min(1.0, 2 * sum(comb(n, j)
                for j in range(min(rescues, regressions) + 1)) / 2 ** n)
            if n else 1.0)


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES:
        raise ValueError("outside frozen H328 development cohort")
    if not 0 <= audit <= games:
        raise ValueError("bad replay audit size")
    policies = {
        "H196": champion_standard(6),
        "H317": H317CoherentSix("duplicate_cyclic"),
        "H323": H323CoherentSix("certificate"),
        "H326": H326CoherentSix("obsolete"),
        "weak": H328Opening(),
        "H328": H328CoherentSix(),
    }
    totals, witnesses = Counter(), {}
    for i in range(games):
        seed = start + i
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,) * 6
        assert Counter(v for hand in physical for v in hand) == Counter(
            {v: 3 for v in range(1, 11)})
        traces, wins = {}, {}
        for label, policy in policies.items():
            won, trace = play(physical, policy, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
            traces[label], wins[label] = trace, won
            totals[label + "_wins"] += int(won)
            if i < audit:
                assert (independent_replay(physical, trace) > 10) == won
                assert all(tuple(seat for seat, _v in choices)
                           == tuple(range(6))
                           for _before, choices, _after in trace)
            info = examine(physical, trace, won)
            for rd in (1, 2, 3):
                totals[label + "_alive_after_" + str(rd)] += int(
                    not death_by(info, rd))
        assert traces["H328"][:3] == traces["weak"][:3]
        assert traces["H328"][0] == traces["H317"][0]
        exposed, counted = check_certificate_trace(traces["H328"])
        totals["protected_middle_opportunities"] += exposed
        totals["target_claims_in_protected_rounds"] += counted
        totals["prefix_changed_vs_H326"] += int(
            traces["H328"][:3] != traces["H326"][:3])
        totals["prefix_changed_vs_H323"] += int(
            traces["H328"][:3] != traces["H323"][:3])
        for base in ("H196", "H317", "H323", "H326", "weak"):
            if wins["H328"] and not wins[base]:
                totals["rescue_vs_" + base] += 1
                witnesses.setdefault("rescue_vs_" + base, seed)
            if wins[base] and not wins["H328"]:
                totals["regression_vs_" + base] += 1
                witnesses.setdefault("regression_vs_" + base, seed)
        if len(traces["H328"]) > 3:
            public = tuple(traces["H328"][:3])
            tables, mass, stats = h328_plan(public)
            totals["eligible_public_plan"] += int(bool(tables))
            totals["capped_public_plan"] += int(
                not tables and stats[0] > CAP)
            if tables:
                assert 0 <= stats[1] <= stats[2] <= mass
                totals["strict_posterior_gain"] += int(stats[2] > stats[1])
                if i < audit:
                    remaining = [list(hand) for hand in physical]
                    for _before, moves, _after in public:
                        for seat, value in moves:
                            remaining[seat].remove(value)
                    for seat, hand in enumerate(remaining):
                        own = tuple(sorted(hand))
                        assert prior_play_compatible(
                            H328Opening(), own, public, seat)
                        assert own in tables[seat]
                        assert tables[seat][own] in own
        if (i + 1) % 50 == 0:
            print("H328_PROGRESS", start, i + 1, flush=True)
    result = {
        "players": 6, "mode": "minimal", "start": start, "games": games,
        "totals": dict(sorted(totals.items())),
        "paired_p": {
            base: exact_paired_p(totals["rescue_vs_" + base],
                                 totals["regression_vs_" + base])
            for base in ("H196", "H317", "H323", "H326", "weak")
        },
        "witness_seeds": witnesses,
        "independent_original_physical_replay": audit == games,
        "correct_new_original_deck_posterior": True,
        "untouched_championship_holdouts_used": False,
    }
    print("H328_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int, choices=STARTS)
    parser.add_argument("games", type=int, nargs="?", default=GAMES)
    parser.add_argument("--audit", type=int, default=GAMES)
    args = parser.parse_args()
    cohort(args.start, args.games, args.audit)
