"""SIX STANDARD: test PUBLIC fourth-responder nomination signals.

Exploratory hypothesis: after selecting the common-public three-seat team,
the best remaining player to compute a Bayesian best response may be the
QUIETEST (its useful cards survive), the most PRODUCTIVE (proven capacity
to advance), or a frequent COLLIDER (poor coordination thus far).

All nominations use only attributed earlier public cards. No private cards
are shared, inferred from actual other hands, or announced after dealing.
The existing three selected seat plans are held fixed, and ONLY the fourth
seat's OWN pair enters its exact posterior best response. These are
development contenders, not prevalidated champions.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import sys

from dynamic_role_team_six import paired
from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from fourth_meta_six import FourthMetaSix, fourth_meta_scores, fourth_public_seat
from game import deal, play
from public_meta_team_six import BestPublicNominationSix, best_public_nomination

MODES = ("clock", "productive", "quiet", "collision")


def public_nominee(history, mode):
    """Return one PUBLICLY selected non-team seat; cyclic tie-breaking."""
    if mode not in MODES or len(history) != 3:
        raise ValueError("requires predeclared role and three public rounds")
    _, seats, _, _ = best_public_nomination(history)
    first = (history[-1][2] - 1) % 6
    eligible = [((first+i) % 6) for i in range(6)
                if ((first+i) % 6) not in seats]
    assert len(eligible) == 3
    if mode == "clock":
        assert eligible[0] == fourth_public_seat(history)
        return eligible[0]
    points = Counter()
    for before, moves, after in history:
        counts = Counter(v for _, v in moves)
        for player, value in moves:
            if mode in ("productive", "quiet"):
                if before <= value < after and counts[value] == 1:
                    points[player] += 1
            elif counts[value] > 1:
                points[player] += 1
    # Stable tie-break uses original public cyclic order, no hidden hands.
    return sorted(eligible,
                  key=lambda p: points[p] if mode == "quiet" else -points[p])[0]


@dataclass(frozen=True)
class FourthRoleSix:
    mode: str = "quiet"
    base: object = BookSix()

    def __post_init__(self):
        if self.mode not in MODES or self.base != BookSix():
            raise ValueError("requires public nomination mode and BookSix opening")

    def __call__(self, hand, target, history, player, rng):
        old = BestPublicNominationSix()(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if player != public_nominee(history, self.mode):
            return old
        played = Counter(v for _, moves, _ in history for _, v in moves)
        if any(played[v] == 3 for v in range(target, 11)):
            return old
        pair = tuple(sorted(hand))
        a, b, mass = fourth_meta_scores(
            pair, target, history, player, nominated_seat=player)
        if mass <= 0:
            raise AssertionError("impossible conditional posterior")
        scores = {pair[0]: a, pair[1]: b}
        selected = max(pair, key=lambda card: scores[card])
        return selected if scores[selected] > scores[old] else old


def development_cohort(start, n, audit=16):
    policies = {
        "incumbent": FourthMetaSix(),
        "clock_rewrite": FourthRoleSix("clock"),
        "productive": FourthRoleSix("productive"),
        "quiet": FourthRoleSix("quiet"),
        "collision": FourthRoleSix("collision"),
    }
    outcomes = {name: bytearray(n) for name in policies}
    first = {}
    for i in range(n):
        seed = start + i
        hands = deal(6, Random(seed))
        common_opening = None
        for name, policy in policies.items():
            if i < audit:
                won, history = play(hands, policy, Random(seed+10_000_000),
                                    trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == won
                assert all(len(moves) == 6 for _, moves, _ in history)
                if common_opening is None:
                    common_opening = history[:3]
                else:
                    assert common_opening == history[:3]
            else:
                won = play(hands, policy, Random(seed+10_000_000),
                           cards_per_turn=1)
            outcomes[name][i] = won
        assert outcomes["clock_rewrite"][i] == outcomes["incumbent"][i]
        for name in ("productive", "quiet", "collision"):
            if outcomes[name][i] != outcomes["incumbent"][i]:
                first.setdefault((name, bool(outcomes[name][i])), seed)
    for name, values in outcomes.items():
        r, loss, difference, half = paired(values, outcomes["incumbent"])
        print("PUBLIC_FOURTH_ROLE", start, n, name,
              "wins", sum(values),
              "incumbent", sum(outcomes["incumbent"]),
              "rescues", r, "regressions", loss,
              "gain_pp", round(difference, 6),
              "95half_pp", round(half, 6),
              "rescue_seed", first.get((name, True)),
              "regression_seed", first.get((name, False)),
              flush=True)
    return outcomes


if __name__ == "__main__":
    development_cohort(int(sys.argv[1]) if len(sys.argv)>1 else 97600000,
                       int(sys.argv[2]) if len(sys.argv)>2 else 400)
