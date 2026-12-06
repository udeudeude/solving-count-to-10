"""H182: actual SIX one-card victories after H181 thinning, with coherent Bayes.

A legal live strategy observes ONLY one's own hand and the previously public
attributed plays. Fourth-round codebooks are computed from the original
physical deal prior, conditional on the COMPLETE H181 predeal opening rule.
Never reuse H126's incompatible posterior under the changed opening.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse

from game import deal, play
from standard_champions import champion_standard
from h181_champion_anchored_thinning_standard import ChampionAnchoredThinning
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


@dataclass(frozen=True)
class H182CorrectedSix:
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.cap not in (2000, 10000) or self.passes not in (1, 2):
            raise ValueError("fixed public six-player computation only")

    def __call__(self, hand, target, history, seat, rng):
        reference = ChampionAnchoredThinning(6, "thin20_spare")
        normal = reference(hand, target, history, seat, rng)
        if len(history) != 3 or len(hand) != 2:
            return normal
        codebooks, mass, stats = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes, "forward",
            "h181_thin20_spare", "initial")
        if not codebooks:
            return normal
        pair = tuple(sorted(hand))
        if pair not in codebooks[seat]:
            raise AssertionError(("own pair excluded from correct prior", seat, pair))
        selected = codebooks[seat][pair]
        if selected not in hand:
            raise AssertionError("public plan chose card absent from own hand")
        return selected


def cohort(start, count, audit=5):
    if count < 2 or not 0 <= audit <= count:
        raise ValueError("physical complete-game cohort must have >=2 deals")
    opening = ChampionAnchoredThinning(6, "thin20_spare")
    arms = {"champion": champion_standard(6),
            "thin_plain": opening,
            "thin_exact": H182CorrectedSix()}
    wins = {key: bytearray(count) for key in arms}
    feasible = {key: bytearray(count) for key in arms}
    stats = Counter()
    witnesses = {}
    for i in range(count):
        seed = start + i
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,)*6
        traces = {}
        for name, policy in arms.items():
            victory, trace = play(physical, policy, Random(seed + 10000000),
                                  cards_per_turn=1, trace=True)
            wins[name][i] = int(victory)
            traces[name] = trace
            opener = champion_standard(6) if name == "champion" else opening
            target, pub, residual = opening_only(physical, 6, opener)
            feasible[name][i] = int(omniscient_two_rounds(target, residual))
            assert not victory or feasible[name][i]
            assert not fatal_public_rank(target, pub) or not feasible[name][i]
            assert trace[:len(pub)] == pub
            if i < audit:
                assert (independent_replay(physical, trace)>10) == victory
                for _before, moves, _after in trace:
                    assert tuple(seat for seat, v in moves) == tuple(range(6))
        assert traces["thin_plain"][:3] == traces["thin_exact"][:3]
        assert feasible["thin_plain"][i] == feasible["thin_exact"][i]
        if len(traces["thin_exact"]) > 3:
            prefix = tuple(traces["thin_exact"][:3])
            tables, mass, info = exact_public_team_plan_six(
                prefix, 10000, 2, "forward", "h181_thin20_spare", "initial")
            if tables:
                stats["posterior_planned"] += 1
                assert 0 < mass and info[2] >= info[1]
                stats["posterior_objective_improved"] += int(info[2] > info[1])
                if i < audit:
                    remaining = [list(hand) for hand in physical]
                    for _before, moves, _after in prefix:
                        for seat, value in moves:
                            remaining[seat].remove(value)
                    for seat, hand in enumerate(remaining):
                        pair = tuple(sorted(hand))
                        assert prior_play_compatible(opening, pair, prefix, seat)
                        assert pair in tables[seat]
                        assert dict(traces["thin_exact"][3][1])[seat] == tables[seat][pair]
            else:
                stats["posterior_skipped"] += 1
        if traces["champion"][:3] != traces["thin_exact"][:3]:
            stats["opening_changed"] += 1
        for name in ("thin_plain", "thin_exact"):
            if wins[name][i] and not wins["champion"][i]:
                witnesses.setdefault(name + "_rescue", seed)
            if wins["champion"][i] and not wins[name][i]:
                witnesses.setdefault(name + "_loss", seed)
        if (i + 1) % 100 == 0:
            print("H182_PROGRESS", start, i+1, flush=True)
    totals = {key: sum(out) for key, out in wins.items()}
    ceilings = {key: sum(out) for key, out in feasible.items()}
    print("H182_COMPLETE", start, count, "actual_wins", totals,
          "opening_physically_feasible", ceilings,
          "stats", dict(stats), "witnesses", witnesses, flush=True)
    for name in ("thin_plain", "thin_exact"):
        r, l, delta, half = paired(wins[name], wins["champion"])
        print("H182_PAIRED", start, name, "rescues", r, "regressions", l,
              "delta_pp", round(delta,6), "half95_pp", round(half,6),
              flush=True)
    return wins, feasible


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=5)
    args = parser.parse_args()
    cohort(args.start, args.count, args.audit)
