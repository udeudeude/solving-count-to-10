"""Exact third-seat best response to the established six-player two-seat joint plan.

Only the nominated third player's own two remaining cards, previously
attributable public plays, and the deterministic, preagreed BookSix opening
enter this fourth-round decision. Hypothetical opponents' cards are enumerated
from public evidence, never inspected. The original two seats retain their
common-public contingent plan. All players must still play one card.

For each fixed public history and third-seat private pair, maximizing this
weighted exact posterior payoff weakly dominates retaining the JointSix
action in CONDITIONAL EXPECTATION, not on every individual deal. This is
not a globally optimized three-seat joint policy.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from exact_belief import ExactPublicPosterior
from exact_expectation import win_from_fourth
from evolved_codebook import BookSix
from game import deal, play
from joint_six import JointSix, nominated_seats, public_team_plan
from multi_exact_six import paired


def third_seat(target):
    """Publicly fixed successor of the two joint planners."""
    first, second = nominated_seats(target)
    assert second == (first + 1) % 6
    return (second + 1) % 6


def third_scores(hand, target, history, player, coordinated=True, plan_builder=public_team_plan):
    """Exact (wins for hand[0], wins for hand[1], posterior mass).

    Prior first-three-round decisions are conditioned on BookSix. The fourth
    moves of two designated opponents use their contingent JointSix maps
    when coordinated=True, otherwise every opponent uses BookSix. Physical
    card-copy allocations are weighted by multivariate hypergeometric counts.

    coordinated=False is an intentionally independent parity control against
    exact_expectation.exact_action_scores, not a playable challenger.
    """
    if (len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]
            or player != third_seat(target)):
        raise ValueError("requires flexible publicly nominated fourth-round seat")
    base = BookSix()
    posterior = ExactPublicPosterior(base, hand, history, player)
    played = Counter(v for _, moves, _ in history for _, v in moves)
    residual = tuple(3 - played[v] for v in range(1, 11))
    if any(residual[v - 1] == 0 for v in range(target, 11)):
        return 0, 0, posterior.total

    team = {}
    if coordinated:
        nominated, team, diagnostics = plan_builder(history)
        assert set(nominated) == set(team)
        assert player not in team
        assert diagnostics[3] > 0

    # Enumerate the same posterior as ExactPublicPosterior, but evaluate
    # both third-seat choices under the two OTHER seats' FIXED team maps.
    options = []
    for p, hands in zip(posterior.others, posterior.options):
        candidate = []
        for a, b in hands:
            pair = (a, b)
            action = team.get(p, {}).get(
                pair, base(pair, target, history, p, Random(0)))
            if action not in pair:
                raise AssertionError(("illegal imaginary fourth action", p, pair))
            candidate.append((a-1, b-1, action-1))
        options.append(tuple(candidate))

    @lru_cache(maxsize=None)
    def visit(i, left, reveals):
        if i == len(options):
            if any(left):
                return 0, 0, 0
            score = []
            for card in hand:
                fourth = list(reveals)
                fourth[card-1] += 1
                score.append(int(win_from_fourth(
                    target, tuple(fourth), residual)))
            return score[0], score[1], 1

        score0 = score1 = total = 0
        for a, b, move in options[i]:
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            weight = comb(left[a], 2) if a == b else left[a] * left[b]
            after = list(left)
            after[a] -= 1
            after[b] -= 1
            fourth = list(reveals)
            fourth[move] += 1
            x, y, n = visit(i+1, tuple(after), tuple(fourth))
            score0 += weight*x
            score1 += weight*y
            total += weight*n
        return score0, score1, total

    results = visit(0, posterior.counts, (0,)*10)
    if results[2] != posterior.total:
        raise AssertionError(("posterior count disagrees with independent DP",
                              results[2], posterior.total))
    return results


@dataclass(frozen=True)
class ThirdSix:
    base: object = BookSix()

    def __post_init__(self):
        if self.base != BookSix():
            raise ValueError("posterior presupposes BookSix first-three-round policy")

    def __call__(self, hand, target, history, player, rng):
        old = JointSix(self.base)(hand, target, history, player, rng)
        if (len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]
                or player != third_seat(target)):
            return old
        played = Counter(v for _, moves, _ in history for _, v in moves)
        if any(played[v] == 3 for v in range(target, 11)):
            return old
        s0, s1, norm = third_scores(hand, target, history, player)
        if norm <= 0:
            raise AssertionError("posterior has no physical allocations")
        if hand[0] == old and s1 > s0:
            return hand[1]
        if hand[1] == old and s0 > s1:
            return hand[0]
        return old


def cohort(start, n, audit=0):
    from final_round_reservation import independent_replay
    policies = {"joint_two": JointSix(), "third": ThirdSix()}
    out = {name: bytearray(n) for name in policies}
    for k in range(n):
        seed = start+k
        hands = deal(6, Random(seed))
        for name, policy in policies.items():
            if k < audit:
                won, trace = play(hands, policy, Random(seed+10000000),
                                  cards_per_turn=1, trace=True)
                assert (independent_replay(hands, trace) > 10) == won
            else:
                won = play(hands, policy, Random(seed+10000000),
                           cards_per_turn=1)
            out[name][k] = won
    return out


def report(start, outcome):
    before, after = outcome["joint_two"], outcome["third"]
    rescue, regress, gain, half = paired(after, before)
    regression = next((start+i for i,(a,b) in enumerate(zip(after,before))
                       if b and not a), None)
    rescued = next((start+i for i,(a,b) in enumerate(zip(after,before))
                    if a and not b), None)
    print("SIX_THIRD", start, "N", len(before),
          "joint_two", sum(before), "third", sum(after),
          "rescued", rescue, "regressions", regress,
          "paired_gain_pp", round(gain,5),
          "paired_95_half_pp", round(half,5),
          "regression_seed", regression, "rescue_seed", rescued, flush=True)


if __name__ == "__main__":
    import sys
    start = int(sys.argv[1]) if len(sys.argv)>1 else 87000000
    size = int(sys.argv[2]) if len(sys.argv)>2 else 100
    report(start, cohort(start, size, audit=min(size,30)))
