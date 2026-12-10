"""H363: true SIX complete-game 2x2 rank5 certificate / high-cycle factorial.

FROZEN prospective protocol: H363_FROZEN_FACTORIAL_FIFTH_RANK_SIX.md.
No real opponent private hand is ever passed to a player's policy.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb, sqrt
from random import Random
import argparse
import json

from game import deal, play
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from h355_rank_four_firebreak import first_card as old_first
from h360_five_rank_full_cover_six import first_card as protected_new_first
from h362_rank_five_noninterference import cycle_only_bridge
from standard_champions import champion_standard, pre_h126_six, pre_h191_standard

MODES = ("00", "01", "10", "11")
STARTS = (18161000000, 18162000000)
GAMES = 300
CAP = 10000


def first_card(hand, seat, mode):
    """Choose entirely from own original five cards and pre-agreed chart."""
    if mode not in MODES or not 0 <= seat < 6 or len(hand) != 5:
        raise ValueError("SIX, five original cards, one of frozen four modes")
    if mode == "00":
        return old_first(hand, seat, 6, "idle_cycle5")
    if mode == "01":
        return cycle_only_bridge(hand, seat)
    if mode == "11":
        return protected_new_first(hand, seat, "chain")
    # New rank5-guard-only arm with the OLD modulo-six high-card cycle.
    for rank, nominees in ((1, (0,)), (2, (1,)),
                           (3, (2, 3)), (4, (4,))):
        if rank in hand and (hand.count(rank) >= 2 or seat in nominees):
            return rank
    if 5 in hand and (hand.count(5) >= 2 or seat == 5):
        return 5
    high = [v for v in hand if v >= 6]
    if not high:
        raise AssertionError(("protected FIVE-chart cannot strand a seat",
                              seat, hand))
    return min(high, key=lambda rank: ((rank - 5 - seat) % 6, rank))


@dataclass(frozen=True)
class H363Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("not a frozen H363 mode")

    def __call__(self, hand, target, history, seat, rng):
        if not history:
            if target != 1:
                raise AssertionError("first original target should be one")
            return first_card(hand, seat, self.mode)
        if len(history) < 3:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        return pre_h126_six()(hand, target, history, seat, rng)


@lru_cache(maxsize=256)
def h363_plan(public, mode):
    if len(public) != 3 or mode not in MODES:
        raise ValueError("requires THREE complete public SIX rounds")
    # Distinct original 30-card likelihoods; no shared H196/H360 inference.
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h363_" + mode,
        "initial", "portfolio")


@dataclass(frozen=True)
class H363CoherentSix:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("not a frozen H363 mode")

    def __call__(self, hand, target, history, seat, rng):
        opening = H363Opening(self.mode)
        if len(history) != 3 or len(hand) != 2:
            return opening(hand, target, history, seat, rng)
        tables, mass, info = h363_plan(tuple(history), self.mode)
        if not tables:
            return opening(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("ORIGINAL posterior support excluded real",
                                  self.mode, seat, own))
        if not 0 <= info[1] <= info[2] <= mass:
            raise AssertionError("original conditioned optimization regressed")
        chosen = tables[seat][own]
        if chosen not in hand:
            raise AssertionError("policy chose absent original physical card")
        return chosen


def exact_p(rescues, regressions):
    n = rescues + regressions
    return min(1.0, 2 * sum(comb(n, i) for i in
                           range(min(rescues, regressions) + 1)) / 2**n) if n else 1.0


def estimate(s, q, n):
    """Paired sample mean and 95% halfwidth, no independence of four arms."""
    mean = s / n
    se = sqrt(max(0, q - s*s/n) / (n * (n - 1))) if n > 1 else 0
    return {"mean": mean, "standard_error": se, "halfwidth_95": 1.96*se}


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("H363 frozen source original SIX development only")
    policies = {"H196": champion_standard(6)}
    for mode in MODES:
        policies["H363_" + mode] = H363CoherentSix(mode)
    stats = Counter()
    first = {}
    contrasts = ("guard_main", "cycle_main", "interaction")
    sum_effect = Counter()
    square_effect = Counter()

    for index in range(games):
        seed = start + index
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,) * 6
        assert Counter(v for h in physical for v in h) == Counter(
            {v: 3 for v in range(1, 11)})
        outcomes = {}
        traces = {}
        row_actions = {}
        for name, policy in policies.items():
            won, hist = play(physical, policy, Random(seed + 10_000_000),
                             trace=True, cards_per_turn=1)
            assert len(hist) <= 5
            assert all(tuple(seat for seat, _ in moves) == tuple(range(6))
                       for _before, moves, _after in hist)
            if index < audit:
                assert (independent_replay(physical, hist) > 10) == won
            if not won:
                assert len(hist) == 5
            outcomes[name] = int(won)
            traces[name] = hist
            stats[name + "_wins"] += int(won)
            row_actions[name] = tuple(rank for _seat, rank in hist[0][1])
            row_count = Counter(row_actions[name])
            stats[name + "_first_rank1_singleton"] += int(row_count[1] == 1)
            stats[name + "_first_through4"] += int(hist[0][2] >= 5)
            stats[name + "_first_rank5_triple"] += int(row_count[5] == 3)
            shown = Counter()
            for round_index, (_before, moves, after) in enumerate(hist):
                shown.update(v for _seat, v in moves)
                if round_index == 2 and after <= 10:
                    stats[name + "_third_round_rank_dead"] += int(
                        any(shown[r] == 3 for r in range(after, 11)))
            if name.startswith("H363_") and len(hist) > 3:
                mode = name[-2:]
                public = tuple(hist[:3])
                tables, mass, info = h363_plan(public, mode)
                stats[name + "_posterior_eligible"] += int(bool(tables))
                stats[name + "_posterior_capped"] += int(not tables and info[0] > CAP)
                if tables:
                    stats[name + "_posterior_strict_gain"] += int(info[2] > info[1])
                    if index < audit:
                        private = [list(h) for h in physical]
                        for _before, moves, _after in public:
                            for seat, rank in moves:
                                private[seat].remove(rank)
                        for seat, hand in enumerate(private):
                            own = tuple(sorted(hand))
                            assert len(own) == 2
                            assert prior_play_compatible(
                                H363Opening(mode), own, public, seat)
                            assert own in tables[seat]
                            assert dict(hist[3][1])[seat] == tables[seat][own]
        reference = row_actions["H363_00"]
        for mode in MODES[1:]:
            stats["H363_" + mode + "_first_row_changed_seats"] += sum(
                a != b for a, b in zip(reference, row_actions["H363_" + mode]))
        # Ranks1..4 (both rank identities and unique-count event) unchanged.
        low_ref = tuple(v if v <= 4 else 0 for v in reference)
        for mode in MODES:
            row = row_actions["H363_" + mode]
            assert tuple(v if v <= 4 else 0 for v in row) == low_ref
        assert all(Counter(row_actions["H363_" + mode])[5] <= 2
                   for mode in ("10", "11"))
        for mode in MODES:
            name = "H363_" + mode
            for base in ("H196",) + tuple("H363_" + m for m in MODES if m != mode):
                key = name + "_vs_" + base + "_"
                if outcomes[name] and not outcomes[base]:
                    stats[key + "rescues"] += 1
                    first.setdefault(key + "rescue", seed)
                if outcomes[base] and not outcomes[name]:
                    stats[key + "regressions"] += 1
                    first.setdefault(key + "regression", seed)
        y = {mode: outcomes["H363_" + mode] for mode in MODES}
        effects = {
            "guard_main": ((y["10"] - y["00"]) + (y["11"] - y["01"])) / 2,
            "cycle_main": ((y["01"] - y["00"]) + (y["11"] - y["10"])) / 2,
            "interaction": y["11"] - y["10"] - y["01"] + y["00"],
        }
        for key in contrasts:
            sum_effect[key] += effects[key]
            square_effect[key] += effects[key] ** 2
        stats["games"] += 1
        if (index + 1) % 50 == 0:
            print("H363_PROGRESS", start, index + 1,
                  {key: stats[key + "_wins"] for key in policies}, flush=True)
    comparison = {}
    for mode in MODES:
        name = "H363_" + mode
        comparison[name] = {}
        for base in ("H196",) + tuple("H363_" + m for m in MODES if m != mode):
            key = name + "_vs_" + base + "_"
            a, b = stats[key + "rescues"], stats[key + "regressions"]
            comparison[name][base] = {
                "rescues": a, "regressions": b, "exact_two_sided_p": exact_p(a, b)}
    result = {
        "start": start, "games": games,
        "rules": "original 30 physical cards, six full seats, five rounds",
        "all_physical_replayed": audit == games,
        "no_live_hidden_hand_leaks": True, "untouched_holdouts": False,
        "original_30_card_policy_specific_posteriors": True,
        "mode_bits": {"00": "unprotected old", "01": "unprotected new",
                      "10": "protected old", "11": "protected new"},
        "stats": dict(sorted(stats.items())),
        "factorial": {
            key: estimate(sum_effect[key], square_effect[key], games)
            for key in contrasts},
        "factorial_raw_sums": {key: [sum_effect[key], square_effect[key]]
                               for key in contrasts},
        "paired": comparison, "witnesses": first,
    }
    print("H363_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int, choices=STARTS)
    parser.add_argument("games", nargs="?", type=int, default=GAMES)
    parser.add_argument("--audit", type=int, default=GAMES)
    args = parser.parse_args()
    cohort(args.start, args.games, args.audit)
