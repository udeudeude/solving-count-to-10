"""Late four-player double-target rescue: a nonmonopoly private signal.

At zero-indexed round >=4, a player holding two of the three copies of the
CURRENT target plays it, even if the public reverse clock assigns that value
to someone else. This is intentionally *not* a monopoly certificate: the third
copy may reside in another hand and a collision can occur. All play remains
simultaneous and obligatory; every decision sees only the player's own hand
and the attributable public history.

Frozen development: 4,000 deals at 70100000 and 12,000 at 70200000.
Four untouched 20,000-deal cohorts: 70300000, 70400000, 70500000,
70600000. No adaptive tuning occurred on the holdouts.
Independent optimized C++ validation additionally reproduced the archived
reverse-clock cohort exactly: 6675/10000 on seeds 53000000..53009999.
See RESEARCH_LOG.md for uncertainties, negative replication and limits.
"""
from dataclasses import dataclass, field
from math import sqrt
from random import Random

from game import deal, play
from reverse_clock import MovingClock, reverse_four


@dataclass(frozen=True)
class PluralityRescue:
    baseline: MovingClock = field(default_factory=lambda: reverse_four("all"))
    earliest_round: int = 4

    def __call__(self, hand, target, history, player, rng):
        # An opponent's still-hidden third copy may collide: this is a
        # calculated tradeoff, NOT certified collision-free play.
        if len(history) >= self.earliest_round and hand.count(target) >= 2:
            return target
        return self.baseline(hand, target, history, player, rng)


def paired(new, old):
    """Paired difference and approximate normal 95% confidence half-width."""
    assert len(new) == len(old) and len(new) >= 2
    wins = sum(a and not b for a, b in zip(new, old))
    regressions = sum(b and not a for a, b in zip(new, old))
    n = len(new)
    d = (wins - regressions) / n
    var = ((wins + regressions) / n - d * d) * n / (n - 1)
    return wins, regressions, 100 * d, 100 * 1.96 * sqrt(max(var, 0) / n)


def cohort(start, count, audit=0):
    """Paired seeds and independent replay for the first audit deals."""
    from final_round_reservation import independent_replay

    policies = {"reverse": reverse_four("all"), "plurality": PluralityRescue()}
    scores = {k: bytearray(count) for k in policies}
    for i in range(count):
        hands = deal(4, Random(start + i))
        for name, policy in policies.items():
            if i < audit:
                win, history = play(hands, policy, trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == win
            else:
                win = play(hands, policy, cards_per_turn=1)
            scores[name][i] = win
    return scores


# Independently computed by the accelerated simulator, whose control was
# cross-checked against both Python replay and the prior published benchmark.
FROZEN = {
    70300000: (13494, 13513, 162, 143),
    70400000: (13292, 13338, 183, 137),
    70500000: (13406, 13447, 176, 135),
    70600000: (13240, 13232, 139, 147),
}


def run(smoke=False):
    starts = (53000000,) if smoke else tuple(FROZEN)
    count = 100 if smoke else 20000
    for start in starts:
        scores = cohort(start, count, audit=min(count, 30))
        r, l, d, half = paired(scores["plurality"], scores["reverse"])
        if smoke:
            assert (sum(scores["reverse"]), sum(scores["plurality"])) == (63, 64)
        else:
            assert (sum(scores["reverse"]), sum(scores["plurality"]), r, l) == FROZEN[start], start
        print("FOUR_PLURALITY", start, count, "reverse", sum(scores["reverse"]),
              "plurality", sum(scores["plurality"]), "rescued", r,
              "regressed", l, "paired_pp", round(d, 5),
              "95_half_pp", round(half, 5), flush=True)


if __name__ == "__main__":
    import sys
    run("--smoke" in sys.argv)
