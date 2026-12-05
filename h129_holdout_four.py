"""H129 prospective two-cohort FOUR STANDARD independent confirmation.

Frozen candidate: two-pass original-deal H128 public team; frozen reference:
H110 anonymous-zero-protected FrontierRiskTax, not a mutable champion symbol.
Do not use these independent seeds to tune the candidate.
"""
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import CorrectedFourTeam, frozen_h110_four, plan, compatible
from last_copy_shield_standard import paired


def exact_paired_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.
    return min(1., 2 * sum(comb(n, k) for k in range(min(rescues, regressions)+1)) / (2 ** n))


def cohort(start, count, audit=48):
    if count < 2:
        raise ValueError("need paired physical deals")
    arms = {"h110": frozen_h110_four(), "h128_two_pass": CorrectedFourTeam(2, "initial")}
    outcomes = {key: bytearray(count) for key in arms}
    witnesses = {}
    changes = 0
    expected_gain = 0.0
    positive_prefixes = 0
    for index in range(count):
        seed = start + index
        physical = deal(4, Random(seed))
        assert list(map(len, physical)) == [8, 8, 7, 7]
        observations = {}
        for name, policy in arms.items():
            won, transcript = play(physical, policy, Random(seed+10_000_000),
                                   trace=True, cards_per_turn=1)
            outcomes[name][index] = won
            observations[name] = transcript
            if index < audit or (name == "h128_two_pass" and transcript != observations["h110"]):
                assert (independent_replay(physical, transcript) > 10) == won, (seed, name)
                assert all(tuple(p for p, v in moves) ==
                           ((0, 1, 2, 3) if r < 7 else (0, 1))
                           for r, (_t, moves, _a) in enumerate(transcript)), (seed, name)
        old = observations["h110"]
        new = observations["h128_two_pass"]
        assert old[:6] == new[:6], (seed, "changed public opening")
        if len(old) > 6:
            prefix = old[:6]
            table, stats = plan(prefix, 2, "initial")
            before, after, mass, worlds, flips = stats
            assert 0 < mass and 0 <= before <= after <= mass
            expected_gain += (after - before) / mass
            if after > before:
                positive_prefixes += 1
            if index < audit or old != new:
                left = [list(h) for h in physical]
                for _before, moves, _after in prefix:
                    for seat, value in moves:
                        left[seat].remove(value)
                for seat in range(4):
                    pair = tuple(sorted(left[seat]))
                    assert compatible(prefix, seat, pair, arms["h110"]), (seed, seat)
                    if seat in (0, 1) and len(new) > 6:
                        assert pair in table[seat]
                        assert dict(new[6][1])[seat] == table[seat][pair], (seed, seat)
        if new != old:
            changes += 1
            witnesses.setdefault("first_change", seed)
        if outcomes["h128_two_pass"][index] and not outcomes["h110"][index]:
            witnesses.setdefault("first_rescue", seed)
        if outcomes["h110"][index] and not outcomes["h128_two_pass"][index]:
            witnesses.setdefault("first_regression", seed)
        if (index+1) % 500 == 0:
            print("H129_PROGRESS", start, index+1,
                  {key: sum(x) for key, x in outcomes.items()}, flush=True)
    rescues, regressions, delta, half = paired(outcomes["h128_two_pass"], outcomes["h110"])
    print("H129_INDEPENDENT_FOUR", start, count,
          "wins", {key: sum(x) for key, x in outcomes.items()},
          "rescues", rescues, "regressions", regressions,
          "delta_pp", round(delta, 6), "half95_pp", round(half, 6),
          "exact_p", round(exact_paired_p(rescues, regressions), 12),
          "changed_deals", changes, "positive_gain_prefix_occurrences", positive_prefixes,
          "estimated_true_gain_pp", round(100*expected_gain/count, 6),
          "witnesses", witnesses, flush=True)
    return outcomes


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=48)
    args = parser.parse_args()
    cohort(args.start, args.count, args.audit)
