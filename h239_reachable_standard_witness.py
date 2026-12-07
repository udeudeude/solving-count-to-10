"""Independent fully reachable H239 rescue witnesses, ORIGINAL 4/5/6 STANDARD.

These use legal, globally pre-agreed *scripted reference* policies, NOT the
frozen H220/H216/H196 champions. The policy reads only its own hand, public
history length and seat, and has a legal fallback on every possible deal.
The candidate wraps that reference policy with exactly H239's certified
penultimate inversion. No other players' private hands enter either policy.

Each case is a complete original 30-card physical deal and an ACTUAL win
from the ORIGINAL game.play engine, not an artificially chosen cut target.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from final_round_reservation import independent_replay
from game import play
from h239_certified_dual_monopoly import H239CertifiedDualMonopoly

WITNESSES = {
    4: {
        "prefix": (
            (1, 2, 3, 4),
            (5, 6, 7, 8),
            (9, 9, 10, 10),
            (1, 1, 5, 5),
            (6, 6, 7, 7),
            (8, 8, 3, 4),
        ),
        "residual": ((9, 10), (2, 3), (2,), (4,)),
        "reference_penultimate": (10, 2, 2, 4),
        "target": 9,
        "future": 10,
    },
    5: {
        "prefix": (
            (1, 2, 3, 4, 5),
            (6, 7, 8, 8, 10),
            (9, 9, 10, 1, 2),
            (3, 4, 5, 6, 7),
        ),
        "residual": ((8, 10), (9, 1), (2, 3), (4, 5), (6, 7)),
        "reference_penultimate": (10, 9, 2, 4, 6),
        "target": 8,
        "future": 10,
    },
    6: {
        "prefix": (
            (1, 2, 3, 4, 5, 6),
            (7, 8, 8, 9, 9, 10),
            (3, 4, 5, 6, 7, 10),
        ),
        "residual": ((8, 10), (9, 1), (2, 3), (4, 5), (6, 7), (1, 2)),
        "reference_penultimate": (10, 9, 2, 4, 6, 1),
        "target": 8,
        "future": 10,
    },
}
SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}


@dataclass(frozen=True)
class ScriptedOwnHandReference:
    players: int

    def __call__(self, hand, target, history, seat, rng):
        case = WITNESSES[self.players]  # Prearranged *public* protocol only.
        round_number = len(history)
        if round_number < len(case["prefix"]):
            requested = case["prefix"][round_number][seat]
        elif round_number == len(case["prefix"]):
            requested = case["reference_penultimate"][seat]
        else:
            requested = min(hand)
        # This makes a legal, privately executable policy on EVERY deal.
        return requested if requested in hand else min(hand)


def verify(players):
    if players not in WITNESSES:
        raise ValueError("only 4/5/6 one-card STANDARD witnesses")
    case = WITNESSES[players]
    prefix = case["prefix"]
    hands = [
        [round_moves[seat] for round_moves in prefix]
        + list(case["residual"][seat])
        for seat in range(players)
    ]
    if tuple(map(len, hands)) != SIZES[players]:
        raise AssertionError("invalid 8/8/7/7 or equal STANDARD hands")
    if Counter(value for hand in hands for value in hand) != Counter(
            {value: 3 for value in range(1, 11)}):
        raise AssertionError("not a physical original 30-card deck")
    ref = ScriptedOwnHandReference(players)
    candidate = H239CertifiedDualMonopoly(players, ref)
    old_won, old_trace = play(hands, ref, Random(100 + players),
                               cards_per_turn=1, trace=True)
    new_won, new_trace = play(hands, candidate, Random(100 + players),
                               cards_per_turn=1, trace=True)
    if old_won or not new_won:
        raise AssertionError(("full-game strict rescue absent", players))
    cut = len(prefix)
    if old_trace[:cut] != new_trace[:cut]:
        raise AssertionError("an earlier round changed")
    if old_trace[cut][0] != case["target"]:
        raise AssertionError(("wrong reachable target", players))
    shown = Counter(value for _before, moves, _after in old_trace[:cut]
                    for _seat, value in moves)
    if (shown[case["target"]] != 2 or shown[case["future"]] != 2
            or set(case["residual"][0]) != {case["target"], case["future"]}):
        raise AssertionError("not a valid privately certified double last copy")
    old_pen = tuple(value for _seat, value in old_trace[cut][1])
    new_pen = tuple(value for _seat, value in new_trace[cut][1])
    if old_pen != case["reference_penultimate"]:
        raise AssertionError("reference is not scripted as claimed")
    if new_pen != (case["target"],) + old_pen[1:]:
        raise AssertionError("candidate action changed anything else")
    for label, won, trace in (("reference", old_won, old_trace),
                               ("candidate", new_won, new_trace)):
        if (independent_replay(hands, trace) > 10) != won:
            raise AssertionError(("independent replay contradicts engine",
                                  players, label))
        for r, (_before, moves, _after) in enumerate(trace):
            expected = tuple(seat for seat, size in enumerate(SIZES[players])
                             if size > r)
            if tuple(seat for seat, _value in moves) != expected:
                raise AssertionError("simultaneous active-seat schedule wrong")
    print("H239_REACHABLE_ORIGINAL_STANDARD",
          players, "count_specific_sizes", tuple(map(len, hands)),
          "prior_rounds", cut, "target", case["target"],
          "future", case["future"], "public_spent_target_and_future",
          (shown[case["target"]], shown[case["future"]]),
          "reference_won", old_won, "candidate_won", new_won,
          "reference_penultimate", old_pen, "candidate_penultimate", new_pen,
          "reference_target_history", tuple((r[0], r[2]) for r in old_trace),
          "candidate_target_history", tuple((r[0], r[2]) for r in new_trace),
          flush=True)


if __name__ == "__main__":
    for n in (4, 5, 6):
        verify(n)
