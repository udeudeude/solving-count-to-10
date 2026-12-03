"""Deterministic evolutionary search of PRE-AGREED, legally local policies.

Unlike a schedule-parameter sweep, this search mutates the per-value
ownership map, clock direction, certificate horizon, and selection ordering.
It does not expose other players' cards to any policy. It is deliberately
small exploratory work, NOT independently confirmed evidence of superiority.

Training: 350 deals per count, seeds 20000000..20000349.
Exploratory screening: distinct 3,000-deal seeds 21000000..21002999.
Additional untouched confirmatory research uses reverse_clock_results.py.

Run: python -u evolve_clocks.py  (long; all standard counts)
     python -u evolve_clocks.py --smoke
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal, play


@dataclass(frozen=True)
class Genome:
    players: int
    mapping: tuple
    step: int = 1
    phase: int = 0
    horizon: int = 3
    target_first: int = 0
    obsolete_first: int = 0
    descending: int = 0

    def __call__(self, hand, target, history, player, rng):
        r = len(history)
        public = Counter(v for _, moves, _ in history for _, v in moves)
        values = sorted(set(hand))
        owner = lambda v: ((self.mapping[v-1] + r*self.step +
                            self.phase) % self.players == player)
        if self.target_first and target in hand and owner(target):
            return target
        certificates = [v for v in values
                        if target <= v < target + self.horizon
                        and hand.count(v) + public[v] == 3]
        if certificates:
            return certificates[0]
        if self.obsolete_first:
            rank = lambda v: (0 if v < target else
                              (1 if owner(v) else 2), v)
        else:
            rank = lambda v: (
                (0 if v >= target and owner(v) else
                 1 if v < target and owner(v) else
                 2 if v < target else 3),
                (-v if self.descending and v >= target else v))
        return min(values, key=rank)


def baseline(n):
    return Genome(n, tuple((v-1) % n for v in range(1, 11)),
                  horizon=1 if n == 4 else 3)


def mutate(parent, rng):
    n = parent.players
    mapping = list(parent.mapping)
    kind = rng.randrange(5)
    if kind == 0:
        index = rng.randrange(10)
        mapping[index] = rng.randrange(n)
    elif kind == 1:
        a, b = rng.sample(range(10), 2)
        mapping[a], mapping[b] = mapping[b], mapping[a]
    elif kind == 2:
        index = rng.randrange(10)
        mapping[index] = (mapping[index] +
                          rng.choice((-2, -1, 1, 2))) % n
    step, phase = parent.step, parent.phase
    horizon, first = parent.horizon, parent.target_first
    obsolete, descending = parent.obsolete_first, parent.descending
    if kind == 3:
        step = rng.choice((0, 1, 2, 3, n - 1))
        phase = rng.randrange(n)
    if kind == 4:
        horizon = rng.choice((0, 1, 2, 3, 4))
        first, obsolete, descending = (rng.randrange(2) for _ in range(3))
    return Genome(n, tuple(mapping), step, phase, horizon,
                  first, obsolete, descending)


def run(n, smoke=False):
    random = Random(10000 + n)
    count_train = 50 if smoke else 350
    count_screen = 80 if smoke else 3000
    train = [deal(n, Random(20000000 + i)) for i in range(count_train)]
    screening = [deal(n, Random(21000000 + i))
                 for i in range(count_screen)]
    founder = baseline(n)
    population = [founder] + [mutate(founder, random) for _ in range(12)]
    cached = {}

    def score(genome):
        if genome not in cached:
            cached[genome] = sum(play(hands, genome) for hands in train)
        return cached[genome]

    for generation in range(2):
        candidates = set(population)
        for _ in range(25):
            parent = random.choice(sorted(population, key=lambda g: -score(g))[:8])
            candidates.add(mutate(parent, random))
        population = sorted(candidates, key=lambda g: -score(g))[:24]
        print("TRAIN", n, generation, "baseline", score(founder),
              "top", score(population[0]), population[0], flush=True)
    for index, genome in enumerate([founder] + population[:5]):
        wins = sum(play(hands, genome) for hands in screening)
        print("EXPLORATORY_SCREEN", n, index, "wins", wins,
              "deals", len(screening), genome, flush=True)


if __name__ == "__main__":
    import sys
    for n in (4, 5, 6):
        run(n, "--smoke" in sys.argv)
