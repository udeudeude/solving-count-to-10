"""H214: counterintuitive first-round collateral choices on original STANDARD deals.

The only intervention is the non-one card discarded by a first-round
nonclaimant; the original H202 rank-one claimant set stays unchanged.
A collision/feasibility oracle is OFFLINE only and never enters a live policy.
This is exploratory, not a new posterior-correct H189/H188/H196 champion.
"""
import argparse
from collections import Counter
from random import Random

from game import deal, play
from h186_count_certificate_standard import SIZES
from h202_zero_claim_rescue_standard import H202ZeroClaimCharter, paired_p
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay

MODES = ("duplicate_low", "duplicate_high", "singleton_low",
         "singleton_high", "seat_diversity")
SEEDS = {
    4: (1311400000, 1312400000),
    5: (1311500000, 1312500000),
    6: (1311600000, 1312600000),
}
COUNT = 1000


def collateral(hand, original, seat, players, mode):
    """Use strictly local hand counts, seat and preagreed number of players."""
    if mode not in MODES or players not in SIZES or not 0 <= seat < players:
        raise ValueError("only frozen H214 FOUR/FIVE/SIX collateral choices")
    if original not in hand or original == 1:
        raise ValueError("legal original non-one collateral required")
    own = Counter(v for v in hand if v != 1)
    if mode == "seat_diversity":
        anchor = 2 + ((seat * 7 + players) % 9)
        return min(own, key=lambda v: ((v - anchor) % 9, v))
    if mode.startswith("duplicate"):
        pool = [v for v, n in own.items() if n >= 2]
    else:
        pool = [v for v, n in own.items() if n == 1]
    if not pool:
        return original
    return min(pool) if mode.endswith("low") else max(pool)


class H214Collateral:
    def __init__(self, players, mode):
        if players not in SIZES or mode not in MODES:
            raise ValueError("original FOUR/FIVE/SIX and frozen modes only")
        self.players = players
        self.mode = mode
        self.reference = H202ZeroClaimCharter(players)

    def __call__(self, hand, target, history, seat, rng):
        old = self.reference(hand, target, history, seat, rng)
        if history or target != 1 or old == 1:
            return old
        return collateral(hand, old, seat, self.players, self.mode)


def arms(players):
    if players not in SIZES:
        raise ValueError("FOUR/FIVE/SIX one-card STANDARD only")
    return {"fixed": H202ZeroClaimCharter(players),
            **{name: H214Collateral(players, name) for name in MODES}}


def cohort(players, start, count=COUNT, audit=6):
    if (players not in SIZES or start not in SEEDS[players]
            or not 2 <= count <= COUNT or not 0 <= audit <= count):
        raise ValueError("frozen independent H214 cohort only")
    policies = arms(players)
    feasible = {name: bytearray(count) for name in policies}
    actual = {name: bytearray(count) for name in policies}
    stats = Counter()
    witnesses = {}
    for k in range(count):
        seed = start + k
        hands = deal(players, Random(seed))
        assert tuple(map(len, hands)) == SIZES[players]
        public = {}
        first = {}
        for name, policy in policies.items():
            target, history, remaining = opening_only(hands, players, policy)
            possible = bool(omniscient_two_rounds(target, remaining))
            feasible[name][k] = possible
            assert not fatal_public_rank(target, history) or not possible
            stats[(name, "public_future_rank_extinct")] += int(
                fatal_public_rank(target, history))
            won, trace = play(hands, policy, Random(seed + 10000000),
                              cards_per_turn=1, trace=True)
            actual[name][k] = int(won)
            assert trace[:len(history)] == history
            assert not won or possible
            public[name] = history
            first[name] = history[0][1]
            counts = Counter(v for _s, v in first[name] if v != 1)
            stats[(name, "first_nonone_collision_ranks")] += sum(
                n >= 2 for n in counts.values())
            if k < audit or k % 173 == 0:
                assert (independent_replay(hands, trace) > 10) == won
                for round_no, (_before, moves, _after) in enumerate(trace):
                    expected = tuple(s for s, h in enumerate(hands)
                                     if round_no < len(h))
                    assert tuple(s for s, _v in moves) == expected
        first_claimants = tuple(s for s, v in first["fixed"] if v == 1)
        for name in MODES:
            assert tuple(s for s, v in first[name] if v == 1) == first_claimants
            stats[(name, "first_changed")] += int(first[name] != first["fixed"])
            stats[(name, "opening_changed")] += int(
                public[name] != public["fixed"])
            for metric, bits in (("feasible", feasible), ("naive_win", actual)):
                if bits[name][k] and not bits["fixed"][k]:
                    witnesses.setdefault((name, metric, "rescue"), seed)
                if bits["fixed"][k] and not bits[name][k]:
                    witnesses.setdefault((name, metric, "regression"), seed)
        if (k + 1) % 250 == 0:
            print("H214_PROGRESS", players, start, k + 1, flush=True)
    print("H214_COMPLETE", players, start, count,
          "feasible", {key: sum(x) for key, x in feasible.items()},
          "naive_win", {key: sum(x) for key, x in actual.items()},
          "diagnostics", {str(k): v for k, v in stats.items()},
          "witnesses", {str(k): v for k, v in witnesses.items()}, flush=True)
    for metric, bits in (("feasible", feasible), ("naive_win", actual)):
        for name in MODES:
            rescued = sum(a and not b for a, b in
                          zip(bits[name], bits["fixed"]))
            regressed = sum(b and not a for a, b in
                            zip(bits[name], bits["fixed"]))
            print("H214_PAIRED", players, start, metric, name,
                  "vs fixed", "rescues", rescued, "regressions", regressed,
                  "delta_pp", 100 * (rescued - regressed) / count,
                  "exact_p", paired_p(rescued, regressed), flush=True)
    return feasible, actual


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4, 5, 6))
    parser.add_argument("start", type=int)
    parser.add_argument("--count", type=int, default=COUNT)
    parser.add_argument("--audit", type=int, default=6)
    args = parser.parse_args()
    cohort(args.players, args.start, args.count, args.audit)
