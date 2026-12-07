"""H202: exact zero-claim rank-one recovery and legally adaptive STANDARD policy.

The exact enumerator considers only positions of the three rank-one copies.
Actual full-deal physical feasibility is evaluated OFFLINE, never queried by
the live decentralized one-card policy.
"""
import argparse
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from game import deal, play
from h186_count_certificate_standard import CountCertificateCharter, SIZES, CHARTERS
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay

SCHEDULE = {4: (1,), 5: (1, 2), 6: (2, 3)}
BASE_SCHEDULE = {4: ((1,),), 5: ((1,), (2,)),
                 6: ((2, 3), (4, 5))}
EXPECTED = {
    4: ((392, 3108, 560), 4060, 4060),
    5: ((864, 2836, 360), 3844, 3844),
    6: ((500, 2560, 1000), 3810, 3935),
}


def rank_one_topology(players):
    """Independent exhaustive C(30,3) physical-position certificate."""
    if players not in SIZES:
        raise ValueError("only 4/5/6 one-card STANDARD")
    seat_at = tuple(seat for seat, size in enumerate(SIZES[players])
                    for _ in range(size))
    histogram = Counter()
    second = Counter()
    third = Counter()
    for positions in combinations(range(30), 3):
        counts = Counter(seat_at[j] for j in positions)
        claims = sum(1 for seat, n in counts.items()
                     if n >= 2 or seat in CHARTERS[players])
        assert claims in (0, 1, 2)
        histogram[claims] += 1
        if claims == 1:
            second["rotating"] += 1
            second["singleton"] += 1
            third["rotating"] += 1
            third["singleton"] += 1
            continue
        if claims == 2:
            # Public last-copy certificate: exactly one rank one survives.
            second["rotating"] += 1
            second["singleton"] += 1
            third["rotating"] += 1
            third["singleton"] += 1
            continue
        assert all(n == 1 for n in counts.values())
        assert all(seat not in CHARTERS[players] for seat in counts)
        adaptive = int(counts[SCHEDULE[players][0]] == 1)
        baseline = sum(counts[seat] for seat in BASE_SCHEDULE[players][0])
        second["singleton"] += adaptive
        second["rotating"] += int(baseline == 1)
        if not adaptive:
            assert counts[SCHEDULE[players][1]] == 1
        third["singleton"] += 1
        if baseline in (0, 2):
            # The first-round missing-copies certificate persists:
            # for rotating SIX, two copies collide; on round 3 one
            # unique holder can claim. Other counts rotate a singleton.
            if baseline == 0:
                following = sum(counts[seat]
                                for seat in BASE_SCHEDULE[players][1])
                assert following == 1
        third["rotating"] += 1
    assert sum(histogram.values()) == comb(30, 3) == 4060
    result = (tuple(histogram[i] for i in range(3)),
              second["rotating"], second["singleton"],
              third["rotating"], third["singleton"])
    expected = EXPECTED[players]
    assert result[:3] == (expected[0], expected[1], expected[2]), result
    assert result[3:] == (4060, 4060)
    return result


class H202ZeroClaimCharter:
    """One-card live policy, no opponent hands or private communications."""

    def __init__(self, players):
        if players not in SIZES:
            raise ValueError("4/5/6 STANDARD only")
        self.players = players
        self.reference = CountCertificateCharter(players, "count_rotate_certificate")

    def __call__(self, hand, target, history, seat, rng):
        ordinary = self.reference(hand, target, history, seat, rng)
        if target != 1 or not history:
            return ordinary
        initial_claims = sum(value == 1 for _seat, value in history[0][1])
        if initial_claims != 0 or len(history) > len(SCHEDULE[self.players]):
            return ordinary
        designated = SCHEDULE[self.players][len(history) - 1]
        if 1 not in hand:
            return ordinary
        if seat == designated:
            return 1
        if ordinary != 1:
            return ordinary
        alternatives = sorted(set(hand) - {1})
        assert alternatives, "noncharter rank-one holder needs collateral"
        counts = Counter(hand)
        duplicates = [v for v in alternatives if counts[v] >= 2]
        return duplicates[0] if duplicates else alternatives[-1]


def paired_p(rescues, regressions):
    n = rescues + regressions
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, k) for k in
                            range(min(rescues, regressions) + 1)) / 2 ** n)


def cohort(players, start, n=1000, audit=8):
    if players not in SIZES or n < 2 or not 0 <= audit <= n:
        raise ValueError("legal primary player count and audit range only")
    arms = {"rotating": CountCertificateCharter(players, "count_rotate_certificate"),
            "singleton": H202ZeroClaimCharter(players)}
    possible = {name: bytearray(n) for name in arms}
    rounds = Counter()
    changes = 0
    witnesses = {}
    for k in range(n):
        seed = start + k
        hands = deal(players, Random(seed))
        assert tuple(map(len, hands)) == SIZES[players]
        openings = {}
        for name, rule in arms.items():
            target, public, residual = opening_only(hands, players, rule)
            feas = omniscient_two_rounds(target, residual)
            assert not fatal_public_rank(target, public) or not feas
            possible[name][k] = int(feas)
            openings[name] = public
            rounds[(name, "advanced_by_second")] += int(
                len(public) >= 2 and public[1][2] > 1 or
                len(public) == 1 and public[0][2] > 1)
            if k < audit or public != openings.get("rotating", public):
                won, trace = play(hands, rule, Random(seed + 10000000),
                                  trace=True, cards_per_turn=1)
                assert trace[:len(public)] == public
                assert (independent_replay(hands, trace) > 10) == won
                assert not won or feas
                first = next((idx + 1 for idx, (before, _moves, after)
                              in enumerate(trace) if before == 1 and after > 1),
                             None)
                deadline = 2 if players == 4 else 3
                assert first is not None and first <= deadline, (players, seed, name, first)
        if players in (4, 5):
            assert openings["rotating"] == openings["singleton"]
        if openings["rotating"] != openings["singleton"]:
            changes += 1
            witnesses.setdefault("changed_opening", seed)
        if possible["singleton"][k] and not possible["rotating"][k]:
            witnesses.setdefault("extra_feasible", seed)
        if possible["rotating"][k] and not possible["singleton"][k]:
            witnesses.setdefault("lost_feasible", seed)
        if (k + 1) % 500 == 0:
            print("H202_PROGRESS", players, start, k + 1, flush=True)
    rescues = sum(1 for old, new in zip(possible["rotating"], possible["singleton"])
                  if new and not old)
    regressions = sum(1 for old, new in zip(possible["rotating"], possible["singleton"])
                      if old and not new)
    print("H202_COMPLETE", players, start, n,
          "feasible", {name: sum(values) for name, values in possible.items()},
          "by_second", dict(rounds), "changed_openings", changes,
          "rescues", rescues, "regressions", regressions,
          "exact_p", paired_p(rescues, regressions),
          "witnesses", witnesses, flush=True)
    return possible


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("players", type=int, choices=(4, 5, 6))
    ap.add_argument("start", type=int)
    ap.add_argument("n", type=int, choices=(1000,))
    a = ap.parse_args()
    cohort(a.players, a.start, a.n)
