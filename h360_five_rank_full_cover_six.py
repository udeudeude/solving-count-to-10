"""H360 frozen new SIX full-cover ranks1..5 charter with correct original prior.

See H360_FROZEN_FIVE_RANK_FULL_COVER_SIX.md, committed before any results.
Every live action uses own private hand and public attributed history only.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from h316_protected_rank_charters import charter_action
from h348_single_nominee_safe_chart_six import H348CoherentSix
from h358_real_six_rank_four import H358CoherentSix
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six

MODES = ("chain", "resource")
CHART = ((0,), (1,), (2, 3), (4,), (5,))
STARTS = (16176000000, 16177000000)
GAMES = 300
CAP = 10000
assert all(sum(seat in row for row in CHART) >= 1 for seat in range(6))


def allowed_values(hand, seat):
    """Return physical rank values permitted by first-turn private charter."""
    if len(hand) != 5 or not 0 <= seat < 6:
        raise ValueError("initial SIX private five-card hand and seat required")
    values = tuple(v for v in sorted(set(hand)) if
                   v > 5 or hand.count(v) >= 2 or seat in CHART[v - 1])
    if not values:
        raise AssertionError(("H360 public singleton cover not total", seat, hand))
    return values


def first_card(hand, seat, mode):
    if mode not in MODES:
        raise ValueError("frozen first-turn mode")
    allowed = allowed_values(hand, seat)
    if 1 in allowed:
        return 1
    if mode == "chain":
        # Rank-increasing claimant chart. Diverse high-card fillers avoid
        # identical lowest-high singleton selection by all six seats.
        protected = tuple(v for v in allowed if v <= 5)
        if protected:
            return min(protected)
        return min(allowed, key=lambda v: ((v - 6 - seat) % 5, v))
    old = charter_action(hand, seat, 6, "duplicate_cyclic")
    if old in allowed:
        return old
    # Deliberately prefer an authorized duplicate (cannot trigger protected
    # triple spending), then any high card, then a certified singleton 2..5.
    # Sorting over original own hand ONLY; never sees opponents' cards.
    return min(allowed, key=lambda v: (
        v <= 5 and hand.count(v) == 1,
        hand.count(v) < 2,
        (v - 6 - seat) % 10,
        v,
    ))


@dataclass(frozen=True)
class H360Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("unregistered H360 mode")

    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0 <= seat < 6:
            raise ValueError("legal private seat required")
        if not history:
            if target != 1:
                raise AssertionError("original first-round target must be one")
            return first_card(hand, seat, self.mode)
        if len(history) < 3:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        return pre_h126_six()(hand, target, history, seat, rng)


@lru_cache(maxsize=192)
def h360_plan(public, mode):
    if len(public) != 3 or mode not in MODES:
        raise ValueError("three fully attributed original public SIX rounds")
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h360_" + mode,
        "initial", "portfolio")


@dataclass(frozen=True)
class H360CoherentSix:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("unregistered H360 coherent mode")

    def __call__(self, hand, target, history, seat, rng):
        opening = H360Opening(self.mode)
        if len(history) != 3 or len(hand) != 2:
            return opening(hand, target, history, seat, rng)
        tables, mass, info = h360_plan(tuple(history), self.mode)
        if not tables:
            return opening(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("true original private pair absent from "
                                  "H360 public-conditioned support",
                                  self.mode, seat, own))
        if not 0 <= info[1] <= info[2] <= mass:
            raise AssertionError("H360 conditioned public plan regressed")
        chosen = tables[seat][own]
        if chosen not in hand:
            raise AssertionError("H360 own-card legality failure")
        return chosen


def exact_p(a, b):
    n = a + b
    return min(1.0, 2 * sum(comb(n, k) for k in range(min(a, b) + 1))
               / 2**n) if n else 1.0


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("only frozen H360 original disjoint paired development")
    policies = {
        "H196": champion_standard(6),
        "H348_promote2": H348CoherentSix("promote2"),
        "H358_idle_cycle5": H358CoherentSix("idle_cycle5"),
        "H360_chain": H360CoherentSix("chain"),
        "H360_resource": H360CoherentSix("resource"),
        "H360_resource_weak": H360Opening("resource"),
    }
    stats = Counter()
    witnesses = {}
    policy_names = tuple(policies)
    control_names = ("H196", "H348_promote2", "H358_idle_cycle5",
                     "H360_resource_weak")

    for i in range(games):
        seed = start + i
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,) * 6
        assert Counter(v for hand in physical for v in hand) == Counter(
            {v: 3 for v in range(1, 11)})
        outcomes = {}
        transcripts = {}
        for name, policy in policies.items():
            won, trace = play(physical, policy, Random(seed + 10_000_000),
                              cards_per_turn=1, trace=True)
            assert len(trace) <= 5
            assert all(tuple(p for p, _ in plays) == tuple(range(6))
                       for _, plays, _ in trace)
            if i < audit:
                assert (independent_replay(physical, trace) > 10) == won
            if not won:
                assert len(trace) == 5
            outcomes[name], transcripts[name] = bool(won), trace
            stats[name + "_wins"] += int(won)
            first = Counter(v for _, v in trace[0][1])
            stats[name + "_first_rank1_unique"] += int(first[1] == 1)
            stats[name + "_first_through3"] += int(trace[0][2] >= 4)
            stats[name + "_first_through4"] += int(trace[0][2] >= 5)
            stats[name + "_first_rank5_triple"] += int(first[5] == 3)
            stats[name + "_first_high_triple"] += int(any(
                first[v] == 3 for v in range(6, 11)))
            used = Counter()
            for round_idx, (_before, plays, after) in enumerate(trace):
                used.update(value for _, value in plays)
                if round_idx == 2 and after <= 10:
                    stats[name + "_round3_necessary_rank_dead"] += int(any(
                        used[v] == 3 for v in range(after, 11)))
                    stats[name + "_round3_necessary_rank_viable"] += int(all(
                        used[v] < 3 for v in range(after, 11)))
        assert transcripts["H360_resource"][:3] == transcripts[
            "H360_resource_weak"][:3]
        for mode in MODES:
            name = "H360_" + mode
            opening_counts = Counter(value for _, value in
                                     transcripts[name][0][1])
            assert all(opening_counts[v] <= 2 for v in range(1, 6))
            for base in control_names + (("H360_resource",) if mode == "chain"
                                         else ("H360_chain",)):
                if base == name:
                    continue
                key = name + "_vs_" + base
                stats[key + "_rescues"] += int(
                    outcomes[name] and not outcomes[base])
                stats[key + "_regressions"] += int(
                    outcomes[base] and not outcomes[name])
                if outcomes[name] and not outcomes[base]:
                    witnesses.setdefault(key + "_rescue", seed)
                if outcomes[base] and not outcomes[name]:
                    witnesses.setdefault(key + "_regression", seed)
            if len(transcripts[name]) > 3:
                public = tuple(transcripts[name][:3])
                tables, mass, info = h360_plan(public, mode)
                stats[name + "_posterior_eligible"] += int(bool(tables))
                stats[name + "_posterior_capped"] += int(
                    not tables and info[0] > CAP)
                if tables:
                    stats[name + "_posterior_strict_gain"] += int(
                        info[2] > info[1])
                    if i < audit:
                        residual = [list(h) for h in physical]
                        for _before, plays, _after in public:
                            for seat, value in plays:
                                residual[seat].remove(value)
                        for seat, hand in enumerate(residual):
                            own = tuple(sorted(hand))
                            assert len(own) == 2
                            assert prior_play_compatible(
                                H360Opening(mode), own, public, seat)
                            assert own in tables[seat]
                            assert dict(transcripts[name][3][1])[seat] == (
                                tables[seat][own])
        stats["games"] += 1
        if (i + 1) % 50 == 0:
            print("H360_PROGRESS", start, i + 1,
                  {k: stats[k + "_wins"] for k in policy_names}, flush=True)

    paired = {}
    for mode in MODES:
        name = "H360_" + mode
        paired[name] = {}
        for base in control_names + (("H360_resource",) if mode == "chain"
                                     else ("H360_chain",)):
            if base == name:
                continue
            prefix = name + "_vs_" + base
            a = stats[prefix + "_rescues"]
            b = stats[prefix + "_regressions"]
            paired[name][base] = dict(rescues=a, regressions=b,
                                       exact_two_sided_p=exact_p(a, b))
    result = dict(players=6, seed_start=start, games=games,
                  original_rules="30 original cards, six seats, five full rounds",
                  new_reference_ids=("h360_chain", "h360_resource"),
                  independent_physical_replay_all=(audit == games),
                  actual_opponent_cards_not_live_policy_inputs=True,
                  untouched_championship_holdouts_consumed=False,
                  stats=dict(sorted(stats.items())), paired=paired,
                  witnesses=witnesses)
    print("H360_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int, choices=STARTS)
    parser.add_argument("games", nargs="?", type=int, default=GAMES)
    parser.add_argument("--audit", type=int, default=GAMES)
    args = parser.parse_args()
    cohort(args.start, args.games, args.audit)
