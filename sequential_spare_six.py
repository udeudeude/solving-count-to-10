"""Sequential decentralized improvement of BOTH spare SIX STANDARD seats.

First high-index spare selects its fourth-round move with the exact
shield-conditioned posterior. The low-index spare then best-responds to
that FIXED publicly agreed high-seat policy. Neither sees real opponents'
cards. The second optimizer is therefore conditioned on its teammate's
changed decision rule, rather than silently assuming the original shield.

This is a sequential best-response *design*, not sequential communication:
all six players act simultaneously, after agreeing on the entire algorithm
before the deal. Conditional expected noninferiority is not pointwise.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random

from conditioned_spare_six import ConditionedSpareSix, spare_seats
from game import deal, play
from last_copy_shield_standard import paired, champion
from policy_conditioned_posterior import PolicyConditionedPosterior, actual_shield
from final_round_reservation import independent_replay


@dataclass(frozen=True)
class CachedHighSix:
    """Functionally identical to the previously frozen high-only protocol.

    Exact high-card decisions for hypothetical pairs are reused between
    the low seat's posterior branches. This does not add information: each
    cache key consists solely of the public transcript and a HYPOTHETICAL
    private pair local to the mathematical expectation.
    """
    reference: object

    @lru_cache(maxsize=8192)
    def _choice(self, hand, target, history, player):
        return ConditionedSpareSix(self.reference, "high")(
            hand, target, history, player, Random(0))

    def __call__(self, hand, target, history, player, rng):
        return self._choice(tuple(hand), target, tuple(history), player)


@dataclass(frozen=True)
class SequentialSpareSix:
    """High seat optimizes against shield; low against fixed high specialist."""
    reference: object

    def __call__(self, hand, target, history, player, rng):
        high = CachedHighSix(self.reference)
        old = high(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if player != spare_seats(history)[0]:
            return old
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        if any(shown[v] == 3 for v in range(target, 11)):
            return old
        posterior = PolicyConditionedPosterior(6, high, hand, history, player)
        a, b, total = posterior.scores()
        if total <= 0:
            raise AssertionError("sequential SIX posterior has no physical support")
        if hand[0] == old and b > a:
            return hand[1]
        if hand[1] == old and a > b:
            return hand[0]
        return old


def cohort(start, count, audit=12):
    if count < 2:
        raise ValueError("at least two paired deals required")
    baseline = champion(6)
    shield = actual_shield(6)
    high = CachedHighSix(shield)
    sequential = SequentialSpareSix(shield)
    arms = {"advanced":baseline, "shield":shield, "high":high,
            "sequential":sequential}
    wins = {name:bytearray(count) for name in arms}
    first = {}
    altered = Counter()
    for i in range(count):
        seed = start + i
        hands = deal(6, Random(seed))
        transcripts = {}
        for name, policy in arms.items():
            won, transcript = play(hands, policy, Random(seed+10_000_000),
                                   cards_per_turn=1, trace=True)
            wins[name][i] = won
            transcripts[name] = transcript
            if i < audit:
                assert (independent_replay(hands, transcript) > 10) == won
                assert all(tuple(p for p,_ in moves) == tuple(range(6))
                           for _,moves,_ in transcript)
        assert not (wins["advanced"][i] and not wins["shield"][i]), (
            "safe shield baseline regressed", seed)
        assert transcripts["high"][:3] == transcripts["shield"][:3], seed
        assert transcripts["sequential"][:3] == transcripts["shield"][:3], seed
        if transcripts["sequential"] != transcripts["high"]:
            altered["low_action_changed"] += 1
        if transcripts["high"] != transcripts["shield"]:
            altered["high_action_changed"] += 1
        for reference in ("high","shield","advanced"):
            if wins["sequential"][i] and not wins[reference][i]:
                first.setdefault((reference,"rescued"),seed)
            if wins[reference][i] and not wins["sequential"][i]:
                first.setdefault((reference,"regressed"),seed)
    print("SEQUENTIAL_SPARE_SIX",start,count,"wins",
          {name:sum(v) for name,v in wins.items()},
          "changes",dict(altered),"witnesses",first,flush=True)
    for ref in ("high","shield","advanced"):
        r,l,d,h = paired(wins["sequential"], wins[ref])
        print("SEQUENTIAL_SPARE_PAIRED",start,count,"versus",ref,
              "rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return wins


if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=12)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
