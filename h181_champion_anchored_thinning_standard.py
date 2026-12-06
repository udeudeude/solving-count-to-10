"""H181: minimally perturb champion rank-one claiming, only with own-card hashes.

Frozen opening protocols; 4/5/6 one-card STANDARD only. All true-hand future
feasibility checks are in a SEPARATE AUDITOR, never supplied to live policies.
Unlike H180, keep the old champion's first move except for narrowly selected
rank-one claimant seats. Do not reuse old-policy Bayesian terminal decisions.
"""
from collections import Counter
from hashlib import sha256
from random import Random
import argparse

from game import deal, play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from last_copy_shield_standard import paired

SALT = "H181-champion-anchored-predeal-v1"
MODES = ("thin20_spare", "thin40_spare", "thin20_high",
         "thin40_high", "boost20")


class ChampionAnchoredThinning:
    """Preagreed rule; sees (own hand, current target, attributable history)."""

    def __init__(self, players, mode):
        if players not in CUT or mode not in MODES:
            raise ValueError("FOUR/FIVE/SIX one-card STANDARD only")
        self.players = players
        self.mode = mode
        self.reference = champion_standard(players)

    def selected(self, hand, seat):
        digits = (SALT + "|" + str(self.players) + "|" + str(seat)
                  + "|" + ",".join(map(str, sorted(hand)))).encode("ascii")
        u = int.from_bytes(sha256(digits).digest()[:8], "big") / (2 ** 64)
        threshold = 0.4 if "40" in self.mode else 0.2
        return u < threshold

    def __call__(self, hand, target, history, seat, rng):
        if len(history) >= CUT[self.players]:
            return min(hand)  # safe terminal control; NOT the old posterior
        usual = self.reference(hand, target, history, seat, rng)
        if not history and target == 1 and 1 in hand and self.selected(hand, seat):
            if self.mode == "boost20":
                return 1
            if usual == 1:
                options = sorted(set(hand) - {1})
                assert options
                if self.mode.endswith("high"):
                    return options[-1]
                counts = Counter(hand)
                collateral = [v for v in options if counts[v] >= 2]
                return collateral[0] if collateral else options[-1]
        return usual


def cohort(players, start, count, audit=5):
    if players not in CUT or count < 2 or not 0 <= audit <= count:
        raise ValueError("FOUR/FIVE/SIX, positive cohort and valid audit")
    arms = {"champion": champion_standard(players)}
    arms.update({name: ChampionAnchoredThinning(players, name)
                 for name in MODES})
    feasible = {key: bytearray(count) for key in arms}
    singleton = Counter()
    first_changed = Counter()
    first_witnesses = {}
    witnesses = {}
    for i in range(count):
        seed = start + i
        physical = deal(players, Random(seed))
        assert tuple(map(len, physical)) == (
            (8, 8, 7, 7) if players == 4 else (30 // players,) * players)
        state = {}
        for name, policy in arms.items():
            target, hist, residual = opening_only(physical, players, policy)
            possible = omniscient_two_rounds(target, residual)
            assert not fatal_public_rank(target, hist) or not possible
            feasible[name][i] = int(possible)
            singleton[name] += int(bool(hist) and sum(
                v == 1 for _p, v in hist[0][1]) == 1)
            state[name] = hist
            if i < audit:
                won, trace = play(physical, policy, Random(seed + 10000000),
                                  cards_per_turn=1, trace=True)
                assert trace[:len(hist)] == hist
                assert (independent_replay(physical, trace) > 10) == won
                assert not won or possible
                for round_index, (_before, moves, _after) in enumerate(trace):
                    seats = tuple(p for p, h in enumerate(physical)
                                  if len(h) > round_index)
                    assert tuple(p for p, _v in moves) == seats
        origfirst = state["champion"][0][1]
        for mode in MODES:
            newfirst = state[mode][0][1]
            if origfirst != newfirst:
                first_changed[mode] += 1
                first_witnesses.setdefault(mode, seed)
                for ((seat, old), (s2, new)) in zip(origfirst, newfirst):
                    assert seat == s2
                    if old != new:
                        assert 1 in physical[seat], (players, seed, mode, seat)
                        if mode == "boost20":
                            assert new == 1
                        else:
                            assert old == 1 and new != 1
            if feasible[mode][i] and not feasible["champion"][i]:
                witnesses.setdefault(mode + "_rescue", seed)
            if feasible["champion"][i] and not feasible[mode][i]:
                witnesses.setdefault(mode + "_loss", seed)
        if (i + 1) % 500 == 0:
            print("H181_PROGRESS", players, start, i+1, flush=True)
    totals = {name: sum(vals) for name, vals in feasible.items()}
    print("H181_RESULT", players, start, count, "feasible", totals,
          "rank1_singleton", dict(singleton),
          "first_changed", dict(first_changed),
          "changed_examples", first_witnesses,
          "witnesses", witnesses, flush=True)
    for mode in MODES:
        r, l, delta, half = paired(feasible[mode], feasible["champion"])
        print("H181_PAIRED", players, start, mode, "rescues", r,
              "regressions", l, "delta_pp", round(delta, 6),
              "half95_pp", round(half, 6), flush=True)
    return feasible


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4,5,6))
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=5)
    a = parser.parse_args()
    cohort(a.players, a.start, a.count, a.audit)
