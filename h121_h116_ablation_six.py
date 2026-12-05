"""H121: H116-initialized exact team planning, with and without H120 signaling.

All live SIX STANDARD choices use only the player's own hand and public,
attributable history. A common public exact planner enumerates hypothetical
two-card hands, not the actual private hands of other players.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h120_signal_six import H120SignalOpening, H120SignaledTeamSix
from last_copy_shield_standard import paired
from standard_champions import champion_standard


@dataclass(frozen=True)
class H121ExactChampionSix:
    """Preagreed exact contingent plan initialized from confirmed H116."""
    cap: int = 2000
    passes: int = 2

    def __post_init__(self):
        if self.cap not in (100, 2000, 10000) or self.passes not in (1, 2, 3):
            raise ValueError("unregistered H121 complexity convention")

    def __call__(self, hand, target, history, player, rng):
        reference = champion_standard(6)(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2:
            return reference
        tables, mass, stats = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes, "forward", "h116")
        if not tables:
            return reference
        pair = tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("H121 true private pair excluded", player, pair))
        selected = tables[player][pair]
        if selected not in hand:
            raise AssertionError("H121 table selected absent card")
        return selected


def policies():
    return {
        "h116": champion_standard(6),
        "unsignaled_2000": H121ExactChampionSix(2000),
        "unsignaled_10000": H121ExactChampionSix(10000),
        "signal_only": H120SignalOpening(),
        "signaled_2000": H120SignaledTeamSix(2000),
        "signaled_10000": H120SignaledTeamSix(10000),
    }


def _residual(physical, history):
    leftover = [list(hand) for hand in physical]
    for before, moves, after in history:
        for seat, value in moves:
            leftover[seat].remove(value)
    return leftover


def cohort(start, count, audit=20):
    """Prospectively fixed, paired ORIGINAL-ENGINE development experiment."""
    if count < 2:
        raise ValueError("minimum two paired physical games")
    arms = policies()
    outcome = {name: bytearray(count) for name in arms}
    samples = Counter()
    witnesses = {}
    for i in range(count):
        seed = start + i
        physical = deal(6, Random(seed))
        histories = {}
        for name, policy in arms.items():
            won, history = play(physical, policy, Random(seed+10_000_000),
                                cards_per_turn=1, trace=True)
            outcome[name][i] = won
            histories[name] = history
            if i < audit or (name != "h116" and history != histories["h116"]):
                assert (independent_replay(physical, history) > 10) == won, (
                    seed, name, "original-source replay")
                assert all(tuple(p for p, v in moves) == tuple(range(6))
                           for before, moves, after in history), (seed, name)
        original = histories["h116"]
        signal = histories["signal_only"]
        assert original[:2] == signal[:2], (seed, "signal changed early opening")
        for name in ("unsignaled_2000", "unsignaled_10000"):
            assert histories[name][:3] == original[:3], (seed, name)
        for name in ("signaled_2000", "signaled_10000"):
            assert histories[name][:3] == signal[:3], (seed, name)
        if len(original) >= 3:
            assert len(signal) >= 3
            assert original[2][2] == signal[2][2], (
                seed, "obsolete signal changed immediate frontier")
            prior = dict(original[2][1])
            signaled = dict(signal[2][1])
            changes = [(seat, prior[seat], signaled[seat])
                       for seat in range(6) if prior[seat] != signaled[seat]]
            if changes:
                samples["signal_changed_games"] += 1
                samples["signal_changed_seats"] += len(changes)
                witnesses.setdefault("signal_change", seed)
                for seat, a, b in changes:
                    assert a < original[2][0] and b < original[2][0], (
                        seed, seat, a, b, "nonobsolete signal")
        for name in arms:
            if name == "h116":
                continue
            if outcome[name][i] and not outcome["h116"][i]:
                witnesses.setdefault((name, "rescue"), seed)
            if outcome["h116"][i] and not outcome[name][i]:
                witnesses.setdefault((name, "regression"), seed)
        # Independent physical support validation, including each real
        # private residual pair and public-table action in a sampled audit.
        if i < audit:
            for label, public in (("h116", original), ("signal", signal)):
                if len(public) < 3:
                    continue
                prefix = tuple(public[:3])
                residual = _residual(physical, prefix)
                reference = champion_standard(6) if label == "h116" else H120SignalOpening()
                for seat in range(6):
                    pair = tuple(sorted(residual[seat]))
                    assert len(pair) == 2
                    assert prior_play_compatible(reference, pair, prefix, seat), (
                        seed, label, seat, "true physical world removed")
                if len(public) > 3:
                    for cap in (2000, 10000):
                        tables, mass, detail = exact_public_team_plan_six(
                            prefix, cap, 2, "forward", label)
                        assert detail[2] >= detail[1], (
                            seed, label, cap, "nonmonotone team mass")
                        if not tables:
                            continue
                        assert mass > 0
                        arm = ("unsignaled_" if label == "h116" else "signaled_") + str(cap)
                        actual = dict(histories[arm][3][1])
                        for seat in range(6):
                            pair = tuple(sorted(residual[seat]))
                            assert pair in tables[seat], (seed, arm, seat)
                            assert actual[seat] == tables[seat][pair], (
                                seed, arm, seat, "played vs table")
        # Mechanism: distinct exact planner coverage for each causal arm,
        # measured on the identical physical deals rather than pooled only.
        if len(original) > 3:
            for label, public in (("h116", original), ("signal", signal)):
                for cap in (2000, 10000):
                    tables, mass, detail = exact_public_team_plan_six(
                        tuple(public[:3]), cap, 2, "forward", label)
                    key = label + "_" + str(cap)
                    samples[(key, "eligible")] += int(bool(tables))
                    samples[(key, "worlds_sum")] += detail[0]
                    samples[(key, "flips")] += detail[3]
                    assert detail[2] >= detail[1]
        if (i+1) % 100 == 0:
            print("H121_PROGRESS", start, i+1,
                  {name: sum(values) for name, values in outcome.items()},
                  flush=True)
    print("H121_SIX", start, count, "wins",
          {name: sum(values) for name, values in outcome.items()},
          "mechanism", {str(k): v for k, v in samples.items()},
          "witnesses", {str(k): v for k, v in witnesses.items()},
          flush=True)
    for name in arms:
        if name == "h116":
            continue
        r, l, delta, half95 = paired(outcome[name], outcome["h116"])
        print("H121_PAIRED", start, name, "vs_h116", r, l,
              "delta_pp", round(100*delta, 6),
              "half95_pp", round(100*half95, 6), flush=True)
    for cap in (2000, 10000):
        a, b = "signaled_"+str(cap), "unsignaled_"+str(cap)
        r, l, delta, half95 = paired(outcome[a], outcome[b])
        print("H121_CAUSAL_SIGNAL", start, cap, "signal_vs_no_signal",
              r, l, "delta_pp", round(100*delta,6),
              "half95_pp", round(100*half95,6), flush=True)
    return outcome


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=20)
    args = p.parse_args()
    cohort(args.start, args.count, args.audit)
