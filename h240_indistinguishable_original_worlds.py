"""H240: a full ORIGINAL STANDARD private-information impossibility witness.

For each 4/5/6 count, two complete 30-card physical deals share *all*
public prior plays, target, and actor 0's entire private hand. Under the
same public/own-hand-only pre-agreed policy for other players, actor 0's
two penultimate choices have OPPOSITE complete-game outcomes in the two
worlds. Therefore no actor-private deterministic choice can win both;
an equiprobable adversarial two-world prior has conditional optimum 1/2.

Offline analysis knows both worlds; live policy NEVER sees another hand.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from final_round_reservation import independent_replay
from game import play

WORLDS = {
    4: {
        "prefix": (
            (1, 2, 3, 4),
            (5, 6, 7, 8),
            (9, 9, 10, 1),
            (8, 2, 3, 4),
            (4, 5, 5, 6),
            (6, 7, 7, 8),
        ),
        "A": ((9, 10), (10, 1), (2,), (3,)),
        "B": ((9, 10), (2, 1), (10,), (3,)),
    },
    5: {
        "prefix": (
            (1, 2, 3, 4, 5),
            (6, 7, 8, 9, 9),
            (10, 1, 2, 3, 4),
            (5, 6, 7, 8, 8),
        ),
        "A": ((9, 10), (10, 1), (2, 3), (4, 5), (6, 7)),
        "B": ((9, 10), (2, 1), (10, 3), (4, 5), (6, 7)),
    },
    6: {
        "prefix": (
            (1, 2, 3, 4, 5, 6),
            (7, 8, 9, 9, 10, 1),
            (2, 3, 4, 5, 6, 7),
        ),
        "A": ((9, 10), (10, 1), (2, 3), (4, 5), (6, 7), (8, 8)),
        "B": ((9, 10), (2, 1), (10, 3), (4, 5), (6, 7), (8, 8)),
    },
}
SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}


@dataclass(frozen=True)
class PreagreedNoLeakPolicy:
    players: int
    actor_choice: int

    def __call__(self, hand, target, history, seat, rng):
        prefix = WORLDS[self.players]["prefix"]
        r = len(history)
        if r < len(prefix):
            desired = prefix[r][seat]
            # Script is established before deals; fallback is actor-local.
            return desired if desired in hand else min(hand)
        if r == len(prefix):
            if seat == 0:
                return self.actor_choice if self.actor_choice in hand else min(hand)
            return max(hand) if seat == 2 else min(hand)
        # All hands have one remaining card, so this is compulsory.
        return min(hand)


def physical_hands(players, world):
    case = WORLDS[players]
    return [
        [round_values[seat] for round_values in case["prefix"]]
        + list(case[world][seat])
        for seat in range(players)
    ]


def prove_count(players):
    if players not in WORLDS:
        raise ValueError("H240 ORIGINAL one-card 4/5/6 only")
    cases = {}
    for world in ("A", "B"):
        cards = physical_hands(players, world)
        if tuple(map(len, cards)) != SIZES[players]:
            raise AssertionError("invalid original player hand schedule")
        if Counter(v for h in cards for v in h) != Counter(
                {v: 3 for v in range(1, 11)}):
            raise AssertionError("not a full physical original 30-card deal")
        for actor_action in (9, 10):
            policy = PreagreedNoLeakPolicy(players, actor_action)
            won, trace = play(cards, policy, Random(240000 + players),
                              trace=True, cards_per_turn=1)
            if (independent_replay(cards, trace) > 10) != won:
                raise AssertionError("independent replay contradicts ORIGINAL engine")
            for r, (_before, moves, _after) in enumerate(trace):
                active = tuple(seat for seat, count in enumerate(SIZES[players])
                               if count > r)
                if tuple(seat for seat, _v in moves) != active:
                    raise AssertionError("invalid attributed active seats")
            cases[(world, actor_action)] = (bool(won), trace)
    prefix_length = len(WORLDS[players]["prefix"])
    for actor_action in (9, 10):
        t_a = cases[("A", actor_action)][1]
        t_b = cases[("B", actor_action)][1]
        if t_a[:prefix_length] != t_b[:prefix_length]:
            raise AssertionError("public history distinguishes the hidden worlds")
        if t_a[prefix_length][0] != 9 or t_b[prefix_length][0] != 9:
            raise AssertionError("penultimate target should be identical")
        if dict(t_a[prefix_length][1])[0] != actor_action:
            raise AssertionError("incorrect actor action in A")
        if dict(t_b[prefix_length][1])[0] != actor_action:
            raise AssertionError("incorrect actor action in B")
    first = tuple(physical_hands(players, "A")[0])
    second = tuple(physical_hands(players, "B")[0])
    if first != second or first[-2:] != (9, 10):
        raise AssertionError("actor's complete private hand is distinguishable")
    actual = {
        "A_play_10": cases[("A", 10)][0],
        "A_play_9": cases[("A", 9)][0],
        "B_play_10": cases[("B", 10)][0],
        "B_play_9": cases[("B", 9)][0],
    }
    if actual != {"A_play_10": True, "A_play_9": False,
                  "B_play_10": False, "B_play_9": True}:
        raise AssertionError(("opposite-outcome impossibility failed", actual))
    print("H240_INDISINGUISHABLE_ORIGINAL", players,
          "full_hand_sizes", SIZES[players],
          "actor_private_hand", first,
          "public_prior_rounds", prefix_length,
          "public_target", 9,
          "outcome_matrix", actual,
          "equal_prior_optimal_conditional_win_probability", 0.5,
          flush=True)
    return actual


if __name__ == "__main__":
    for n in (4, 5, 6):
        prove_count(n)
