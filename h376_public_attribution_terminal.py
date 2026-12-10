"""H376: a prospective test of what attributed public rank usage tells a team.

Vary only the last-two-round RANK-TO-SEAT ownership chart, holding the original
H375 reference opening and every other terminal decision rule fixed. Playing
policies see only their own hand and already publicly attributed cards.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
import json
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h150_fanout_prefix_ceiling import opening_only
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h373_private_safe_filler_standard import H373Opening, CUT, ROUNDS, SIZES
from h375_terminal_ownership_standard import terminal_choice
from h196_bidirectional_six import exact_paired_p
from standard_champions import champion_standard

MODES = ("cyclic", "static", "inverse", "stalled", "cover",
         "avoid_seen", "favor_seen")
BASES = {4: 20375600000, 5: 20375620000, 6: 20375640000}


def owner_for_rank(players, rank, target, history, mode):
    """A preagreed nomination chart computed from PUBLIC history alone.

    avoid_seen and favor_seen are mutually opposed theories of how a past
    rank's public seat attribution predicts who still holds that rank.
    Neither tries to infer actual opponent hands.
    """
    if players not in BASES or mode not in MODES or not 1 <= rank <= 10:
        raise ValueError("registered standard rank and mode")
    age = len(history)
    base = (rank - 1 + age) % players
    if mode == "cyclic":
        return base
    if mode == "static":
        return (rank - 1) % players
    if mode == "inverse":
        return (rank - 1 - age) % players
    if mode == "stalled":
        stalled = 0
        for before, _moves, after in reversed(history):
            if before == after == target:
                stalled += 1
            else:
                break
        return (rank - 1 + stalled) % players
    if mode == "cover":
        # Rank target is allocated to age mod players; following required
        # ranks get successive seats. Distinct consecutive ranks cover seats.
        return (rank - target + age) % players
    seen = [seat for _before, moves, _after in history
            for seat, value in moves if value == rank]
    if not seen:
        return base
    if mode == "favor_seen":
        return seen[-1]
    assert mode == "avoid_seen"
    seen_set = set(seen)
    return next(( (base + shift) % players
                  for shift in range(players)
                  if (base + shift) % players not in seen_set), base)


def terminal_choice_h376(players, hand, target, history, seat, mode):
    """Exact H375 terminal structure, changing ONLY the rank-owner mapping."""
    if players not in BASES or mode not in MODES or not hand:
        raise ValueError("registered count/mode and nonempty own hand")
    if mode == "cyclic":
        return terminal_choice(players, hand, target, history, seat, "owned")
    public = Counter(value for _before, moves, _after in history
                     for _seat, value in moves)
    own = Counter(hand)
    useful = sorted({r for r in hand if r >= target})
    if target in own and (public[target] == 2 or
                          (public[target] == 1 and own[target] >= 2)):
        return target
    owner = lambda rank: owner_for_rank(players, rank, target, history, mode)
    if target in own and owner(target) == seat:
        return target
    nominated = [rank for rank in useful
                 if owner(rank) == seat and public[rank] < 3]
    if nominated:
        return min(nominated, key=lambda rank:
                   (public[rank] == 2, rank - target))
    obsolete = [rank for rank in set(hand) if rank < target]
    if obsolete:
        return min(obsolete)
    available = [rank for rank in useful if public[rank] < 3]
    return available[0] if available else min(hand)


@dataclass(frozen=True)
class H376Strategy:
    players: int
    mode: str

    def __post_init__(self):
        if self.players not in BASES or self.mode not in MODES:
            raise ValueError("H376 only supports pre-registered 4/5/6 modes")

    def __call__(self, hand, target, history, seat, rng):
        if len(history) < CUT[self.players]:
            return H373Opening(self.players, "reference")(
                hand, target, history, seat, rng)
        return terminal_choice_h376(self.players, hand, target,
                                    history, seat, self.mode)


def pair(test, reference):
    assert len(test) == len(reference)
    rescue = sum(a == 1 and b == 0 for a, b in zip(test, reference))
    regression = sum(a == 0 and b == 1 for a, b in zip(test, reference))
    return {"rescues": rescue, "regressions": regression,
            "delta_pp": 100 * (rescue-regression) / len(test),
            "exact_p_two_sided": exact_paired_p(rescue, regression)}


def cohort(players, offset, n=300):
    if players not in BASES or offset not in (0, 10000) or n != 300:
        raise ValueError("only frozen 2x300 development cohorts per count")
    strategies = {name: H376Strategy(players, name) for name in MODES}
    control = champion_standard(players)
    flags = {name: bytearray(n) for name in (*MODES, "champion")}
    oracle = bytearray(n)
    changed = Counter()
    witnesses = {}
    for i in range(n):
        seed = BASES[players] + offset + i
        hands = deal(players, Random(seed))
        assert tuple(map(len, hands)) == SIZES[players]
        target, prefix, residual = opening_only(hands, players,
                                                strategies["cyclic"])
        oracle[i] = int(omniscient_two_rounds(target, residual))
        histories = {}
        for name, strategy in (*strategies.items(), ("champion", control)):
            won, trace = play(hands, strategy, Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            flags[name][i] = int(won)
            histories[name] = trace
            if name != "champion":
                assert trace[:len(prefix)] == prefix
                assert not won or oracle[i], (seed, name)
            assert len(trace) <= ROUNDS[players]
            assert all(tuple(s for s, _v in moves) == tuple(range(players))
                       for _before, moves, _after in trace)
            assert (independent_replay(hands, trace) > 10) == won
        for mode in MODES[1:]:
            changed[mode] += int(
                histories[mode] != histories["cyclic"])
            if flags[mode][i] != flags["cyclic"][i]:
                witnesses.setdefault(mode+"_rescue" if flags[mode][i]
                                     else mode+"_regression", seed)
        if (i+1) % 100 == 0:
            print("H376_PROGRESS", players, offset, i+1, flush=True)
    return {
        "experiment": "H376", "players": players,
        "start": BASES[players]+offset, "count": n,
        "qualified_champion": {
            "wins": sum(flags["champion"]),
            "flags_hex": flags["champion"].hex()},
        "same_opening_omniscient_possible": {
            "count": sum(oracle), "flags_hex": oracle.hex()},
        "modes": {
            name: {
                "actual_wins": sum(flags[name]),
                "flags_hex": flags[name].hex(),
                "different_complete_traces_vs_cyclic": changed[name],
                "paired_vs_cyclic": pair(flags[name], flags["cyclic"]),
                "paired_vs_champion": pair(flags[name], flags["champion"]),
            } for name in MODES},
        "first_witnesses": witnesses,
        "meaning": "Legal original-deck full games. Same unchanged opening; offline omniscient feasibility not a playing strategy. Development only, untouched holds reserved.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    parser.add_argument("--offset", type=int, choices=(0, 10000), required=True)
    a = parser.parse_args()
    print("H376_COMPLETE",
          json.dumps(cohort(a.players, a.offset), sort_keys=True), flush=True)
