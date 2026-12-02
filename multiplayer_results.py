"""Paired-deal comparison for 4, 5 and 6 players. Standard library only.
Run: python multiplayer_results.py
Exploratory seed 31000000 (3000 deals); independent seed 32000000 (10000 deals).
"""
from collections import Counter
from random import Random
from game import deal, play, lowest, lowest_useful

def coordinated(rotation=True, horizon=0, certificate_first=False):
    def choose(hand, target, history, player, rng):
        n = NUMBER_OF_PLAYERS[0]
        round_no = len(history)
        played = Counter(v for _, moves, _ in history for _, v in moves)
        values = sorted(set(hand))
        def owned(v):
            return (v - 1 + (round_no if rotation else 0)) % n == player
        if certificate_first and target in hand and played[target] + hand.count(target) == 3:
            return target
        if horizon:
            certified = [v for v in values if target <= v < target + horizon
                         and played[v] + hand.count(v) == 3]
            if certified:
                return certified[0]
        ordering = ([v for v in values if v >= target and owned(v)] +
                    [v for v in values if v < target and owned(v)] +
                    [v for v in values if v < target and not owned(v)] +
                    [v for v in values if v >= target and not owned(v)])
        return ordering[0]
    return choose

NUMBER_OF_PLAYERS = [4]
STRATEGIES = {
    'lowest': lowest,
    'lowest_useful': lowest_useful,
    'fixed_ownership': coordinated(False),
    'rotate_every_round': coordinated(),
    'certified_target': coordinated(horizon=1, certificate_first=True),
    'certified_next_three': coordinated(horizon=3, certificate_first=True),
    'certified_next_five': coordinated(horizon=5, certificate_first=True),
}

def run(players, start, count):
    NUMBER_OF_PLAYERS[0] = players
    wins = Counter()
    paired = {name: [0, 0] for name in STRATEGIES}
    for seed in range(start, start + count):
        hands = deal(players, Random(seed))
        results = {name: play(hands, strategy, Random(seed + 10000000))
                   for name, strategy in STRATEGIES.items()}
        for name, success in results.items():
            wins[name] += success
            paired[name][0] += int(success and not results['lowest'])
            paired[name][1] += int(results['lowest'] and not success)
    print(players, start, count, dict(wins), paired)
    return wins

if __name__ == '__main__':
    for players in (4, 5, 6):
        run(players, 31000000, 3000)
        run(players, 32000000, 10000)
