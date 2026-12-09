"""H334: matched corrected legal seven-round FOUR complete-game audit.

Historical FOUR results incorrectly counted an eighth two-seat round.
Prospective development cohorts below are NEW and do not reuse H263 holdouts.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import advance
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from h256_terminal_ten_public_lottery import paired_exact_p

SEEDS = (2811400000, 2812400000)
GAMES = 600


def cohort(start, games=GAMES):
    if start not in SEEDS or not 2 <= games <= GAMES:
        raise ValueError("Frozen H334 FOUR original physical development only")
    policies = {"H220_corrected": H220CoherentFour(),
                "H262_corrected": H262CoherentFour()}
    stats = Counter()
    witnesses = {}
    for j in range(games):
        seed = start + j
        hands = deal(4, Random(seed))
        assert tuple(map(len, hands)) == (8, 8, 7, 7)
        outcomes = {}
        for name, policy in policies.items():
            won, transcript = play(hands, policy, Random(seed + 10_000_000),
                                   cards_per_turn=1, trace=True)
            assert (independent_replay(hands, transcript) > 10) == won
            assert len(transcript) <= 7
            assert all(tuple(p for p, _ in moves) == (0, 1, 2, 3)
                       for _, moves, _ in transcript)
            if not won:
                assert len(transcript) == 7
            remaining = [list(h) for h in hands]
            for before, moves, after in transcript:
                for seat, card in moves:
                    remaining[seat].remove(card)
            if len(transcript) == 7:
                assert tuple(map(len, remaining)) == (1, 1, 0, 0)
                stats[name + "_played_all_seven"] += 1
            if not won:
                stats[name + "_defeats"] += 1
                assert len(transcript) == 7
                # A diagnostic ONLY: the forbidden eighth round would have
                # forced these two remaining cards, potentially a false win.
                if advance(transcript[-1][2],
                           (remaining[0][0], remaining[1][0])) > 10:
                    stats[name + "_illegal_eighth_would_rescue"] += 1
                    witnesses.setdefault(name + "_false_eighth_win", seed)
            stats[name + "_victories"] += int(won)
            outcomes[name] = bool(won)
        if outcomes["H262_corrected"] and not outcomes["H220_corrected"]:
            stats["H262_rescues"] += 1
            witnesses.setdefault("H262_rescue", seed)
        if outcomes["H220_corrected"] and not outcomes["H262_corrected"]:
            stats["H262_regressions"] += 1
            witnesses.setdefault("H262_regression", seed)
        stats["games"] += 1
        if (j + 1) % 100 == 0:
            print("H334_PROGRESS", start, j + 1,
                  {k: stats[k] for k in
                   ("H220_corrected_victories", "H262_corrected_victories")},
                  flush=True)
    result = {"seed_start": start, "games": games,
              "stats": dict(sorted(stats.items())),
              "paired_exact_p": paired_exact_p(
                  stats["H262_rescues"], stats["H262_regressions"]),
              "witnesses": witnesses,
              "rules": "FOUR seven full rounds, 8/8/7/7, two unused cards"}
    print("H334_COMPLETE", json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int, choices=SEEDS)
    parser.add_argument("games", nargs="?", type=int, default=GAMES)
    args = parser.parse_args()
    cohort(args.start, args.games)
