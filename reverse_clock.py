"""Local-information rotating-ownership clocks for standard Count to 10.

A genuine protocol-design experiment, not an omniscient oracle.  Each player
knows only their own hand, the prior public attributable reveals, the current
target, the round number, and their fixed player identity.

The previously studied owner of value v in round r was (v-1+r) mod n.
This module also tests the counterintuitive *reverse* clock (v-1-r) mod n.
Optional public-absence rerouting is independently reconstructible from the
same history, without peeking at opponents' private cards.
"""
from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class MovingClock:
    players: int
    step: int = -1
    horizon: int = 1
    reroute: str = "none"  # none, target, all

    def __post_init__(self):
        if self.players not in (4, 5, 6):
            raise ValueError("only standard four-to-six-player games")
        if self.reroute not in ("none", "target", "all"):
            raise ValueError("unknown rerouting rule")
        if not 0 <= self.horizon <= 10:
            raise ValueError("invalid certificate horizon")

    def owner(self, value, target, round_number, absent):
        first = (value - 1 + self.step * round_number) % self.players
        if self.reroute == "none" or (
            self.reroute == "target" and value != target
        ):
            return first
        for shift in range(self.players):
            candidate = (first + shift) % self.players
            if value not in absent[candidate]:
                return candidate
        return first

    def public_absences(self, history):
        """Sound inferences from obsolete plays under THIS agreed protocol.

        If seat p plays an obsolete card, it could not have held any
        then-assigned uncounted number: those outrank every obsolete card,
        and privately certified cards also outrank obsolete cards.  All
        players can reconstruct the same deductions from the public log.
        """
        absent = [set() for _ in range(self.players)]
        for r, (target, moves, _after) in enumerate(history):
            before = {v: self.owner(v, target, r, absent)
                      for v in range(target, 11)}
            updates = [set() for _ in range(self.players)]
            for p, played in moves:
                if played < target:
                    for value, designated in before.items():
                        if designated == p:
                            updates[p].add(value)
            for p in range(self.players):
                absent[p].update(updates[p])
        return absent

    def __call__(self, hand, target, history, player, rng):
        if not hand:
            raise ValueError("inactive player called")
        public = Counter(v for _, moves, _ in history for _, v in moves)
        values = sorted(set(hand))
        certified = [v for v in values
                     if target <= v < target + self.horizon
                     and hand.count(v) + public[v] == 3]
        if certified:
            return certified[0]
        absent = self.public_absences(history)
        round_number = len(history)
        owns = lambda v: self.owner(v, target, round_number, absent) == player
        order = ([v for v in values if v >= target and owns(v)] +
                 [v for v in values if v < target and owns(v)] +
                 [v for v in values if v < target and not owns(v)] +
                 [v for v in values if v >= target and not owns(v)])
        return order[0]


def reverse_four(reroute="none"):
    """A compact pre-game convention: value v belongs to (v-1-r) mod 4."""
    return MovingClock(4, step=-1, horizon=1, reroute=reroute)
