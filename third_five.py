"""Third-seat Bayesian best response to the existing five-player two-seat plan.

Legal information: own two-card hand, attributable public reveals, round, target,
and prearranged base policy. Imagined opponent hands are POSTERIOR HYPOTHESES,
not actual private data. The first four rounds remain the base policy.

The two established designated seats keep their complete common-public
contingent policy. A THIRD seat (target seat + 2 mod 5) chooses its round-five
card to maximize exact conditional expected team success given that fixed plan.
A pointwise conditional-expectation dominance theorem follows immediately:
the third seat could always retain its old action; we select an alternative
only when its exactly weighted posterior expectation is strictly greater.
This theorem does NOT assert pointwise deal dominance or global optimality.

All physical-copy weights and compulsory last-round reveals are accounted for.
"""
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from five_exact import five_champion
from joint_five import JointFive, designated_seats, public_team_plan


def third_seat(target, mode="target"):
    first, second = designated_seats(target, mode)
    return next(p for p in range(5)
                if p == (second + 1) % 5 and p not in (first, second))


def third_scores(base, hand, target, history, player, use_pair=True):
    """Return (weighted wins for hand[0], hand[1], posterior weight).

    When use_pair=False, this is an independently structured calculation of
    the single-seat exact posterior in five_exact.five_scores. The equality
    is tested on actual traces as a skeptical cross-check.
    """
    if len(history) != 4 or len(hand) != 2 or hand[0] == hand[1]:
        raise ValueError("requires final-two-round two-distinct-card state")
    if player != third_seat(target):
        raise ValueError("player is not the predesignated third seat")
    played = Counter(v for _, moves, _ in history for _, v in moves)
    residual = tuple(3 - played[v] for v in range(1, 11))
    own = Counter(hand)
    pool = tuple(residual[i] - own[i + 1] for i in range(10))
    if min(pool) < 0 or sum(pool) != 8:
        raise ValueError("invalid third-seat private/public observation")

    pair_maps = {}
    if use_pair:
        seats, pair_maps, _ = public_team_plan(history, "target")
        if not pair_maps:
            # An already exhausted required number makes success impossible.
            return (0, 0, 1)
        assert player not in seats

    options = []
    for p in range(5):
        if p == player:
            continue
        opts = []
        for pair in candidate_pairs(
            [v for v in range(1, 11) for _ in range(pool[v - 1])]
        ):
            if not prior_play_compatible(base, pair, history, p):
                continue
            if p in pair_maps:
                action = pair_maps[p].get(pair, base(pair, target, history,
                                                    p, Random(0)))
            else:
                action = base(pair, target, history, p, Random(0))
            if action not in pair:
                raise AssertionError("hypothetical opponent plays absent card")
            opts.append((pair[0] - 1, pair[1] - 1, action - 1))
        if not opts:
            raise AssertionError(("no compatible posterior hands", p))
        options.append(opts)

    weights = [0, 0]
    total = 0

    def visit(i, left, fourth, weight):
        nonlocal total
        if i == 4:
            assert not any(left)
            total += weight
            for j, card in enumerate(hand):
                next_fourth = list(fourth)
                next_fourth[card - 1] += 1
                weights[j] += weight * int(win_from_fourth(
                    target, tuple(next_fourth), residual))
            return
        for a, b, action in options[i]:
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            ways = comb(left[a], 2) if a == b else left[a] * left[b]
            remaining = list(left)
            remaining[a] -= 1
            remaining[b] -= 1
            next_fourth = list(fourth)
            next_fourth[action] += 1
            visit(i + 1, tuple(remaining), tuple(next_fourth), weight * ways)

    visit(0, pool, (0,) * 10, 1)
    if not 0 < total <= 2520:
        raise AssertionError(("posterior normalization", total))
    return weights[0], weights[1], total


@dataclass(frozen=True)
class ThirdFive:
    base: object
    mode: str = "target"

    def __call__(self, hand, target, history, player, rng):
        previous = JointFive(self.base, self.mode)(
            hand, target, history, player, rng)
        if (len(history) != 4 or len(hand) != 2
                or hand[0] == hand[1] or player != third_seat(target,self.mode)):
            return previous
        if any(sum(v == number for _, moves, _ in history
                   for _, v in moves) == 3 for number in range(target, 11)):
            return previous
        w0, w1, _ = third_scores(self.base, hand, target, history, player)
        return hand[1] if hand[0] == previous and w1 > w0 else (
            hand[0] if hand[1] == previous and w0 > w1 else previous)


def cohort(start, count, audit=0):
    """Paired whole-deal comparisons with game engine and independent replay."""
    from game import deal, play
    from final_round_reservation import independent_replay
    base = five_champion()
    policies = {"pair": JointFive(base), "third": ThirdFive(base)}
    results = {key: bytearray(count) for key in policies}
    for k in range(count):
        seed = start + k
        hands = deal(5, Random(seed))
        for key, policy in policies.items():
            if k < audit:
                won, history = play(hands, policy, trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == won
            else:
                won = play(hands, policy, cards_per_turn=1)
            results[key][k] = won
    return results


def report(start, results):
    from search_multiplayer_protocols import paired
    first = results["pair"]
    new = results["third"]
    rescue, lost, delta, half = paired(new, first)
    seeds = [start+i for i, (a,b) in enumerate(zip(new,first)) if b and not a]
    print("FIVE_THIRD",start,"N",len(first),"pair",sum(first),
          "third",sum(new),"difference_pp",round(100*delta,4),
          "paired_95_half_pp",round(100*half,4),
          "rescued",rescue,"regressions",lost,
          "first_regression",next(iter(seeds),None),flush=True)


def run(smoke=False):
    starts = (67800000, 67900000) if smoke else (68000000, 69000000)
    count = 70 if smoke else 10000
    for start in starts:
        report(start, cohort(start,count,audit=min(count,30)))


if __name__ == "__main__":
    import sys
    run("--smoke" in sys.argv)
