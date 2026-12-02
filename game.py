"""Count to 10 simulation, standard one-card-per-active-player variant."""
from collections import Counter
from random import Random

def deal(players, rng):
    deck = [v for v in range(1, 11) for _ in range(3)]
    rng.shuffle(deck)
    return [deck[i::players] for i in range(players)]

def play(hands, policy, rng=None, trace=False):
    rng = rng or Random()
    hands = [list(h) for h in hands]
    assert Counter(x for h in hands for x in h) == Counter({i: 3 for i in range(1, 11)})
    target, history = 1, []
    while any(hands) and target <= 10:
        choices = [(i, policy(tuple(hand), target, tuple(history), i, rng))
                   for i, hand in enumerate(hands) if hand]
        for i, value in choices:
            assert value in hands[i]
            hands[i].remove(value)
        counts = Counter(value for _, value in choices)
        valid = {v for v, n in counts.items() if n == 1}
        before = target
        while target in valid:
            target += 1
        history.append((before, tuple(choices), target))
    return (target > 10, tuple(history)) if trace else target > 10

def random_policy(hand, target, history, player, rng):
    return rng.choice(hand)

def lowest(hand, target, history, player, rng):
    return min(hand)

def lowest_useful(hand, target, history, player, rng):
    return min((x for x in hand if x >= target), default=min(hand))

def highest(hand, target, history, player, rng):
    return max(hand)

def benchmark(n=10000, seed=20261202):
    strategies = [random_policy, lowest, lowest_useful, highest]
    for players in (3, 4, 5, 6):
        wins = {s.__name__: 0 for s in strategies}
        for k in range(n):
            hands = deal(players, Random(seed + k))
            for s in strategies:
                wins[s.__name__] += play(hands, s, Random(seed + k + 10000000))
        print(players, {name: round(v / n, 4) for name, v in wins.items()})

if __name__ == '__main__':
    benchmark()
