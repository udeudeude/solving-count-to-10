"""H128: FOUR STANDARD exact original-deal public-team late coordination.

Six publicly attributable rounds leave hand sizes (2,2,1,1). All seats
independently calculate the same contingent seat-0/seat-1 policy from PUBLIC
history. A live decision indexes the table by only that seat's PRIVATE pair.
Opponent actual cards are never an input to the policy.

The prior weights initial 8/8/7/7 hands, rather than fictitiously dealing the
six remaining cards. Residual weighting is an intentionally wrong ablation.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial, prod
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from standard_champions import pre_h110_four
from anonymous_terminal_standard import AnonymousTerminal


def frozen_h110_four():
    """Immutable H110 reference even if the live FOUR champion is promoted."""
    return AnonymousTerminal(4, pre_h110_four(), "all", 0, True)


def advance(target, values):
    counts = Counter(values)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def compatible(prefix, seat, residual, reference):
    """Reconstruct each actual initial private multiset, not a redealt pair."""
    plays = tuple(dict(moves)[seat] for _t, moves, _a in prefix)
    for i, (before, _moves, _after) in enumerate(prefix):
        hand = tuple(sorted(residual + plays[i:]))
        if reference(hand, before, prefix[:i], seat, Random(0)) != plays[i]:
            return False
    return True


def subtract(left, hand):
    remaining = list(left)
    for v in hand:
        remaining[v - 1] -= 1
        if remaining[v - 1] < 0:
            return None
    return tuple(remaining)


def weight_of_world(prefix, hands, remaining, weighting):
    if weighting == "residual":
        denom = prod(factorial(Counter(h)[v]) for h in hands
                     for v in range(1, 11))
        numer = prod(factorial(n) for n in remaining)
    elif weighting == "initial":
        earlier = [Counter(dict(moves)[seat]
                           for _t, moves, _a in prefix) for seat in range(4)]
        denom = prod(factorial(earlier[seat][v] + Counter(hands[seat])[v])
                     for seat in range(4) for v in range(1, 11))
        numer = 6 ** 10
    else:
        raise ValueError("weighting must be initial or residual")
    assert numer % denom == 0, (numer, denom, weighting)
    return numer // denom


def winner(target, h0, h1, h2, h3, action0, action1):
    """FOUR terminal outcome after round seven; both long-seat leftovers UNUSED.

    The pre-correction payoff improperly credited an eighth, two-seat round.
    This function is shared by multiple four-player posterior optimizers.
    """
    return int(advance(target, (action0, action1, h2[0], h3[0])) > 10)


@lru_cache(maxsize=512)
def plan(prefix, passes=2, weighting="initial"):
    """Return (seat prescription tables, (old,new,mass,worlds,changes)).

    For original-deal mass, the first two fields are the EXACT conditional
    success weights for the prior champion and the resulting common plan.
    A positive public-prefix gain proves strict population-expectation gain
    whenever the prefix occurs with nonzero probability.
    """
    prefix = tuple(prefix)
    if len(prefix) != 6 or passes not in (1, 2, 3):
        raise ValueError("FOUR requires six-round prefix and 1..3 passes")
    if weighting not in ("initial", "residual"):
        raise ValueError("unrecognized weighting")
    for _t, moves, _a in prefix:
        if tuple(seat for seat, _v in moves) != (0, 1, 2, 3):
            raise ValueError("FOUR public actions must be attributable")
    history_counts = Counter(v for _t, moves, _a in prefix for _p, v in moves)
    remaining = tuple(3 - history_counts[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 6:
        raise ValueError("not a legal SIX-card residual pool")
    reference = frozen_h110_four()
    pairs = tuple(h for h in combinations_with_replacement(range(1, 11), 2)
                  if subtract(remaining, h) is not None)
    singles = tuple((v,) for v in range(1, 11) if remaining[v - 1])
    allowed = tuple(tuple(h for h in (pairs if seat < 2 else singles)
                          if compatible(prefix, seat, h, reference))
                    for seat in range(4))
    if any(not x for x in allowed):
        raise AssertionError("no private compatible hands under reference")
    worlds = []
    for h0 in allowed[0]:
        left0 = subtract(remaining, h0)
        for h1 in allowed[1]:
            left1 = subtract(left0, h1)
            if left1 is None:
                continue
            for h2 in allowed[2]:
                left2 = subtract(left1, h2)
                if left2 is None:
                    continue
                for h3 in allowed[3]:
                    left3 = subtract(left2, h3)
                    if left3 is None or any(left3):
                        continue
                    hands = (h0, h1, h2, h3)
                    wt = weight_of_world(prefix, hands, remaining, weighting)
                    pay = tuple(winner(prefix[-1][2], *hands, a, b)
                                for a in h0 for b in h1)
                    assert len(pay) == 4 and wt > 0
                    worlds.append((h0, h1, wt, pay))
    if not worlds:
        raise AssertionError("public prefix incompatible with original deal")
    handtypes = {seat: sorted({world[seat] for world in worlds})
                 for seat in (0, 1)}
    actions = {seat: {hand: hand.index(
        reference(hand, prefix[-1][2], prefix, seat, Random(0)))
        for hand in handtypes[seat]} for seat in (0, 1)}
    def score():
        return sum(wt * payoff[2 * actions[0][h0] + actions[1][h1]]
                   for h0, h1, wt, payoff in worlds)
    old = score()
    by_hand = {seat: defaultdict(list) for seat in (0, 1)}
    for h0, h1, wt, payoff in worlds:
        by_hand[0][h0].append((h0, h1, wt, payoff))
        by_hand[1][h1].append((h0, h1, wt, payoff))
    changes = 0
    for _ in range(passes):
        for seat in (0, 1):
            for hand in handtypes[seat]:
                if hand[0] == hand[1]:
                    continue
                scores = [0, 0]
                for h0, h1, wt, payoff in by_hand[seat][hand]:
                    other = actions[1-seat][h1 if seat == 0 else h0]
                    if seat == 0:
                        scores[0] += wt * payoff[other]
                        scores[1] += wt * payoff[2 + other]
                    else:
                        scores[0] += wt * payoff[2 * other]
                        scores[1] += wt * payoff[2 * other + 1]
                current = actions[seat][hand]
                proposed = int(scores[1] > scores[0])
                if scores[0] != scores[1] and proposed != current:
                    actions[seat][hand] = proposed
                    changes += 1
    new = score()
    assert new >= old, (old, new)
    mass = sum(wt for _h0, _h1, wt, _pay in worlds)
    assert 0 <= old <= new <= mass
    return ({seat: {hand: hand[i] for hand, i in actions[seat].items()}
             for seat in (0, 1)},
            (old, new, mass, len(worlds), changes))


@dataclass(frozen=True)
class CorrectedFourTeam:
    passes: int = 2
    weighting: str = "initial"

    def __post_init__(self):
        if self.passes not in (1, 2, 3) or self.weighting not in ("initial", "residual"):
            raise ValueError("unsupported FOUR experimental configuration")

    def __call__(self, hand, target, history, player, rng):
        baseline = frozen_h110_four()
        old = baseline(hand, target, history, player, rng)
        if len(history) != 6 or player not in (0, 1) or len(hand) != 2:
            return old
        prescription, _stats = plan(tuple(history), self.passes, self.weighting)
        return prescription[player].get(tuple(sorted(hand)), old)


def cohort(start, n, audit=20):
    """New DEVELOPMENT seeds only. No claim of independent confirmation."""
    arms = {"champion": frozen_h110_four(),
            "true_one_pass": CorrectedFourTeam(1),
            "true_two_pass": CorrectedFourTeam(2),
            "residual_two_pass": CorrectedFourTeam(2, "residual")}
    outcomes = {name: bytearray(n) for name in arms}
    first = {}
    prefixes = set()
    expectation = [0.0, 0.0]
    changed = Counter()
    for i in range(n):
        seed = start + i
        physical = deal(4, Random(seed))
        traces = {}
        for name, policy in arms.items():
            won, trace = play(physical, policy, Random(seed + 10_000_000),
                              trace=True, cards_per_turn=1)
            outcomes[name][i], traces[name] = won, trace
            if i < audit:
                assert (independent_replay(physical, trace) > 10) == won
                for r, (_before, moves, _after) in enumerate(trace):
                    assert tuple(seat for seat, _v in moves) == (
                        (0, 1, 2, 3) if r < 7 else (0, 1))
        old = traces["champion"]
        if len(old) > 6:
            prefix = old[:6]
            _, stats1 = plan(prefix, 1)
            _, stats2 = plan(prefix, 2)
            expectation[0] += (stats1[1] - stats1[0]) / stats1[2]
            expectation[1] += (stats2[1] - stats2[0]) / stats2[2]
            prefixes.add(prefix)
        for name in arms:
            if name == "champion":
                continue
            assert traces[name][:6] == old[:6], (seed, name)
            if traces[name] != old:
                changed[name] += 1
                first.setdefault((name, "changed"), seed)
            if outcomes[name][i] and not outcomes["champion"][i]:
                first.setdefault((name, "rescue"), seed)
            if outcomes["champion"][i] and not outcomes[name][i]:
                first.setdefault((name, "regression"), seed)
    print("H128_FOUR", start, n, "wins", {k: sum(v) for k, v in outcomes.items()},
          "changed", dict(changed), "first_witnesses", {str(k):v for k,v in first.items()},
          "distinct_public_prefixes", len(prefixes),
          "true_expected_gain_pp", [round(100*x/n, 6) for x in expectation],
          flush=True)
    for name in arms:
        if name != "champion":
            print("H128_PAIRED", start, n, name,
                  paired(outcomes[name], outcomes["champion"]), flush=True)
    return outcomes


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=20)
    args = parser.parse_args()
    cohort(args.start, args.count, args.audit)
