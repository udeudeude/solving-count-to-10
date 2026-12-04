"""Private Monte Carlo first-round best response for STANDARD four/five/six.

One preannounced specialist (default seat 0) may replace only their first
card. The other seats and all later rounds follow the ORIGINAL fixed opening
policy, so the comparison and rollout objective are well specified.

Each hypothetical complete deal is sampled from the physical 30-card deck
CONDITIONED ONLY ON THE SPECIALIST'S OWN CARDS. It is never the actual hidden
deal. The random seed is a deterministic function of the specialist's own
multiset and public parameters, not the engine's deal seed or random state.
Nothing is revealed or discussed after dealing.

This is an approximate decentralized best response, not the full-information
oracle. Its finite Monte Carlo estimates have selection error and can lose.
Never reuse an old-opening Bayesian endgame without recomputing its posterior.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from game import deal, play
from final_round_reservation import independent_replay


def fixed_base(players):
    if players == 4:
        from plurality_rescue import PluralityRescue
        return PluralityRescue()
    if players == 5:
        from five_exact import five_champion
        return five_champion()
    if players == 6:
        from evolved_codebook import BookSix
        return BookSix()
    raise ValueError("only four-, five-, or six-player STANDARD")


def private_seed(players, seat, hand):
    """Stable 64-bit FNV-style mixing; NEVER take the actual deal seed."""
    x = 1469598103934665603
    for value in (players, seat, *sorted(hand)):
        x = ((x ^ value) * 1099511628211) & ((1 << 64) - 1)
    return x


def hypothetical_hands(players, seat, own_hand, rng):
    """Uniform physical-card allocation conditional on just own hand.

    This is precisely the deal() distribution given this seat's dealt
    multiset, not a posterior conditioned on unobserved opponents.
    No public transcript exists because the decision is in round one.
    """
    if players not in (4, 5, 6) or not 0 <= seat < players:
        raise ValueError("STANDARD player count and seat required")
    if len(own_hand) != 30 // players + int(seat < 30 % players):
        raise ValueError("wrong initial hand size")
    pool = [v for v in range(1, 11) for _ in range(3)]
    for value in own_hand:
        pool.remove(value)
    rng.shuffle(pool)
    result = [None] * players
    result[seat] = list(own_hand)
    offset = 0
    for other in range(players):
        if other == seat:
            continue
        size = 30 // players + int(other < 30 % players)
        result[other] = pool[offset:offset + size]
        offset += size
    assert offset == len(pool)
    return result


@dataclass(frozen=True)
class ForcedOpening:
    base: object
    seat: int
    card: int

    def __call__(self, hand, target, history, player, rng):
        if not history and player == self.seat:
            if self.card not in hand:
                raise AssertionError("illegal hypothetical opening")
            return self.card
        return self.base(hand, target, history, player, rng)


class PrivateOpeningRollout:
    def __init__(self, players, samples=96, penalty=1.0, seat=0):
        if players not in (4, 5, 6) or samples < 1 or penalty < 0:
            raise ValueError("invalid STANDARD rollout parameters")
        if not 0 <= seat < players:
            raise ValueError("invalid specialist seat")
        self.players = players
        self.samples = samples
        self.penalty = penalty
        self.seat = seat
        self.base = fixed_base(players)
        self.cache = {}
        self.diagnostics = {}

    def score_hand(self, hand):
        own = tuple(sorted(hand))
        old = self.base(own, 1, (), self.seat, Random(0))
        candidates = tuple(sorted(set(own)))
        rng = Random(private_seed(self.players, self.seat, own))
        other = {v: ForcedOpening(self.base, self.seat, v)
                 for v in candidates if v != old}
        rescues = Counter()
        regressions = Counter()
        for _ in range(self.samples):
            hypothesis = hypothetical_hands(self.players, self.seat, own, rng)
            ordinary = play(hypothesis, self.base, cards_per_turn=1)
            for action, policy in other.items():
                alternative = play(hypothesis, policy, cards_per_turn=1)
                rescues[action] += bool(alternative and not ordinary)
                regressions[action] += bool(ordinary and not alternative)
        action = old
        best_lower = 0.0
        for candidate in candidates:
            if candidate == old:
                continue
            discordants = rescues[candidate] + regressions[candidate]
            lower = (rescues[candidate] - regressions[candidate]
                     - self.penalty * sqrt(discordants))
            if lower > best_lower:
                action = candidate
                best_lower = lower
        self.diagnostics[own] = (
            old, action, best_lower,
            dict(rescues), dict(regressions))
        return action

    def __call__(self, hand, target, history, player, rng):
        if history or player != self.seat:
            return self.base(hand, target, history, player, rng)
        own = tuple(sorted(hand))
        if own not in self.cache:
            self.cache[own] = self.score_hand(own)
        return self.cache[own]


def paired(new, old):
    if len(new) != len(old) or len(new) < 2:
        raise ValueError("paired observations required")
    n = len(new)
    rescue = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regression = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    difference = (rescue - regression) / n
    variance = ((rescue + regression) / n - difference ** 2) * n / (n - 1)
    return (rescue, regression, 100 * difference,
            196 * sqrt(max(0, variance) / n))


def cohort(players, start, count, samples=96, penalty=1.0, audit=10):
    baseline = fixed_base(players)
    challenger = PrivateOpeningRollout(players, samples, penalty)
    old, new = bytearray(), bytearray()
    first_rescue = first_regression = None
    for k in range(count):
        seed = start + k
        hands = deal(players, Random(seed))
        if k < audit:
            a, h0 = play(hands, baseline, trace=True, cards_per_turn=1)
            b, h1 = play(hands, challenger, trace=True, cards_per_turn=1)
            assert (independent_replay(hands, h0) > 10) == a
            assert (independent_replay(hands, h1) > 10) == b
            for history in (h0, h1):
                assert all(len(moves) == sum(len(hand) > r for hand in hands)
                           for r, (_, moves, _) in enumerate(history))
        else:
            a = play(hands, baseline, cards_per_turn=1)
            b = play(hands, challenger, cards_per_turn=1)
        old.append(a)
        new.append(b)
        if b and not a and first_rescue is None:
            first_rescue = seed
        if a and not b and first_regression is None:
            first_regression = seed
    r, l, delta, half = paired(new, old)
    changes = sum(1 for old_action, action, *_ in
                  challenger.diagnostics.values() if old_action != action)
    print("PRIVATE_OPENING", players, start, count, "samples", samples,
          "penalty", penalty, "base_wins", sum(old), "new_wins", sum(new),
          "rescue", r, "regress", l, "paired_gain_pp", round(delta, 5),
          "paired_95_half_pp", round(half, 5),
          "first_rescue", first_rescue, "first_regression",
          first_regression, "private_hands", len(challenger.cache),
          "changed_hands", changes, flush=True)
    return old, new


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("players", type=int, choices=(4, 5, 6))
    ap.add_argument("start", type=int)
    ap.add_argument("count", type=int)
    ap.add_argument("--samples", type=int, default=96)
    ap.add_argument("--penalty", type=float, default=1.0)
    args = ap.parse_args()
    cohort(args.players, args.start, args.count, args.samples, args.penalty)
