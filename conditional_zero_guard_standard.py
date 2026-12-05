"""H112: policy-conditioned zero-support safeguard, FIVE/SIX STANDARD.

This policy sees only the acting seat's private pair and the public attributable
history. It reconstructs *hypothetical* opponent pairs using a likelihood
conditioned on the complete unchanged deterministic champion opening.
A zero winning-score for the incumbent action proves that incumbent cannot
win against the champion's actual simultaneous opponent actions on any
physically possible deal consistent with those observations.

Never confuse this conditional statement with H110's stronger anonymous
claim of impossibility against *arbitrary* opponent actions.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from anonymous_terminal_standard import CUT, AnonymousTerminal, anonymous_scores
from policy_conditioned_posterior import PolicyConditionedPosterior
from standard_champions import champion_standard, pre_h127_five, pre_h116_six
from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


@dataclass(frozen=True)
class ConditionalZeroGuard:
    players: int
    reference: object
    mode: str = "conditional"  # conditional or union (with H110)
    seat_mode: str = "all"     # all, zero, or target-based public nominee

    def __post_init__(self):
        if self.players not in (5, 6):
            raise ValueError("only FIVE/SIX one-card STANDARD")
        if self.mode not in ("conditional", "union"):
            raise ValueError("unsupported support convention")
        if self.seat_mode not in ("all", "zero", "nominee"):
            raise ValueError("unsupported seat convention")

    def __call__(self, hand, target, history, player, rng):
        incumbent = self.reference(hand, target, history, player, rng)
        if incumbent not in hand:
            raise AssertionError("reference card absent")
        if len(history) != CUT[self.players] or len(hand) != 2 or len(set(hand)) != 2:
            return incumbent
        if self.seat_mode == "zero" and player != 0:
            return incumbent
        if self.seat_mode == "nominee" and player != (target - 1) % self.players:
            return incumbent
        shown = Counter(v for _t, moves, _after in history for _p, v in moves)
        if any(shown[v] == 3 for v in range(target, 11)):
            return incumbent
        other = next(v for v in hand if v != incumbent)
        posterior = PolicyConditionedPosterior(
            self.players, self.reference, tuple(hand), tuple(history), player)
        a, b, normalizer = posterior.scores()
        values = {hand[0]: a, hand[1]: b}
        if not 0 <= values[incumbent] <= normalizer or not 0 <= values[other] <= normalizer:
            raise AssertionError("score outside physical posterior")
        if values[incumbent] == 0 and values[other] > 0:
            return other
        if self.mode == "union":
            scores, _denom = anonymous_scores(
                self.players, tuple(sorted(hand)), target, tuple(history))
            anonymous = dict(scores)
            if anonymous[incumbent] == 0 and anonymous[other] > 0:
                return other
        return incumbent


def cohort(players, start, count, audit=8):
    """Paired ORIGINAL-source physical-deal DEVELOPMENT, never holdout selection."""
    if players not in (5, 6) or count < 2:
        raise ValueError("FIVE/SIX only")
    # H112 experimental reference is historical, not the mutable registry.
    incumbent = pre_h127_five() if players == 5 else pre_h116_six()
    arms = {
        "champion": incumbent,
        "anonymous_zero": AnonymousTerminal(players, incumbent, "all", 0, True),
        "conditional_all": ConditionalZeroGuard(players, incumbent),
        "union_all": ConditionalZeroGuard(players, incumbent, "union"),
        "conditional_zero": ConditionalZeroGuard(players, incumbent, "conditional", "zero"),
        "conditional_nominee": ConditionalZeroGuard(players, incumbent, "conditional", "nominee"),
    }
    win = {name: bytearray(count) for name in arms}
    changed = Counter()
    witness = {}
    for i in range(count):
        seed = start + i
        physical = deal(players, Random(seed))
        traces = {}
        for name, policy in arms.items():
            won, trace = play(physical, policy, Random(seed + 10_000_000),
                              trace=True, cards_per_turn=1)
            win[name][i] = won
            traces[name] = trace
            if i < audit:
                assert (independent_replay(physical, trace) > 10) == won
                for index, (_target, moves, _end) in enumerate(trace):
                    assert tuple(p for p, _v in moves) == tuple(
                        p for p, hand in enumerate(physical) if len(hand) > index)
        before = traces["champion"]
        for name in arms:
            if name == "champion":
                continue
            now = traces[name]
            assert before[:CUT[players]] == now[:CUT[players]], (players, seed, name)
            assert not (win["champion"][i] and not win[name][i]), (
                "pointwise no-regression theorem broken", players, seed, name)
            if win[name][i] and not win["champion"][i]:
                witness.setdefault((name, "rescue"), seed)
            if now == before:
                continue
            changed[name] += 1
            witness.setdefault((name, "first_change"), seed)
            prefix = before[:CUT[players]]
            actual_left = [list(hand) for hand in physical]
            for _target, moves, _after in prefix:
                for p, v in moves:
                    actual_left[p].remove(v)
            old_actions = dict(before[CUT[players]][1])
            new_actions = dict(now[CUT[players]][1])
            for p, old_action in old_actions.items():
                if old_action == new_actions[p]:
                    continue
                hand = tuple(actual_left[p])
                if name != "anonymous_zero":
                    model = PolicyConditionedPosterior(
                        players, incumbent, hand, prefix, p)
                    assert model.supports(actual_left), (
                        "actual world missing from exact posterior", seed, name, p)
                    x, y, mass = model.scores()
                    support = {hand[0]: x, hand[1]: y}
                    if support[old_action] != 0:
                        assert name == "union_all", (
                            "nonzero reference action replaced", seed, name, p)
                        ascores, _ = anonymous_scores(
                            players, tuple(sorted(hand)), prefix[-1][2], prefix)
                        assert dict(ascores)[old_action] == 0, (
                            "union lacking either certificate", seed, p)
                    else:
                        assert support[new_actions[p]] > 0 or name == "union_all"
                else:
                    from zero_certificate_standard import physical_fixed_action_impossible
                    assert physical_fixed_action_impossible(
                        physical, prefix, p, old_action), (
                        "anonymous certificate unsound", seed, p)
                changed[(name, "seats")] += 1
    print("H112_CONDITIONAL_ZERO", players, start, count,
          "wins", {name: sum(wins) for name, wins in win.items()},
          "changed", dict(changed),
          "witnesses", {str(key): value for key, value in witness.items()}, flush=True)
    for name in arms:
        if name == "champion":
            continue
        rescue, regression, delta, half = paired(win[name], win["champion"])
        assert regression == 0, (players, start, name, regression)
        print("H112_PAIRED", players, start, count, name,
              "rescues", rescue, "regressions", regression,
              "delta_pp", round(delta, 6), "half95_pp", round(half, 6),
              flush=True)
    return win


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(5, 6))
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=8)
    args = parser.parse_args()
    cohort(args.players, args.start, args.count, args.audit)
