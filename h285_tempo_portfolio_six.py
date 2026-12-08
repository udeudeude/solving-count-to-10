"""H285: stronger public-conditioned SIX final-round portfolio, legal original STANDARD.

Hypothesis: more counterfactual optimization with the *same* first-three-round
opening improves complete-game outcomes. No opponent private hand is read by
the live policy. Development seeds were frozen before inspecting outcomes.
The exact conditioned original 30-card posterior remains H116, since H285
does not alter any of the first three rounds.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse
import json

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard, pre_h191_standard
from exact_public_team_six import exact_public_team_plan_six
from h196_bidirectional_six import exact_paired_p

SEEDS = (2026855100, 2026955100)
GAMES = 400


@dataclass(frozen=True)
class H285TempoPortfolioSix:
    def __call__(self, hand, target, history, seat, rng):
        baseline = pre_h191_standard(6)
        if len(history) != 3 or len(hand) != 2:
            return baseline(hand, target, history, seat, rng)
        tables, _mass, _stats = exact_public_team_plan_six(
            tuple(history), 10000, 2, "best_four",
            "h116", "initial", "portfolio_parity")
        if not tables:
            return baseline(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H285 true own hand outside conditioned support", seat, own))
        return tables[seat][own]


def cohort(start, n=GAMES):
    if start not in SEEDS or not 2 <= n <= GAMES:
        raise ValueError("H285 only accepts frozen, distinct original-deck development blocks")
    counts = Counter()
    witnesses = {}
    champion = champion_standard(6)
    challenger = H285TempoPortfolioSix()
    for k in range(n):
        seed = start + k
        physical = deal(6, Random(seed))
        assert tuple(map(len, physical)) == (5,) * 6
        old, old_trace = play(physical, champion, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
        new, new_trace = play(physical, challenger, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
        for won, trace in ((old, old_trace), (new, new_trace)):
            if (independent_replay(physical, trace) > 10) != won:
                raise AssertionError(("H285 physical replay mismatch", seed))
            if any(tuple(seat for seat, _ in moves) != tuple(range(6))
                   for _, moves, _ in trace):
                raise AssertionError(("H285 one-card public attribution violated", seed))
        if old_trace[:3] != new_trace[:3]:
            raise AssertionError(("H285 must retain exact source opening", seed))
        counts["deals"] += 1
        counts["champion_wins"] += int(old)
        counts["challenger_wins"] += int(new)
        counts["rescues"] += int(new and not old)
        counts["regressions"] += int(old and not new)
        counts["changed_final_choice"] += int(old_trace != new_trace)
        if new and not old:
            witnesses.setdefault("first_rescue", seed)
        if old and not new:
            witnesses.setdefault("first_regression", seed)
        if k % 100 == 99:
            print("H285_PROGRESS", start, k + 1, flush=True)
    result = {"players": 6, "start": start, "games": n,
              "counts": dict(sorted(counts.items())),
              "witnesses": witnesses,
              "paired_exact_two_sided_p": exact_paired_p(
                  counts["rescues"], counts["regressions"])}
    print("H285_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int, choices=SEEDS)
    parser.add_argument("games", type=int, nargs="?", default=GAMES)
    args = parser.parse_args()
    cohort(args.start, args.games)
