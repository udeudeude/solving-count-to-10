"""Paired *offline* full-information gap for standard 4/5/6-player champions.

The omniscient integer solver may inspect the entire deal ONLY as an
EXTERNAL comparator. The actual champion is called strictly through
game.play's player-private interface. This is a gap diagnostic and not a
playable omniscient strategy. All figures use identical seeded deals.
"""
from collections import Counter
from random import Random
from time import monotonic

from game import deal, play
from omniscient_oracle import omniscient_plan, independent_replay


def champions():
    from free_absence import FreeAbsence
    from pair_flip_four import PairFour
    from five_exact import five_champion
    from joint_five import JointFive
    from bayesian_endgame import champion
    from exact_expectation import ExactExpectationDecision
    return {
        4: PairFour(FreeAbsence(4, 1, "all")),
        5: JointFive(five_champion(), "target"),
        6: ExactExpectationDecision(champion(), "target"),
    }


def compare(start=99050000, sample=300):
    for players, policy in champions().items():
        t0 = monotonic()
        outcomes = Counter()
        first_gap = None
        for seed in range(start, start + sample):
            hands = deal(players, Random(seed))
            legal = play(hands, policy, Random(seed + 10000000),
                         cards_per_turn=1)
            possible, schedule = omniscient_plan(hands, time_limit=1)
            if possible is True:
                if independent_replay(hands, schedule) != 11:
                    raise AssertionError("oracle witness is not a win")
                if not legal and first_gap is None:
                    first_gap = {"seed": seed, "hands": hands,
                                 "omniscient_rounds": schedule}
                outcomes["oracle_possible"] += 1
                outcomes["champion_win" if legal else "information_policy_gap"] += 1
            elif possible is False:
                if legal:
                    raise AssertionError(("legal policy won a solver-proved impossible deal", seed))
                outcomes["proved_impossible"] += 1
            else:
                outcomes["oracle_unknown"] += 1
                outcomes["champion_win_unknown" if legal else "champion_loss_unknown"] += 1
        print("PAIRED_OMNISCIENT", players, "seeds", start, start + sample - 1,
              "results", dict(outcomes), "first_witness", first_gap,
              "seconds", round(monotonic() - t0, 3), flush=True)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", type=int, default=300)
    parser.add_argument("--start", type=int, default=99050000)
    args = parser.parse_args()
    compare(args.start, args.sample)
