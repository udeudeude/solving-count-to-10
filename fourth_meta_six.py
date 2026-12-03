"""Lawful Bayesian fourth-seat best response to a six-player public team selector.

For the first three STANDARD rounds, everyone follows BookSix. In round four
the entire table of the selected three specialists is PUBLIC and fixed. A
fourth player, nominated from public history alone, can improve its own
conditional team success by maximizing expected win under the EXACT physical
posterior of hypothetical opponent pairs. It only reads its own pair and
public, attributable plays. No messages or private hand access are permitted.

This is a one-step best response; it does not assert global four-seat
optimality or improvement on every physical deal. The selected prior plan
and the deterministic fourth nomination are unchanged by the private pair.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb, sqrt
from random import Random
import sys

from exact_belief import ExactPublicPosterior
from exact_expectation import win_from_fourth
from evolved_codebook import BookSix
from game import deal, play
from public_meta_team_six import BestPublicNominationSix, best_public_nomination
from third_six import ThirdSix
from dynamic_role_team_six import paired
from final_round_reservation import independent_replay


def fourth_public_seat(history):
    """Deterministic public fourth responder after the best three-seat team.

    In the target-rotated cycle, take the first player not already designated.
    This nomination is defined BEFORE looking at the responder's actual cards.
    """
    if len(history) != 3:
        raise ValueError("six-player fourth seat requires three public rounds")
    _, seats, _, _ = best_public_nomination(history)
    first = (history[-1][2]-1) % 6
    candidate = next((first+i) % 6 for i in range(6)
                     if (first+i) % 6 not in seats)
    assert candidate not in seats and len(set(seats)) == 3
    return candidate


def fourth_meta_scores(hand, target, history, player, coordinated=True,
                       nominated_seat=None):
    """Exact conditional wins for each own choice; optional PUBLIC nomination.

    nominated_seat=None preserves the previously frozen FourthMetaSix policy.
    Explicit nominations must be publicly chosen and outside the selected trio.
    The hypothetical solver never receives the actual opponent hands.
    """
    hand = tuple(sorted(hand))
    expected = (fourth_public_seat(history) if nominated_seat is None
                and len(history) == 3 else nominated_seat)
    if (len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]
            or player != expected):
        raise ValueError("expected nominated fourth seat with two distinct cards")
    base = BookSix()
    post = ExactPublicPosterior(base, hand, history, player)
    played = Counter(v for _, moves, _ in history for _, v in moves)
    residual = tuple(3-played[v] for v in range(1, 11))
    team = {}
    if coordinated:
        _, seats, team, diagnostics = best_public_nomination(history)
        if player in seats:
            raise AssertionError("fourth seat overlaps three-seat team")
    options = []
    for p, pairs in zip(post.others, post.options):
        possible = []
        for pair in pairs:
            if p in team:
                action = team[p].get(pair)
                # Locally compatible private pairs may not extend to ANY
                # complete physical allocation: exclude such zero-mass types.
                if action is None:
                    continue
            else:
                action = base(pair, target, history, p, Random(0))
            if action not in pair:
                raise AssertionError(("imaginary opponent chose absent card", p, pair))
            possible.append((pair[0]-1, pair[1]-1, action-1))
        if not possible:
            raise AssertionError(("zero candidate pair types", p))
        options.append(tuple(possible))

    @lru_cache(maxsize=None)
    def visit(i, left, moves):
        if i == len(options):
            if any(left):
                return 0, 0, 0
            scores = []
            for number in hand:
                reveal = list(moves)
                reveal[number-1] += 1
                scores.append(int(win_from_fourth(
                    target, tuple(reveal), residual)))
            return scores[0], scores[1], 1

        a = b = mass = 0
        for x, y, chosen in options[i]:
            if left[x] < (2 if x == y else 1) or left[y] < 1:
                continue
            ways = comb(left[x], 2) if x == y else left[x] * left[y]
            after = list(left)
            after[x] -= 1
            after[y] -= 1
            revealed = list(moves)
            revealed[chosen] += 1
            v0, v1, n = visit(i+1, tuple(after), tuple(revealed))
            a += ways*v0
            b += ways*v1
            mass += ways*n
        return a, b, mass

    result = visit(0, post.counts, (0,)*10)
    if result[2] != post.total or result[2] <= 0:
        raise AssertionError(("physical posterior normalization", result, post.total))
    return result


@dataclass(frozen=True)
class FourthMetaSix:
    base: object = BookSix()

    def __post_init__(self):
        if self.base != BookSix():
            raise ValueError("fourth posterior assumes the exact BookSix opening")

    def __call__(self, hand, target, history, player, rng):
        old = BestPublicNominationSix()(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if player != fourth_public_seat(history):
            return old
        played = Counter(v for _, moves, _ in history for _, v in moves)
        if any(played[v] == 3 for v in range(target, 11)):
            return old  # All cards still needed for victory include one exhausted value.
        a, b, mass = fourth_meta_scores(hand, target, history, player)
        pair = tuple(sorted(hand))
        best = pair[0] if a > b else pair[1] if b > a else old
        return best if (a if best == pair[0] else b) > (
            a if old == pair[0] else b) else old


def cohort(start, n, audit=12):
    policies = {"third": ThirdSix(),
                "public_meta": BestPublicNominationSix(),
                "fourth_meta": FourthMetaSix()}
    outcome = {name: bytearray(n) for name in policies}
    first = {}
    for i in range(n):
        seed = start+i
        hands = deal(6, Random(seed))
        opening = None
        for name, policy in policies.items():
            if i < audit:
                won, hist = play(hands, policy, Random(seed+10_000_000),
                                 trace=True, cards_per_turn=1)
                assert (independent_replay(hands, hist) > 10) == won
                assert all(len(plays) == 6 for _, plays, _ in hist)
                if opening is None:
                    opening = hist[:3]
                else:
                    assert hist[:3] == opening
            else:
                won = play(hands, policy, Random(seed+10_000_000),
                           cards_per_turn=1)
            outcome[name][i] = won
        for name in ("public_meta", "fourth_meta"):
            for baseline in ("third", "public_meta"):
                if outcome[name][i] != outcome[baseline][i]:
                    first.setdefault((name, baseline, bool(outcome[name][i])), seed)
    for name in ("public_meta", "fourth_meta"):
        for baseline in ("third", "public_meta"):
            r, loss, delta, half = paired(outcome[name], outcome[baseline])
            print("FOURTH_META_SIX", start, n,
                  "candidate", name, "baseline", baseline,
                  "wins", sum(outcome[name]),
                  "baseline_wins", sum(outcome[baseline]),
                  "rescues", r, "regressions", loss,
                  "difference_pp", round(delta, 6),
                  "95half_pp", round(half, 6),
                  "rescue_seed", first.get((name, baseline, True)),
                  "regression_seed", first.get((name, baseline, False)),
                  flush=True)
    return outcome


if __name__ == "__main__":
    cohort(int(sys.argv[1]) if len(sys.argv)>1 else 97200000,
           int(sys.argv[2]) if len(sys.argv)>2 else 60)
