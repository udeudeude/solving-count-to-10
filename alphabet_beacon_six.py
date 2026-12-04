"""Near-zero-error TWO-symbol opening beacon for six-player STANDARD.

Seat 0's attributed opening 10 is a perfect certificate of a retained 1.
Also reserving 8 (or 9) greatly expands signal eligibility, but an
initial five-card hand entirely of the two reserved values has no escape
card. Exactly C(6,5)=6 physical hands therefore produce a false secondary
signal; the primary 10 remains error-free. This deliberately tests an
extremely low-noise communication channel, NOT an exact certificate.

Only own cards, the public attributed history, and a pre-deal convention
inform decisions. The false-signal branch is legal: if the owner has no 1
at round two, it uses its ordinary card instead of fabricating a 1.
Do not reuse a Bayesian posterior from any other opening book.
"""
from dataclasses import dataclass
from math import sqrt
from random import Random
import sys

from beacon_yield_six import BeaconYieldSix
from final_round_reservation import independent_replay
from game import deal, play
from high_beacon_six import REBALANCED


@dataclass(frozen=True)
class AlphabetBeaconSix:
    secondary: int = 8
    enable_secondary: bool = True

    def __post_init__(self):
        if self.secondary not in (8, 9):
            raise ValueError("secondary symbol must be 8 or 9")

    def __call__(self, hand, target, history, player, rng):
        ordinary = REBALANCED(hand, target, history, player, rng)
        if not history and player == 0:
            if ordinary == 1 and hand.count(1) == 1:
                if 10 in hand:
                    return 10
                if self.enable_secondary and self.secondary in hand:
                    return self.secondary
            # Suppress all *avoidable* natural uses of the two reserved
            # symbols, including when secondary signaling is disabled.
            # A five-card hand from only two three-copy numbers has no
            # nonreserved escape; this is the exact six-hand exception.
            if ordinary in (self.secondary, 10):
                escape = [v for v in hand
                          if v not in (self.secondary, 10)]
                if escape:
                    return min(escape)
            return ordinary

        if (len(history) != 1 or target != 1
                or dict(history[0][1]).get(0) not in
                ((10, self.secondary) if self.enable_secondary else (10,))):
            return ordinary

        if player == 0:
            if 1 in hand:
                return 1
            # This can occur ONLY for the six exceptional physical hands
            # that contain five copies drawn from {secondary, 10}.
            return ordinary
        if ordinary != 1:
            return ordinary
        alternatives = tuple(v for v in hand if v != 1)
        if not alternatives:
            raise AssertionError("four remaining cards cannot all be 1")
        replacement = REBALANCED(
            alternatives, target, history, player, rng)
        if replacement == 1 or replacement not in hand:
            raise AssertionError("invalid public beacon avoidance")
        return replacement


def paired(new, old):
    n = len(new)
    if n < 2 or len(old) != n:
        raise ValueError("equal paired vectors needed")
    rescues = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regressions = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    d = (rescues - regressions) / n
    v = ((rescues + regressions) / n - d*d) * n / (n - 1)
    return (rescues, regressions, round(100*d, 5),
            round(196*sqrt(max(0, v)/n), 5))


def cohort(start, count, audit=40):
    policies = {
        "beacon_ten": BeaconYieldSix(),
        "alphabet_eight": AlphabetBeaconSix(8),
        "alphabet_nine": AlphabetBeaconSix(9),
        "suppress_only_eight": AlphabetBeaconSix(8, False),
    }
    outcomes = {name: bytearray(count) for name in policies}
    changes = {}
    first = {}
    for k in range(count):
        seed = start + k
        hands = deal(6, Random(seed))
        for name, policy in policies.items():
            if k < audit:
                won, history = play(hands, policy, Random(seed + 10000000),
                                    trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == won
                assert all(len(moves) == 6 for _,moves,_ in history)
                if name.startswith("alphabet_"):
                    opening = dict(history[0][1]).get(0)
                    second = 8 if name == "alphabet_eight" else 9
                    if opening in (second, 10) and history[0][2] == 1:
                        if hands[0].count(1) == 1:
                            assert dict(history[1][1])[0] == 1
                            assert sum(v == 1 for _,v in history[1][1]) == 1
                        else:
                            assert set(hands[0]) <= {second, 10}
            else:
                won = play(hands, policy, Random(seed + 10000000),
                           cards_per_turn=1)
            outcomes[name][k] = won
        if k < audit:
            changes["audited"] = changes.get("audited", 0) + 1
        base = outcomes["beacon_ten"][k]
        for name in policies:
            if name != "beacon_ten" and outcomes[name][k] != base:
                first.setdefault((name, bool(outcomes[name][k])), seed)

    for name, result in outcomes.items():
        print("ALPHABET_WINS", start, count, name, sum(result), flush=True)
    for name in policies:
        if name == "beacon_ten":
            continue
        print("ALPHABET_PAIRED", start, count, name, "vs beacon_ten",
              paired(outcomes[name], outcomes["beacon_ten"]),
              "first_rescue", first.get((name, True)),
              "first_regression", first.get((name, False)), flush=True)
    return outcomes


if __name__ == "__main__":
    cohort(int(sys.argv[1]) if len(sys.argv) > 1 else 216600000,
           int(sys.argv[2]) if len(sys.argv) > 2 else 4000,
           int(sys.argv[3]) if len(sys.argv) > 3 else 40)
