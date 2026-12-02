"""Exploratory policy search with disjoint training and validation seeds.

Not the final benchmark: run official_results.py for the independent
20,000-deal comparison. Candidate selection must not use its seed range.
"""
from random import Random
from game import deal, play, two_rotating_modulo, two_lowest, two_modulo


def make_rotator(mode, step, obsolete, singleton):
    def policy(hand, target, history, player, rng):
        stalled = 0
        for before, _, after in reversed(history):
            if before == after == target:
                stalled += 1
            else:
                break
        phase = {'stall': stalled, 'halfstall': stalled//2,
                 'time': len(history), 'none': 0}[mode]
        def owner(value):
            return (value - 1 + step*phase) % 3
        values = sorted(set(hand))
        relevant_owned = [v for v in values if v >= target and owner(v) == player]
        obsolete_owned = [v for v in values if v < target and owner(v) == player]
        obsolete_other = [v for v in values if v < target and owner(v) != player]
        relevant_other = [v for v in values if v >= target and owner(v) != player]
        if obsolete == 'own-first':
            ordered = obsolete_owned + relevant_owned + obsolete_other + relevant_other
        elif obsolete == 'old-first':
            ordered = obsolete_owned + obsolete_other + relevant_owned + relevant_other
        elif obsolete == 'last':
            ordered = relevant_owned + relevant_other + obsolete_owned + obsolete_other
        else:
            ordered = relevant_owned + obsolete_owned + obsolete_other + relevant_other
        if singleton and target in hand:
            played = sum(1 for _, moves, _ in history for _, v in moves if v == target)
            if played == 2:
                ordered = [target] + [v for v in ordered if v != target]
        return tuple(ordered[:min(2, len(values))])
    policy.__name__ = f"{mode}_step{step}_{obsolete}_singleton{int(singleton)}"
    return policy


def evaluate(policies, n, seed):
    wins = [0] * len(policies)
    for k in range(n):
        hands = deal(3, Random(seed + k))
        for i, policy in enumerate(policies):
            wins[i] += play(hands, policy, cards_per_turn=2)
    return [(policy.__name__, wins[i], n) for i, policy in enumerate(policies)]


def run():
    policies = [two_lowest, two_modulo, two_rotating_modulo]
    for mode in ('stall', 'halfstall', 'time', 'none'):
        for step in (1, 2):
            for obsolete in ('default', 'own-first', 'old-first', 'last'):
                for singleton in (False, True):
                    policies.append(make_rotator(mode, step, obsolete, singleton))
    ranked = sorted(evaluate(policies, 400, 20261202), key=lambda x: x[1], reverse=True)
    print('Training: 400 deals per policy, seeds 20261202..20261601')
    print(*ranked[:15], sep='\n')
    finalists = {name for name, _, _ in ranked[:10]}
    holdout = [p for p in policies if p.__name__ in finalists or p in policies[:3]]
    print('Exploratory validation: 5000 deals, seeds 20500000..20504999')
    print(*sorted(evaluate(holdout, 5000, 20500000),
                  key=lambda x: x[1], reverse=True), sep='\n')


if __name__ == '__main__':
    run()
