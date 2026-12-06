"""H199: three rather than two exact Bayesian coordinate sweeps in SIX STANDARD.

This is a legal, preagreed, public computation: live actions use solely the
actor's own remaining cards, public attributable history, and seat number.
H126 frozen opening/fallback, full original physical-deal posterior, no leaks.
"""
import argparse
from dataclasses import dataclass
from math import comb
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h196_bidirectional_six import H196BidirectionalSix
from standard_champions import pre_h191_standard


@dataclass(frozen=True)
class H199ThirdSweepSix:
    cap: int = 10000

    def __post_init__(self):
        if self.cap != 10000:
            raise ValueError("frozen 10000-world cap")

    def __call__(self, hand, target, history, seat, rng):
        if len(history) != 3 or len(hand) != 2:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        tables, _mass, _stats = exact_public_team_plan_six(
            tuple(history), self.cap, 3, "best", "h116", "initial", "portfolio")
        if not tables:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("physical own pair missing in posterior", seat, own))
        action = tables[seat][own]
        if action not in hand:
            raise AssertionError("H199 selected absent card")
        return action


def paired_p(rescues, losses):
    n = rescues + losses
    if not n:
        return 1.0
    return min(1.0, 2 * sum(comb(n, k) for k in
                           range(min(rescues, losses) + 1)) / 2**n)


def cohort(start, count, audit=10):
    if start not in (1070600000, 1071600000) or count != 400:
        raise ValueError("H199 2x400 preregistered exploratory cohorts only")
    if not 0 <= audit <= count:
        raise ValueError("invalid replay audit")
    policies = {"h126": pre_h191_standard(6),
                "h196": H196BidirectionalSix(),
                "h199": H199ThirdSweepSix()}
    wins = {name: 0 for name in policies}
    discord = {name: [0, 0] for name in ("h126", "h196")}
    witnesses = {}
    public_eligible = 0
    strict_gain = 0
    sum_gain = 0.0
    for i in range(count):
        seed = start + i
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,) * 6
        outcomes, traces = {}, {}
        for name, policy in policies.items():
            outcome, history = play(physical, policy, Random(seed + 10000000),
                                    trace=True, cards_per_turn=1)
            outcomes[name] = outcome
            traces[name] = history
            wins[name] += outcome
            if i < audit or name == "h199" and history != traces["h126"]:
                assert (independent_replay(physical, history) > 10) == outcome
        assert traces["h126"][:3] == traces["h196"][:3] == traces["h199"][:3]
        for base in ("h126", "h196"):
            if outcomes["h199"] and not outcomes[base]:
                discord[base][0] += 1
                witnesses.setdefault((base, "rescue"), seed)
            if outcomes[base] and not outcomes["h199"]:
                discord[base][1] += 1
                witnesses.setdefault((base, "regression"), seed)
        if len(traces["h126"]) > 3:
            prefix = tuple(traces["h126"][:3])
            tab2, mass2, stats2 = exact_public_team_plan_six(
                prefix, 10000, 2, "best", "h116", "initial", "portfolio")
            tab3, mass3, stats3 = exact_public_team_plan_six(
                prefix, 10000, 3, "best", "h116", "initial", "portfolio")
            assert bool(tab2) == bool(tab3)
            assert mass2 == mass3
            if tab3:
                public_eligible += 1
                assert stats3[2] >= stats2[2] >= stats2[1]
                strict_gain += int(stats3[2] > stats2[2])
                sum_gain += (stats3[2] - stats2[2]) / mass3
        if (i + 1) % 100 == 0:
            print("H199_PROGRESS", start, i + 1, wins, flush=True)
    print("H199_COMPLETE", start, count, "wins", wins,
          "eligible", public_eligible, "strict_three_sweep", strict_gain,
          "avg_exact_score_gain_pp_of_all_games", 100 * sum_gain / count,
          "discord", {name: {"rescues": pair[0], "losses": pair[1],
                             "p": paired_p(*pair)} for name, pair in discord.items()},
          "witnesses", dict((str(k), v) for k, v in witnesses.items()),
          flush=True)
    return wins, discord


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int, choices=(1070600000, 1071600000))
    parser.add_argument("count", type=int, choices=(400,))
    args = parser.parse_args()
    cohort(args.start, args.count)
