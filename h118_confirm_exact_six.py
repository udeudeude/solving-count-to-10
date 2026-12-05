"""H118 frozen SIX exact contingent public-team original-engine confirmation."""
from collections import Counter
from random import Random

from exact_public_team_six import ExactPublicTeamSix, exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from last_copy_shield_standard import paired
from standard_champions import pre_h116_six


def cohort(start, count, audit=48):
    if count < 2:
        raise ValueError("a physical paired cohort needs two or more deals")
    reference = pre_h116_six()  # preserve frozen H118 shield comparator
    challenger = ExactPublicTeamSix(10000, 2, "forward")
    old, new = bytearray(count), bytearray(count)
    stats, witness = Counter(), {}
    for i in range(count):
        seed = start + i
        physical = deal(6, Random(seed))
        a, old_trace = play(physical, reference, Random(seed + 10_000_000),
                            trace=True, cards_per_turn=1)
        b, new_trace = play(physical, challenger, Random(seed + 10_000_000),
                            trace=True, cards_per_turn=1)
        old[i], new[i] = a, b
        assert old_trace[:3] == new_trace[:3], ("altered opening", seed)
        if b and not a:
            stats["rescues"] += 1
            witness.setdefault("rescue", seed)
        if a and not b:
            stats["regressions"] += 1
            witness.setdefault("regression", seed)
        if i < audit or old_trace != new_trace:
            # Every changed physical game, not merely a convenience sample,
            # receives independent original-source transcript replay.
            assert (independent_replay(physical, old_trace) > 10) == a
            assert (independent_replay(physical, new_trace) > 10) == b
            for transcript in (old_trace, new_trace):
                left = [list(h) for h in physical]
                for _t, moves, _next in transcript:
                    assert tuple(p for p, _v in moves) == tuple(
                        p for p, h in enumerate(left) if h)
                    for p, value in moves:
                        assert value in left[p], (seed, p, value)
                        left[p].remove(value)
        if old_trace == new_trace:
            continue
        stats["changed_deals"] += 1
        witness.setdefault("first_change", seed)
        prefix = old_trace[:3]
        tables, mass, diagnosis = exact_public_team_plan_six(
            prefix, 10000, 2, "forward")
        assert tables and mass > 0 and diagnosis[2] >= diagnosis[1], seed
        left = [list(h) for h in physical]
        for _t, moves, _next in prefix:
            for p, value in moves:
                left[p].remove(value)
        prior = dict(old_trace[3][1])
        altered = dict(new_trace[3][1])
        nchanged = 0
        for p in range(6):
            typ = tuple(sorted(left[p]))
            assert len(typ) == 2 and typ in tables[p], (seed, p, typ)
            assert altered[p] == tables[p][typ] and altered[p] in typ
            nchanged += int(prior[p] != altered[p])
        assert nchanged > 0
        stats["seat_changes"] += nchanged
        if (i + 1) % 1000 == 0:
            print("H118_PROGRESS", start, i + 1, "old", sum(old),
                  "new", sum(new), "rescues", stats["rescues"],
                  "regressions", stats["regressions"], flush=True)
    rescued, regressed, difference, half95 = paired(new, old)
    assert (rescued, regressed) == (stats["rescues"], stats["regressions"])
    print("H118_FROZEN_EXACT_SIX", start, count,
          "champion_wins", sum(old), "challenger_wins", sum(new),
          "rescues", rescued, "regressions", regressed,
          "delta_pp", round(difference, 6), "half95_pp", round(half95, 6),
          "metrics", dict(stats), "witnesses", witness, flush=True)
    return old, new


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=48)
    args = parser.parse_args()
    cohort(args.start, args.count, args.audit)
