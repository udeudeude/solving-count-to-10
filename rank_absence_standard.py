"""Ranked-action public absence inference in FOUR/FIVE/SIX STANDARD.

A future-valued public reveal can certify *absence* of earlier
assigned numbers without signaling, provided it lies outside the private
monopoly-certificate horizon. This extends MovingClock's earlier
obsolete-card-only inference. The inferred absence affects the
preagreed public ownership rerouting; it never accesses other hands.

In FOUR, RankedPluralityRescue changes only the clock's absence proof.
The late two-copy target override remains exactly PluralityRescue's.
Five-/six-player moving-clock controls are deliberately not claimed
to replace their stronger established computational champions.
"""
from dataclasses import dataclass, field
from math import sqrt
from random import Random
from reverse_clock import MovingClock
from plurality_rescue import PluralityRescue
from game import deal, play
from final_round_reservation import independent_replay


@dataclass(frozen=True)
class RankedAbsenceClock(MovingClock):
    def public_absences(self, history):
        absent = [set() for _ in range(self.players)]
        for r, (target, moves, _after) in enumerate(history):
            # Do not use any privately held or future revealed cards.
            # Owners are reconstructed from only the PRECEDING transcript.
            assigned = {v: self.owner(v, target, r, absent)
                        for v in range(target, 11)}
            updates = [set() for _ in range(self.players)]
            for player, played in moves:
                if played < target:
                    # Already justified by the original MovingClock.
                    updates[player].update(
                        v for v, owner in assigned.items()
                        if owner == player)
                elif played >= target + self.horizon:
                    # The selected card is outside the horizon of any
                    # monopoly-certificate override. Therefore it came
                    # from an ordinary, sorted ownership priority group.
                    if assigned[played] == player:
                        updates[player].update(
                            v for v, owner in assigned.items()
                            if owner == player and v < played)
                    else:
                        # An unowned future card comes LAST in the
                        # prearranged order. No assigned uncounted card
                        # can have been in this player's hand.
                        updates[player].update(
                            v for v, owner in assigned.items()
                            if owner == player)
                # In [target, target+horizon), a private monopoly could
                # override a lower owned value. Do NOT infer absence.
            for player in range(self.players):
                absent[player].update(updates[player])
        return absent


@dataclass(frozen=True)
class RankedPluralityRescue:
    baseline: RankedAbsenceClock = field(
        default_factory=lambda: RankedAbsenceClock(
            4, step=-1, horizon=1, reroute="all"))
    earliest_round: int = 4

    def __call__(self, hand, target, history, player, rng):
        if len(history) >= self.earliest_round and hand.count(target) >= 2:
            return target
        return self.baseline(hand, target, history, player, rng)


def paired(x, y):
    assert len(x) == len(y) > 1
    n = len(x)
    rescue = sum(bool(a) and not bool(b) for a, b in zip(x, y))
    regress = sum(bool(b) and not bool(a) for a, b in zip(x, y))
    d = (rescue - regress) / n
    var = ((rescue + regress) / n - d*d) * n / (n-1)
    return (rescue, regress, round(100*d, 5),
            round(196*sqrt(max(0.0, var)/n), 5))


def cohort(players, start, count, audit=40):
    if players == 4:
        baseline = PluralityRescue()
        challenger = RankedPluralityRescue()
    elif players in (5, 6):
        baseline = MovingClock(players, step=-1, horizon=1, reroute="all")
        challenger = RankedAbsenceClock(
            players, step=-1, horizon=1, reroute="all")
    else:
        raise ValueError("only one-card FOUR/FIVE/SIX STANDARD")

    old, new = bytearray(count), bytearray(count)
    first = {}
    for k in range(count):
        seed = start + k
        hands = deal(players, Random(seed))
        for name, policy, scores in (("old", baseline, old),
                                     ("new", challenger, new)):
            if k < audit:
                result, transcript = play(
                    hands, policy, Random(seed + 10_000_000),
                    trace=True, cards_per_turn=1)
                assert (independent_replay(hands, transcript) > 10) == result
                for r, (_target, moves, _after) in enumerate(transcript):
                    assert tuple(p for p, _ in moves) == tuple(
                        p for p, hand in enumerate(hands) if len(hand) > r)
                if name == "new":
                    # An independent physical-card truth check: every
                    # publicly inferred missing card is ACTUALLY missing
                    # at that exact point in the deal (auditor only).
                    remaining = [list(hand) for hand in hands]
                    for r, (_before, moves, _after) in enumerate(transcript):
                        for p, v in moves:
                            remaining[p].remove(v)
                        absent = challenger.baseline.public_absences(
                            transcript[:r+1]) if players == 4 else (
                            challenger.public_absences(transcript[:r+1]))
                        for p, hand in enumerate(remaining):
                            assert not set(hand).intersection(absent[p]), (
                                players, seed, r, p, absent[p], hand)
            else:
                result = play(
                    hands, policy, Random(seed + 10_000_000),
                    cards_per_turn=1)
            scores[k] = result
        if old[k] != new[k]:
            first.setdefault("rescue" if new[k] else "regression", seed)
    print("RANK_ABSENCE", "players", players, "seed", start, "deals", count,
          "old", sum(old), "new", sum(new), "paired", paired(new, old),
          "first", first, flush=True)
    return old, new


if __name__ == "__main__":
    import sys
    cohort(int(sys.argv[1]) if len(sys.argv) > 1 else 4,
           int(sys.argv[2]) if len(sys.argv) > 2 else 309400000,
           int(sys.argv[3]) if len(sys.argv) > 3 else 2000,
           int(sys.argv[4]) if len(sys.argv) > 4 else 40)
