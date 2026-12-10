"""H373: public+own safe-filler physical opening screen across STANDARD 4/5/6.

The terminal feasibility oracle is POSTGAME only; a live policy never reads
other people's cards. All arms use explicit min-card terminal continuation,
which is coherent but weak and NOT the qualified champion's Bayesian terminal.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse
import json

from game import deal, play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h219_last_copy_guard import frozen_opening, guard_selection
from h196_bidirectional_six import exact_paired_p
from final_round_reservation import independent_replay

MODES = ("reference", "obsolete_only", "resource_reroute",
         "cert_two", "target_cert", "near_budget")
STARTS = {4: 20373600000, 5: 20373610000, 6: 20373620000}
SIZES = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}
ROUNDS = {4: 7, 5: 6, 6: 5}


def safe_alternatives(hand, target, history, exclude):
    """Only an obsolete card or an OWN 2+-copy publicly safe alternative.

    If I hold two copies of candidate x now, at most one x can be outside
    this hand. With <=1 previously public, playing one x cannot expose all
    three physical copies in this simultaneous row. No opponents' private
    information is used, even implicitly.
    """
    public = Counter(value for _t, moves, _after in history
                     for _seat, value in moves)
    own = Counter(hand)
    return sorted((v for v in own if v != exclude and
                   (v < target or (own[v] >= 2 and public[v] <= 1))),
                  key=lambda v: (v >= target, v == target, public[v], -v))


def choose_certified(hand, target, history, intended, mode):
    if mode not in ("cert_two", "target_cert", "near_budget"):
        raise ValueError("unregistered H373 mode")
    if intended not in hand:
        raise ValueError("intended action absent")
    public = Counter(value for _t, moves, _after in history
                     for _seat, value in moves)
    own = Counter(hand)
    # A private two-copy target, plus one publicly spent, guarantees there
    # is NO target in any other private hand. Play it: globally unique now.
    if mode in ("target_cert", "near_budget") and (
        own[target] >= 2 and public[target] == 1):
        return target
    if intended <= target:
        return intended
    urgent = (public[intended] == 2)
    risk_budget = (mode == "near_budget" and
                   public[intended] >= 1 and own[intended] == 1 and
                   target < intended <= target + 3)
    if not (urgent or risk_budget):
        return intended
    alternatives = safe_alternatives(hand, target, history, intended)
    return alternatives[0] if alternatives else intended


@dataclass(frozen=True)
class H373Opening:
    players: int
    mode: str

    def __post_init__(self):
        if self.players not in STARTS or self.mode not in MODES:
            raise ValueError("H373 only registered 4/5/6 STANDARD modes")

    def __call__(self, hand, target, history, seat, rng):
        # Public opening has exactly original-physical CUT rounds. There is no
        # attempt to reuse any altered-opening Bayesian posterior afterward.
        if len(history) >= CUT[self.players]:
            return min(hand)
        intended = frozen_opening(self.players)(
            hand, target, history, seat, rng)
        if self.mode == "reference":
            return intended
        if self.mode in ("obsolete_only", "resource_reroute"):
            return guard_selection(hand, target, history, intended, self.mode)
        return choose_certified(hand, target, history, intended, self.mode)


def compare_binary(other, base):
    assert len(other) == len(base)
    rescued = sum(int(bool(x) and not bool(y)) for x, y in zip(other, base))
    regressed = sum(int(bool(y) and not bool(x)) for x, y in zip(other, base))
    return {
        "rescues": rescued, "regressions": regressed,
        "delta_pp": 100 * (rescued-regressed) / len(base),
        "exact_p_two_sided": exact_paired_p(rescued, regressed),
    }


def cohort(players, offset, count=300, audit=4):
    if players not in STARTS or offset not in (0, 10000) or count != 300:
        raise ValueError("only frozen 2x300 original-deal development cohorts")
    if not 0 <= audit <= count:
        raise ValueError("audit count")
    outcomes = {mode: bytearray(count) for mode in MODES}
    weak_wins = {mode: bytearray(count) for mode in MODES}
    deaths = Counter()
    changes = Counter()
    first = {}
    policies = {mode: H373Opening(players, mode) for mode in MODES}
    for k in range(count):
        seed = STARTS[players] + offset + k
        physical = deal(players, Random(seed))
        assert tuple(map(len, physical)) == SIZES[players]
        openings = {}
        for mode, policy in policies.items():
            target, trace, residual = opening_only(physical, players, policy)
            feasible = omniscient_two_rounds(target, residual)
            dead = fatal_public_rank(target, trace)
            assert not (dead and feasible)
            outcomes[mode][k] = int(feasible)
            deaths[mode] += int(dead)
            openings[mode] = trace
            actual_win, full = play(
                physical, policy, Random(seed + 10000000),
                cards_per_turn=1, trace=True)
            weak_wins[mode][k] = int(actual_win)
            assert not actual_win or feasible, (players, seed, mode)
            assert full[:len(trace)] == trace, (players, seed, mode)
            assert len(full) <= ROUNDS[players]
            if k < audit:
                assert (independent_replay(physical, full) > 10) == actual_win
                assert all(tuple(s for s, _v in row) == tuple(range(players))
                           for _before, row, _after in full)
                if not actual_win:
                    assert len(full) == ROUNDS[players]
        for mode in MODES:
            if mode == "reference":
                continue
            changes[mode] += int(openings[mode] != openings["reference"])
            if outcomes[mode][k] and not outcomes["reference"][k]:
                first.setdefault(mode + "_physical_rescue", seed)
            if outcomes["reference"][k] and not outcomes[mode][k]:
                first.setdefault(mode + "_physical_regression", seed)
            if weak_wins[mode][k] and not weak_wins["reference"][k]:
                first.setdefault(mode + "_weak_real_win_rescue", seed)
            if weak_wins["reference"][k] and not weak_wins[mode][k]:
                first.setdefault(mode + "_weak_real_win_regression", seed)
        if (k+1) % 100 == 0:
            print("H373_PROGRESS", players, offset, k+1, flush=True)
    return {
        "experiment": "H373", "players": players, "start": STARTS[players]+offset,
        "count": count, "modes": MODES,
        "counts": {
            mode: {
                "physically_feasible_prefixes": sum(outcomes[mode]),
                "weak_min_continuation_actual_wins": sum(weak_wins[mode]),
                "public_necessary_rank_extinctions_at_cut": deaths[mode],
                "openings_changed_vs_reference": changes[mode],
                "paired_physical_vs_reference": compare_binary(
                    outcomes[mode], outcomes["reference"]),
                "paired_weak_real_wins_vs_reference": compare_binary(
                    weak_wins[mode], weak_wins["reference"]),
                "physical_flags_hex": bytes(outcomes[mode]).hex(),
                "weak_actual_win_flags_hex": bytes(weak_wins[mode]).hex(),
            }
            for mode in MODES
        },
        "first_witnesses": first,
        "caveat": "omniscient terminal feasibility is NOT a playable policy; actual weak-min continuation is legal but NOT a Bayesian champion",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--offset", required=True, type=int, choices=(0,10000))
    args = parser.parse_args()
    for players in (4, 5, 6):
        print("H373_COMPLETE", json.dumps(
            cohort(players, args.offset), sort_keys=True), flush=True)
