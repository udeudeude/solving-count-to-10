"""Count to 10 game simulator, including the 3-player two-distinct-card variant."""
from collections import Counter
from random import Random

def deal(players, rng):
    deck = [v for v in range(1, 11) for _ in range(3)]
    rng.shuffle(deck)
    return [deck[i::players] for i in range(players)]

def play(hands, policy, rng=None, trace=False, cards_per_turn=1):
    """Simulate a game without exposing other players' unplayed cards.

    Policies see only (own_hand, current_target, public_history, player_id,
    rng). In the two-card variant, they return two distinct values when
    available, otherwise one distinct value. The single-value fallback for
    duplicate-only hands is a documented modeling assumption.
    """
    rng = rng or Random()
    hands = [list(hand) for hand in hands]
    if Counter(x for h in hands for x in h) != Counter({i: 3 for i in range(1, 11)}):
        raise ValueError("hands must be a partition of the 30-card deck")
    if cards_per_turn not in (1, 2):
        raise ValueError("only one-card and two-card modes implemented")
    # FOUR STANDARD is exactly seven simultaneous four-player rounds.
    # The original 8/8/7/7 deal leaves one unused card in each long hand.
    # Do not let the two long hands play an invented eighth round.
    four_standard_limit = (min(map(len, hands))
                           if cards_per_turn == 1 and len(hands) == 4 else None)
    target, history = 1, []
    while (any(hands) and target <= 10
           and (four_standard_limit is None or len(history) < four_standard_limit)):
        choices = []
        for player, hand in enumerate(hands):
            if not hand:
                continue
            selection = policy(tuple(hand), target, tuple(history), player, rng)
            selection = (selection,) if isinstance(selection, int) else tuple(selection)
            required = min(cards_per_turn, len(set(hand)))
            if len(selection) != required or len(set(selection)) != len(selection):
                raise ValueError(f"player {player} must select {required} distinct numbers: {selection}")
            available = Counter(hand)
            if any(available[x] < selection.count(x) for x in selection):
                raise ValueError(f"player {player} selected absent cards: {selection}")
            choices.extend((player, value) for value in selection)
        for player, value in choices:
            hands[player].remove(value)
        counts = Counter(value for _, value in choices)
        unique = {value for value, n in counts.items() if n == 1}
        before = target
        while target in unique:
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


def _select(hand, ordering):
    """Return up to two distinct values in preferred order."""
    present = set(hand)
    return tuple(x for x in ordering if x in present)[:min(2, len(present))]


def two_random(hand, target, history, player, rng):
    return tuple(rng.sample(sorted(set(hand)), k=min(2, len(set(hand)))))


def two_lowest(hand, target, history, player, rng):
    return _select(hand, range(1, 11))


def two_lowest_useful(hand, target, history, player, rng):
    return _select(hand, list(range(target, 11)) + list(range(1, target)))


def two_highest(hand, target, history, player, rng):
    return _select(hand, range(10, 0, -1))


def two_frontier_and_highest(hand, target, history, player, rng):
    useful = [x for x in range(target, 11) if x in hand]
    first = useful[0] if useful else min(hand)
    return _select(hand, [first] + [x for x in range(10, 0, -1) if x != first])


def two_frontier_and_oldest(hand, target, history, player, rng):
    useful = [x for x in range(target, 11) if x in hand]
    first = useful[0] if useful else min(hand)
    return _select(hand, [first] + [x for x in range(1, 11) if x != first])


def two_role_rank(hand, target, history, player, rng):
    values = sorted(set(hand))
    relevant = [x for x in values if x >= target]
    obsolete = [x for x in values if x < target]
    offset = player % 3
    return _select(hand, relevant[offset:] + relevant[:offset] + obsolete)


def two_modulo(hand, target, history, player, rng):
    """Static ownership of each number modulo 3; fallback if necessary."""
    values = sorted(set(hand))
    owned = [x for x in values if (x - 1) % 3 == player]
    nonowned = [x for x in values if (x - 1) % 3 != player]
    return _select(hand, [x for x in owned if x >= target] +
                   [x for x in owned if x < target] +
                   [x for x in nonowned if x < target] +
                   [x for x in nonowned if x >= target])


def two_rotating_modulo(hand, target, history, player, rng):
    """A stalled round rotates number ownership; progress resets the rotation."""
    stalled = 0
    for before, _, after in reversed(history):
        if before == after == target:
            stalled += 1
        else:
            break
    owner = lambda v: (v - 1 + stalled) % 3
    values = sorted(set(hand))
    return _select(hand,
                   [x for x in values if x >= target and owner(x) == player] +
                   [x for x in values if x < target and owner(x) == player] +
                   [x for x in values if x < target and owner(x) != player] +
                   [x for x in values if x >= target and owner(x) != player])


def two_claim_target(hand, target, history, player, rng):
    """Rotate the claimant to the current target on successive failed rounds."""
    stalled = 0
    for before, _, after in reversed(history):
        if before == after == target:
            stalled += 1
        else:
            break
    claimant = (target - 1 + stalled) % 3
    values = sorted(set(hand))
    ordered = ([target] if player == claimant and target in hand else [])
    ordered += [x for x in values if x >= target and (x - 1) % 3 == player and x != target]
    ordered += [x for x in values if x < target and (x - 1) % 3 == player]
    ordered += [x for x in values if x < target and (x - 1) % 3 != player]
    ordered += [x for x in values if x > target and (x - 1) % 3 != player]
    ordered += [target]
    return _select(hand, ordered)


def two_historical_claim(hand, target, history, player, rng):
    """Public-stall rotating claimant, with obsolete cards deprioritized."""
    stalled = 0
    for before, _, after in reversed(history):
        if before == after == target:
            stalled += 1
        else:
            break
    values = sorted(set(hand))
    owned = [x for x in values if x >= target and (x - 1 + stalled) % 3 == player]
    obsolete = [x for x in values if x < target]
    other = [x for x in values if x >= target and (x - 1 + stalled) % 3 != player]
    return _select(hand, owned + obsolete + other)


def two_time_division_order(hand, target, history, player):
    """Full priority ordering for public rotating number ownership."""
    round_number = len(history)
    values = sorted(set(hand))
    owned = lambda v: (v - 1 + round_number) % 3 == player
    return ([v for v in values if v >= target and owned(v)] +
            [v for v in values if v < target and owned(v)] +
            [v for v in values if v < target and not owned(v)] +
            [v for v in values if v >= target and not owned(v)])


def two_time_division(hand, target, history, player, rng):
    """Each round r, number v belongs to player (v - 1 + r) modulo 3."""
    ordered = two_time_division_order(hand, target, history, player)
    return tuple(ordered[:min(2, len(ordered))])


def two_time_division_singleton(hand, target, history, player, rng):
    """Also prioritize target if only one unplayed copy can still exist."""
    ordered = two_time_division_order(hand, target, history, player)
    if target in hand:
        target_played = sum(1 for _, moves, _ in history
                            for _, value in moves if value == target)
        if target_played == 2:
            ordered = [target] + [x for x in ordered if x != target]
    return tuple(ordered[:min(2, len(ordered))])


if __name__ == '__main__':
    benchmark()
