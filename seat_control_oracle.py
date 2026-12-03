"""Exact per-deal *unplayable* seat-control oracle for STANDARD 4/5/6 players.

After freezing the incumbent opening (six rounds for FOUR, four for FIVE,
three for SIX), every active player must play one card. Let the first k seats
in a PUBLIC, PREDETERMINED nomination order choose optimally using complete
hidden hands, while all others must follow the opening baseline. Last-round
plays are compulsory. The curve k -> feasibility isolates how much physical
control is needed, *not* what a lawful decentralized team can achieve.

FOUR: the two seats with eight initial cards, publicly known seats (0,1),
are the only seventh-round seats with any freedom. FIVE: first 4 target-
rotating seats are exactly the incumbent FourthFive specialists.
SIX: first 3 target-rotating seats are exactly the incumbent ThirdSix
specialists. These nested oracle ceilings pointwise bound their respective
legal incumbents with the SAME opening, but they are not playable policies.

This enumerates all 2^6 or fewer distinct next-round action profiles.
A minimum sufficient nomination prefix can be calculated by the highest
index of a player deviating from the baseline, plus one. Every alternate
profile is independently replayable against the actual dealt cards.
"""
from collections import Counter
from itertools import product
from math import sqrt
from random import Random

from game import deal, play
from evolved_codebook import BookSix
from five_exact import five_champion
from plurality_rescue import PluralityRescue
from final_round_reservation import independent_replay

OPENING_ROUNDS = {4: 6, 5: 4, 6: 3}
SPECIALISTS = {4: 2, 5: 4, 6: 3}
SEEDS = {4: (91000000, 91100000),
         5: (91200000, 91300000),
         6: (91400000, 91500000)}


def opening_policy(players):
    return {4: PluralityRescue, 5: five_champion,
            6: BookSix}[players]()


def advance(target, values):
    counts = Counter(values)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def two_round_win(target, remaining, chosen):
    """Score exactly one compulsory card now, and every survivor next round."""
    assert len(remaining) == len(chosen)
    nxt = advance(target, chosen)
    if nxt > 10:
        return True
    final = []
    for hand, value in zip(remaining, chosen):
        rest = list(hand)
        rest.remove(value)
        final.extend(rest)
    assert all(len(h) <= 2 for h in remaining)
    return advance(nxt, final) > 10


def remaining_after_opening(hands, history, count):
    left = [list(hand) for hand in hands]
    for _, moves, _ in history[:count]:
        for p, v in moves:
            left[p].remove(v)
    return tuple(tuple(hand) for hand in left)


def nomination(players, target):
    if players == 4:
        return (0, 1)   # Seats with 8 rather than 7 initial cards.
    return tuple((target - 1 + i) % players for i in range(players))


def minimum_control(hands, policy, prefix, players):
    """Minimum nomination-prefix length allowing an omniscient rescue.

    Output k_max+1 if even full omniscient control cannot win. A suffix
    never obtains extra freedom. No private hand is consulted by 'policy'
    beyond the ordinary own-hand callback. Full hands are inspected ONLY
    by this external diagnostic, never by a playable agent.
    """
    rounds = OPENING_ROUNDS[players]
    if len(prefix) != rounds:
        raise ValueError("complete frozen opening required")
    target = prefix[-1][2]
    left = remaining_after_opening(hands, prefix, rounds)
    if not all(1 <= len(hand) <= 2 for hand in left):
        raise AssertionError(("unexpected penultimate hands", players, left))
    order = nomination(players, target)
    assert len(order) == len(set(order))
    rank = {p: i for i, p in enumerate(order)}
    base = tuple(policy(hand, target, tuple(prefix), p, Random(0))
                 for p, hand in enumerate(left))
    assert all(v in hand for v, hand in zip(base, left))
    options = [(base[p],) + tuple(v for v in sorted(set(hand)) if v != base[p])
               for p, hand in enumerate(left)]
    best = len(order) + 1
    for chosen in product(*options):
        mask = 0
        for p, action in enumerate(chosen):
            if action != base[p]:
                if p not in rank:
                    raise AssertionError("unlisted seat had a discretionary move")
                mask |= 1 << rank[p]
        if mask.bit_length() >= best:
            continue
        if two_round_win(target, left, chosen):
            best = mask.bit_length()
            if best == 0:
                break
    return best


def evaluate_deal(players, hands, check_replay=False):
    baseline = opening_policy(players)
    won, history = play(hands, baseline, trace=True, cards_per_turn=1)
    if check_replay:
        assert (independent_replay(hands, history) > 10) == won
    rounds = OPENING_ROUNDS[players]
    if won and len(history) <= rounds:
        return 0
    assert len(history) > rounds
    min_k = minimum_control(hands, baseline, history[:rounds], players)
    assert (min_k == 0) == bool(won), ("baseline parity failure", players)
    return min_k


def cohort(players, start, n=10000, audit=20):
    assert players in (4, 5, 6) and n > 1
    bins = Counter()
    witnesses = {}
    for k in range(n):
        seed = start+k
        hands = deal(players, Random(seed))
        requirement = evaluate_deal(players, hands, check_replay=(k < audit))
        bins[requirement] += 1
        witnesses.setdefault(requirement, seed)
    width = len(nomination(players, 1))
    percentages = {}
    for k in range(width + 1):
        count = sum(bins[i] for i in range(k+1))
        percentages[k] = count
        prop = count/n
        half_pp = 196 * sqrt(prop*(1-prop)/n)
        print("SEAT_CONTROL",players,"start",start,"N",n,
              "omniscient_seats",k,"wins",count,
              "rate_pct",round(100*prop,4),
              "95_half_pp",round(half_pp,4),flush=True)
    print("SEAT_CONTROL_BINS",players,start,dict(sorted(bins.items())),
          "first_seed_for_each_bin",dict(sorted(witnesses.items())),
          "specialist_k",SPECIALISTS[players],
          "specialist_ceiling",percentages[SPECIALISTS[players]],
          "full_ceiling",percentages[width],flush=True)
    return bins


if __name__ == "__main__":
    import sys
    players = int(sys.argv[1]) if len(sys.argv)>1 else 6
    start = int(sys.argv[2]) if len(sys.argv)>2 else SEEDS[players][0]
    n = int(sys.argv[3]) if len(sys.argv)>3 else 200
    if players not in SEEDS or start not in SEEDS[players] and start != 91600000:
        raise SystemExit("use preregistered cohort seed")
    cohort(players, start, n)
