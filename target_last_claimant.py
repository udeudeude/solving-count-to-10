"""Test whether forbidding voluntary target fallback reduces collisions.

Only the target's publicly nominated seat has target-first priority.
Other seats move noncertified, unowned target cards to the very end of
their fallback list, retaining collision-free monopoly certificates.
They still must play one card in every active round.

Exploration: 120500000 / 120600000, 5,000 paired deals each.
Independent fresh cohort: 121500000 / 121600000, 20,000 each.
No promotion to an exact Bayesian champion is permissible: the opening is
different, and earlier posterior calculations would be misconditioned.
"""
from random import Random

from claimant_relay_standard import ClaimantRelay, paired
from evolved_codebook import BookSix
from five_exact import five_champion
from game import deal, play
from final_round_reservation import independent_replay


def policies(players):
    base = five_champion() if players == 5 else BookSix()
    return {
        "base": base,
        "strict_fixed": ClaimantRelay(players, "fixed",
                                      nonowner_target_last=True),
        "strict_baton1": ClaimantRelay(players, "baton_absent", 1, True),
        "strict_baton2": ClaimantRelay(players, "baton_absent", 2, True),
        "relay1": ClaimantRelay(players, "baton_absent", 1),
    }


def cohort(players, start, count, audit=30):
    policy = policies(players)
    outcomes = {name: bytearray(count) for name in policy}
    first = {}
    for i in range(count):
        hands = deal(players, Random(start + i))
        for name, p in policy.items():
            if i < audit:
                win, history = play(hands, p, trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == win
                assert all(len(moves) == players for _, moves, _ in history)
            else:
                win = play(hands, p, cards_per_turn=1)
            outcomes[name][i] = int(win)
        for name in policy:
            if name != "base" and outcomes[name][i] != outcomes["base"][i]:
                first.setdefault((name, bool(outcomes[name][i])), start+i)
    print("TARGET_LAST", players, start, count, "base",
          sum(outcomes["base"]), flush=True)
    for name, result in outcomes.items():
        if name == "base":
            continue
        rescue, reg, delta, half = paired(result, outcomes["base"])
        print(name, "wins", sum(result), "rescue", rescue, "regress",
              reg, "gain_pp", round(delta, 5), "95_half_pp",
              round(half, 5), "rescue_seed", first.get((name, True)),
              "regression_seed", first.get((name, False)), flush=True)
    return outcomes


if __name__ == "__main__":
    import argparse
    arg = argparse.ArgumentParser()
    arg.add_argument("players", type=int, choices=(5, 6))
    arg.add_argument("start", type=int)
    arg.add_argument("count", type=int)
    args = arg.parse_args()
    cohort(args.players, args.start, args.count)
