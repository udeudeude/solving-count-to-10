"""Adaptive public obsolete-card alphabet and conditional next-round target relay.

This is a legal predeal convention. A player's action reads only its own
remaining cards and the publicly attributable transcript. Real hands for
other seats are read ONLY in outside evaluation/auditing.

A public hypergeometric score is an UNCONDITIONED occupancy proxy, not
the exact likelihood under the preceding team's history-dependent policy.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from math import comb
from random import Random
import argparse

from game import deal, play, lowest_useful
from final_round_reservation import independent_replay
from late_four_specialist import reference_four
from policy_conditioned_posterior import (
    actual_shield, ConditionedFifth, PolicyConditionedPosterior)
from conditioned_spare_six import ConditionedSpareSix, spare_seats
from fifth_five import fifth_seat
from last_copy_shield_standard import paired


def start_cards(players, seat):
    if players == 4:
        return 8 if seat < 2 else 7
    if players == 5:
        return 6
    if players == 6:
        return 5
    raise ValueError("one-card STANDARD only")


def relay_slot_safe(players, seat, round_index):
    """Every other seat must still have >=3 cards on the response round.

    FOUR has unequal hand lengths, so a long seat can otherwise transmit
    too late for a short seat to be guaranteed a non-target alternative.
    """
    return all(start_cards(players, p) - (round_index + 1) >= 3
               for p in range(players) if p != seat)


def public_remaining(history):
    removed = Counter(v for _, moves, _ in history for _, v in moves)
    return {v: 3 - removed[v] for v in range(1, 11)}


def occupancy_numerator(N, h, na, nb):
    """Exact uniform-residual probability numerator for holding BOTH values."""
    choose = lambda n: comb(n, h) if n >= h else 0
    return (choose(N) - choose(N - na) - choose(N - nb)
            + choose(N - na - nb))


def codewords(target, history, hand_size, mode):
    """Entirely public alphabet, with no dependence on opponents' cards.

    maxprob maximizes unconditional hypergeometric BOTH-codeword occupancy
    under a uniform random redistribution of publicly surviving cards.
    This is NOT assumed to remain a calibrated posterior after public plays.
    """
    if mode not in ("fixed", "recent", "maxprob"):
        raise ValueError(mode)
    if target < 3:
        return None
    left = public_remaining(history)
    obsolete = [v for v in range(1, target) if left[v] > 0]
    if mode == "fixed":
        return (1, 2) if left[1] > 0 and left[2] > 0 else None
    if len(obsolete) < 2:
        return None
    if mode == "recent":
        return tuple(sorted(obsolete[-2:]))
    N = sum(left.values())
    return max(combinations(obsolete, 2),
               key=lambda pair: (
                   occupancy_numerator(N, hand_size, left[pair[0]], left[pair[1]]),
                   pair[0] + pair[1], pair))


def decode(history, players, seat, round_index, mode):
    """Publicly decode 1, 0 or erasure; no private-hand inference required."""
    if round_index >= len(history):
        return None
    size = start_cards(players, seat) - round_index
    if size < 4 or not relay_slot_safe(players, seat, round_index):
        return None
    before, moves, _ = history[round_index]
    words = codewords(before, history[:round_index], size, mode)
    if words is None:
        return None
    action = dict(moves).get(seat)
    return {words[0]: 1, words[1]: 0}.get(action)


@dataclass(frozen=True)
class AdaptiveObsoleteBeacon:
    base: object
    players: int
    seat: int = 0
    round_index: int = 1
    mode: str = "maxprob"
    react: bool = True

    def __post_init__(self):
        if self.players not in (4, 5, 6):
            raise ValueError("one-card STANDARD only")
        if not 0 <= self.seat < self.players or self.round_index < 0:
            raise ValueError("invalid sender/time")
        if self.mode not in ("fixed", "recent", "maxprob"):
            raise ValueError("invalid alphabet")

    def __call__(self, hand, target, history, player, rng):
        ordinary = self.base(hand, target, history, player, rng)

        # An attributed ONE certifies a physically retained previous target.
        # Only when that target has NOT advanced can the team relay it next turn.
        if (self.react and len(history) == self.round_index + 1
                and decode(history, self.players, self.seat,
                           self.round_index, self.mode) == 1
                and target == history[self.round_index][0]):
            if player == self.seat:
                if target not in hand:
                    raise AssertionError("public ONE was not a retained target")
                return target
            if ordinary == target:
                alternatives = [v for v in hand if v != target]
                # The sender retains one of the <=3 physical target copies,
                # so an opponent with >=3 cards must have an alternative.
                if not alternatives:
                    raise AssertionError("target-avoidance hand too short")
                return min(alternatives, key=lambda v: (v >= target, v))
            return ordinary

        if (player != self.seat or len(history) != self.round_index
                or len(hand) < 4 or ordinary >= target
                or not relay_slot_safe(self.players, self.seat,
                                       self.round_index)):
            return ordinary
        words = codewords(target, history, len(hand), self.mode)
        if words is None:
            return ordinary
        a, b = words
        if a in hand and b in hand:
            return a if target in hand else b
        if ordinary not in words:
            return ordinary
        # No both-codeword inventory: the normal play would imitate a bit.
        # Because the sender lacks one word, <=3 cards can be all codewords;
        # a fourth private card guarantees a non-codeword erasure sentinel.
        outside = [v for v in hand if v not in words]
        if not outside:
            raise AssertionError("four-card erasure theorem violated")
        return min(outside, key=lambda v: (v >= target, v))


def opening(players):
    if players == 4:
        return reference_four()
    return actual_shield(players)


def diagnostic_prefix(policy, cutoff):
    def choose(hand, target, history, player, rng):
        if len(history) <= cutoff:
            return policy(hand, target, history, player, rng)
        return lowest_useful(hand, target, history, player, rng)
    return choose


def capacity_cohort(players, start, count, seat=0, round_index=1, audit=16):
    """Source-engine DEVELOPMENT census with identical physical seed per arm."""
    base = opening(players)
    arms = {"fixed": AdaptiveObsoleteBeacon(base, players, seat, round_index,
                                             "fixed", True),
            "recent": AdaptiveObsoleteBeacon(base, players, seat, round_index,
                                              "recent", True),
            "maxprob": AdaptiveObsoleteBeacon(base, players, seat, round_index,
                                               "maxprob", True)}
    stats = {name: Counter() for name in arms}
    first = {}
    for k in range(count):
        seed = start + k
        physical = deal(players, Random(seed))
        baseline_won, baseline = play(
            physical, diagnostic_prefix(base, round_index + 1),
            Random(seed + 10_000_000), True, 1)
        if k < audit:
            assert (independent_replay(physical, baseline) > 10) == baseline_won
        for mode, arm in arms.items():
            outcome, trace = play(
                physical, diagnostic_prefix(arm, round_index + 1),
                Random(seed + 10_000_000), True, 1)
            s = stats[mode]
            if k < audit:
                assert (independent_replay(physical, trace) > 10) == outcome
            assert baseline[:round_index] == trace[:round_index]
            if len(baseline) <= round_index:
                s["won_before_slot"] += 1
                continue
            before, old_moves, _ = baseline[round_index]
            old = dict(old_moves)[seat]
            now = dict(trace[round_index][1])[seat]
            residual = list(physical[seat])
            for _, moves, _ in baseline[:round_index]:
                residual.remove(dict(moves)[seat])
            words = codewords(before, baseline[:round_index],
                              len(residual), mode)
            possible = (relay_slot_safe(players, seat, round_index)
                        and len(residual) >= 4 and old < before
                        and words is not None and
                        words[0] in residual and words[1] in residual)
            msg = decode(trace, players, seat, round_index, mode)
            assert (msg is not None) == possible, (
                "zero-error alphabet violation", players, seed, mode,
                words, before, old, now, residual, msg)
            s["slots"] += 1
            if words:
                s["public_alphabet"] += 1
            if possible:
                assert msg == int(before in residual)
                assert trace[round_index][2] == baseline[round_index][2], (
                    "obsolete signal changed immediate target", seed, mode)
                s["signals"] += 1
                s["one"] += msg
                s["zero"] += 1 - msg
                first.setdefault((mode, "signal"), seed)
            else:
                s["erasures"] += 1
            if old != now:
                s["changed_sender_play"] += 1
                if not possible:
                    s["forced_sentinel"] += 1
                    first.setdefault((mode, "sentinel"), seed)
            if trace[round_index][2] != baseline[round_index][2]:
                s["changed_immediate_progress"] += 1
                assert not possible
            if (msg == 1 and len(trace) > round_index + 1
                    and trace[round_index + 1][0] == before):
                s["relay_activated"] += 1
                later = trace[round_index + 1]
                assert sum(v == before for _, v in later[1]) == 1
                assert later[2] > before
                s["relay_guaranteed_progress"] += 1
                first.setdefault((mode, "relay"), seed)
    for mode in arms:
        print("ADAPTIVE_CAPACITY", players, start, count, "seat", seat,
              "round", round_index, mode, dict(stats[mode]),
              "first", {k[1]: v for k, v in first.items() if k[0] == mode},
              flush=True)
    return stats


def full_cohort(players, start, count, seat=0, round_index=1, audit=10):
    """Correctly policy-conditioned full-game DEVELOPMENT and no-signal ablation."""
    if players not in (5, 6):
        raise ValueError("five/six only")
    base = actual_shield(players)
    def late(ref):
        return ConditionedFifth(ref) if players == 5 else ConditionedSpareSix(ref, "high")
    arms = {"incumbent": late(base)}
    for mode, react in (("fixed", False), ("fixed", True),
                        ("recent", True), ("maxprob", True)):
        name = mode + ("_relay" if react else "_raw")
        modified = AdaptiveObsoleteBeacon(
            base, players, seat, round_index, mode, react)
        arms[name] = late(modified)
    wins = {name: bytearray(count) for name in arms}
    counts = Counter()
    examples = {}
    cutoff = 30 // players - 2
    for k in range(count):
        seed = start + k
        physical = deal(players, Random(seed))
        baseline_prefix = None
        for name, team in arms.items():
            won, trace = play(physical, team, Random(seed + 10_000_000), True, 1)
            wins[name][k] = won
            if k < audit:
                assert (independent_replay(physical, trace) > 10) == won
            if name == "incumbent":
                baseline_prefix = trace[:cutoff]
                continue
            changed_opening = trace[:cutoff] != baseline_prefix
            counts[(name, "changed_opening")] += changed_opening
            signal = decode(trace, players, seat, round_index, name.split("_")[0])
            counts[(name, "signals")] += signal is not None
            counts[(name, "one")] += signal == 1
            if (k < audit or changed_opening) and len(trace) > cutoff:
                rem = [list(hand) for hand in physical]
                for _, moves, _ in trace[:cutoff]:
                    for p, v in moves:
                        rem[p].remove(v)
                chosen = (fifth_seat(trace[cutoff-1][2]) if players == 5
                          else spare_seats(trace[:cutoff])[1])
                posterior = PolicyConditionedPosterior(
                    players, team.reference, rem[chosen], trace[:cutoff], chosen)
                assert posterior.supports(tuple(tuple(h) for h in rem))
                counts[(name, "posterior_supported")] += 1
            if won and not wins["incumbent"][k]:
                examples.setdefault((name, "rescue"), seed)
            if not won and wins["incumbent"][k]:
                examples.setdefault((name, "regression"), seed)
    for name, out in wins.items():
        if name == "incumbent":
            continue
        r, l, d, h = paired(out, wins["incumbent"])
        print("ADAPTIVE_FULL", players, start, count, name,
              "incumbent", sum(wins["incumbent"]),
              "wins", sum(out), "rescues", r, "regressions", l,
              "delta_pp", round(d, 5), "half95_pp", round(h, 5),
              "changed_opening", counts[(name, "changed_opening")],
              "signals", counts[(name, "signals")],
              "one", counts[(name, "one")],
              "posterior_supported", counts[(name, "posterior_supported")],
              "examples", {k[1]: v for k, v in examples.items() if k[0] == name},
              flush=True)
    return wins


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4, 5, 6))
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--seat", type=int, default=0)
    p.add_argument("--round", type=int, default=1, dest="round_index")
    p.add_argument("--audit", type=int, default=16)
    p.add_argument("--full", action="store_true")
    a = p.parse_args()
    if a.full:
        full_cohort(a.players, a.start, a.count, a.seat, a.round_index,
                    a.audit)
    else:
        capacity_cohort(a.players, a.start, a.count, a.seat, a.round_index,
                        a.audit)
