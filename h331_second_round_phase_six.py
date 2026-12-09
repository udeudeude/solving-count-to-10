"""H331 SIX phase-aware second-round charter, prospectively frozen.

Every playable move depends on the seat's own hand and public attributed
history, never hidden opponent cards. H317 first round, new rank-exposure
coordination in round TWO, H323 reference round THREE, and a correctly
reconstructed original-30-card posterior for final rounds.
"""\nfrom collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random
import argparse
import json

from game import deal, play
from h317_six_rank_firewall import H317Opening, H317CoherentSix
from h323_middle_round_codesign import H323Opening, H323CoherentSix
from h326_middle_round_pair_cert import H326CoherentSix
from h328_minimal_mutation_six import H328CoherentSix
from standard_champions import champion_standard
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from h322_temporal_failure_atlas import examine, death_by

STARTS = (3921060000, 3922060000)
GAMES = 300
CAP = 10000


@dataclass(frozen=True)
class H331Opening:
    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0 <= seat < 6:
            raise ValueError("H331 requires an active SIX own hand")
        if not history:
            return H317Opening("duplicate_cyclic")(
                hand, target, history, seat, rng)
        intended = H323Opening("certificate")(
            hand, target, history, seat, rng)
        # Reachable round-two phase charter; H326's guard was inert here.
        if len(history) != 1 or target > 10:
            return intended
        spent = Counter(v for _before, moves, _after in history
                        for _seat, v in moves)
        exposure = spent[target]
        if target not in hand:
            return intended
        if exposure == 2:
            # Exactly one physical copy survives; no collision is possible.
            return target
        if exposure != 0:
            return intended
        # All three target copies survive: one public nominee or a private
        # three-copy monopoly holder may claim, never both.
        owner = (target - 1 + len(history)) % 6
        if seat == owner or hand.count(target) == 3:
            return target
        if intended != target:
            return intended
        alternatives = [v for v in hand if v != target]
        if not alternatives:
            raise AssertionError("SIX round-two four-card hand lacks fallback")
        counts = Counter(hand)
        return min(alternatives,
                   key=lambda v: (v >= target, -counts[v], v))


@lru_cache(maxsize=200)
def h331_plan(public):
    if len(public) != 3:
        raise ValueError("H331 three-round public cutoff required")
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h331_phase",
        "initial", "portfolio")


@dataclass(frozen=True)
class H331CoherentSix:
    def __call__(self, hand, target, history, seat, rng):
        if len(history) != 3 or len(hand) != 2:
            return H331Opening()(hand, target, history, seat, rng)
        tables, mass, stats = h331_plan(tuple(history))
        if not tables:
            return H331Opening()(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H331 real private pair omitted", seat, own))
        if not 0 <= stats[1] <= stats[2] <= mass:
            raise AssertionError("H331 conditional objective unexpectedly lower")
        move = tables[seat][own]
        if move not in hand:
            raise AssertionError("H331 chose card outside own hand")
        return move


def exact_paired_p(rescues, regressions):
    n = rescues + regressions
    return (min(1.0, 2 * sum(comb(n, j)
                for j in range(min(rescues, regressions) + 1)) / 2 ** n)
            if n else 1.0)


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES:
        raise ValueError("outside frozen H331 development cohort")
    if not 0 <= audit <= games:
        raise ValueError("bad replay audit size")
    policies = {
        "H196": champion_standard(6),
        "H317": H317CoherentSix("duplicate_cyclic"),
        "H323": H323CoherentSix("certificate"),
        "H326": H326CoherentSix("obsolete"),
        "H328": H328CoherentSix(),
        "weak": H331Opening(),
        "H331": H331CoherentSix(),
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
        assert traces["H331"][:3] == traces["weak"][:3]
        assert traces["H331"][0] == traces["H317"][0]
        phase_target = traces["H331"][0][2]
        if phase_target <= 10:
            spent = Counter(v for _seat, v in traces["H331"][0][1])
            exposure = spent[phase_target]
            if exposure not in (0, 2, 3):
                raise AssertionError(("unreachable phase", exposure))
            totals["second_phase_" + str(exposure)] += 1
            claims = sum(v == phase_target
                         for _seat, v in traces["H331"][1][1])
            if exposure in (0, 2) and claims > 1:
                raise AssertionError("phase charter target collision")
            if exposure == 2 and claims != 1:
                raise AssertionError("surviving unique target unclaimed")
            totals["second_phase_claims"] += claims
        totals["round_two_changed_vs_H323"] += int(
            traces["H331"][1] != traces["H323"][1])
        totals["prefix_changed_vs_H326"] += int(
            traces["H331"][:3] != traces["H326"][:3])
        totals["prefix_changed_vs_H323"] += int(
            traces["H331"][:3] != traces["H323"][:3])
        for base in ("H196", "H317", "H323", "H326", "H328", "weak"):
            if wins["H331"] and not wins[base]:
                totals["rescue_vs_" + base] += 1
                witnesses.setdefault("rescue_vs_" + base, seed)
            if wins[base] and not wins["H331"]:
                totals["regression_vs_" + base] += 1
                witnesses.setdefault("regression_vs_" + base, seed)
        if len(traces["H331"]) > 3:
            public = tuple(traces["H331"][:3])
            tables, mass, stats = h331_plan(public)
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
                            H331Opening(), own, public, seat)
                        assert own in tables[seat]
                        assert tables[seat][own] in own
        if (i + 1) % 50 == 0:
            print("H331_PROGRESS", start, i + 1, flush=True)
    result = {
        "players": 6, "mode": "reachable_phase", "start": start, "games": games,
        "totals": dict(sorted(totals.items())),
        "paired_p": {
            base: exact_paired_p(totals["rescue_vs_" + base],
                                 totals["regression_vs_" + base])
            for base in ("H196", "H317", "H323", "H326", "H328", "weak")
        },
        "witness_seeds": witnesses,
        "independent_original_physical_replay": audit == games,
        "correct_new_original_deck_posterior": True,
        "untouched_championship_holdouts_used": False,
    }
    print("H331_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int, choices=STARTS)
    parser.add_argument("games", type=int, nargs="?", default=GAMES)
    parser.add_argument("--audit", type=int, default=GAMES)
    args = parser.parse_args()
    cohort(args.start, args.games, args.audit)
