"""Frozen paired research: reverse versus forward ownership, 4/5/6 players.

The exploratory idea was discovered in a separate evolutionary search using
seeds 20000000..20000349. Its phase-free reverse clock was subsequently
checked locally (not used for further selection) on seeds 51000000 and
52000000. Absence rerouting was explored only on 22000000 and 23000000.

This script uses fresh, disjoint 53000000 and 54000000 cohorts to test the
now-frozen reverse and reverse-with-absence protocols against the original
core baseline AND the best existing four-player posterior team policy.
The 5/6 transfer controls do not attempt to displace their sophisticated
separate champions. No hidden opponent hand reaches a playable policy.

Run python -u reverse_clock_results.py --smoke for a short test, or without
arguments for two independent 10,000-deal four-player validation cohorts.
"""
from math import sqrt
from random import Random
import sys

from game import deal, play
from final_round_reservation import independent_replay
from free_absence import FreeAbsence
from multiplayer_results import coordinated, NUMBER_OF_PLAYERS
from pair_flip_four import PairFour
from reverse_clock import MovingClock, reverse_four


def cohort(n, start, count, policies, audit=0):
    NUMBER_OF_PLAYERS[0] = n
    results = {key: bytearray(count) for key in policies}
    for i in range(count):
        hands = deal(n, Random(start + i))
        for name, policy in policies.items():
            if i < audit:
                won, history = play(hands, policy,
                                    Random(start + i + 10000000),
                                    cards_per_turn=1, trace=True)
                assert (independent_replay(hands, history) > 10) == won
            else:
                won = play(hands, policy, Random(start + i + 10000000),
                           cards_per_turn=1)
            results[name][i] = won
    return results


def paired(candidate, baseline):
    assert len(candidate) == len(baseline) and len(candidate) > 1
    n = len(candidate)
    rescued = sum(bool(x) and not bool(y) for x, y in zip(candidate, baseline))
    regressed = sum(bool(y) and not bool(x) for x, y in zip(candidate, baseline))
    delta = (rescued - regressed) / n
    variance = ((rescued + regressed) / n - delta * delta) * n / (n - 1)
    half = 1.96 * sqrt(max(variance, 0.0) / n)
    return rescued, regressed, 100 * delta, 100 * half


def report(n, start, results, incumbent, combined=False):
    old = results[incumbent]
    print("COHORT", n, start, "N", len(old), "INCUMBENT", incumbent,
          sum(old), flush=True)
    for name, data in results.items():
        rescued, lost, d, half = paired(data, old)
        regression = (None if combined else next(
            (start + i for i, (x, y) in enumerate(zip(data, old))
             if y and not x), None))
        print(name, "wins", sum(data), "out_of", len(data),
              "paired_diff_pp", round(d, 4),
              "paired_95_half_pp", round(half, 4),
              "rescued", rescued, "regressed", lost,
              "regression_seed", regression, flush=True)


def run(smoke=False):
    NUMBER_OF_PLAYERS[0] = 4
    base = FreeAbsence(4, 1, "all")
    four = {
        "historical_core": coordinated(horizon=1, certificate_first=True),
        "established_pair_four": PairFour(base),
        "reverse_clock": reverse_four("none"),
        "reverse_public_reroute": reverse_four("all"),
        "reverse_target_reroute": reverse_four("target"),
    }
    size = 100 if smoke else 10000
    data = []
    for start in (53000000, 54000000):
        result = cohort(4, start, size, four, audit=min(size, 30))
        report(4, start, result, "established_pair_four")
        data.append(result)
    combined = {name: data[0][name] + data[1][name] for name in four}
    report(4, 53000000, combined, "established_pair_four", combined=True)
    for name in ("reverse_clock", "reverse_target_reroute",
                 "reverse_public_reroute"):
        rescued, lost, delta, half = paired(combined[name],
                                            combined["reverse_clock"])
        print("REVERSE_BASE_ABLATION", name, "wins", sum(combined[name]),
              "reverse_without_reroute", sum(combined["reverse_clock"]),
              "difference_pp", round(delta, 4),
              "paired_95_half_pp", round(half, 4),
              "rescued", rescued, "regressed", lost, flush=True)

    # Test transfer separately, against the prior simple *core* baseline,
    # not the stronger five- and six-player Bayesian champions.
    for n in (5, 6):
        NUMBER_OF_PLAYERS[0] = n
        base = coordinated(horizon=3, certificate_first=True)
        policies = {
            "historical_core": base,
            "reverse_clock": MovingClock(n, -1, 3, "none"),
        }
        transfer = cohort(n, 55000000 + n * 100000, 60 if smoke else 2000,
                          policies, audit=20 if smoke else 30)
        report(n, 55000000 + n * 100000, transfer, "historical_core")
    print("DONE: all policies use legally available local/public information.",
          flush=True)


if __name__ == "__main__":
    run("--smoke" in sys.argv)
