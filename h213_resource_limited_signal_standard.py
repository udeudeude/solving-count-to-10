"""H213: resource-constrained *deliberately imperfect* public parity signaling.

An outside-charter seat may encode whether it owns rank one by departing from
H202's ordinary first-round discard ONLY when it can burn a rank it itself
holds at least twice. The stricter mode also requires the signaled rank to be
at least as large as the ordinary discard. Unlike H209, imperfect bits are
expected: this deliberately trades early information for future physical
card survival. Only public attributed plays and own-hand information are
available to the live policy.

This is an exploratory FOUR/FIVE/SIX one-card opening/naive-game experiment.
An improved omniscient feasibility ceiling is NOT a decentralized victory;
changed openings must get their own conditioned original-deal posterior.
"""
import argparse
from collections import Counter
from random import Random

from game import deal, play
from h186_count_certificate_standard import CHARTERS, SIZES
from h202_zero_claim_rescue_standard import H202ZeroClaimCharter, paired_p
from h209_active_parity_signal_standard import H209Signal, claimant, outsiders
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay

MODES = ("duplicate", "duplicate_high")
SIGNAL_MODE = "odd_holder"
SEEDS = {
    4: (1301400000, 1302400000),
    5: (1301500000, 1302500000),
    6: (1301600000, 1302600000),
}
COUNT = 1000


def soft_collateral(hand, ordinary, budget):
    """Preserve H202's action unless a locally duplicated card carries the bit.

    All data come from this one player's own hand. A false negative is
    intentionally allowed: there is no external erasure symbol.
    """
    if budget not in MODES or ordinary not in hand or ordinary == 1:
        raise ValueError("duplicate budget and legal non-one discard required")
    wants_odd = (1 in hand)
    if ordinary % 2 == int(wants_odd):
        return ordinary
    counts = Counter(v for v in hand if v != 1)
    candidates = [v for v, n in counts.items()
                  if v % 2 == int(wants_odd) and n >= 2
                  and (budget != "duplicate_high" or v >= ordinary)]
    return max(candidates) if candidates else ordinary


class H213SoftParity:
    def __init__(self, players, budget):
        if players not in SIZES or budget not in MODES:
            raise ValueError("FOUR/FIVE/SIX STANDARD and preagreed budget only")
        self.players = players
        self.budget = budget
        self.reference = H202ZeroClaimCharter(players)
        self.active = H209Signal(players, SIGNAL_MODE)

    def __call__(self, hand, target, history, seat, rng):
        if (target == 1 and not history and seat not in CHARTERS[self.players]
                and hand.count(1) < 2):
            baseline = self.reference(hand, target, history, seat, rng)
            return soft_collateral(hand, baseline, self.budget)
        # Keep the *same* public odd-parity decoder/third-round recovery as
        # H209. The decoder is NOT assumed correct for this erasure channel.
        return self.active(hand, target, history, seat, rng)


def arms(players):
    return {"fixed": H202ZeroClaimCharter(players),
            "active_odd": H209Signal(players, SIGNAL_MODE),
            "soft_duplicate": H213SoftParity(players, "duplicate"),
            "soft_duplicate_high": H213SoftParity(players, "duplicate_high")}


def cohort(players, start, count=COUNT, audit=5):
    if (players not in SIZES or start not in SEEDS[players]
            or not 2 <= count <= COUNT or not 0 <= audit <= count):
        raise ValueError("frozen FOUR/FIVE/SIX seed, 2..1000 deals, audit range")
    rules = arms(players)
    physical = {key: bytearray(count) for key in rules}
    actual = {key: bytearray(count) for key in rules}
    stats = Counter()
    witnesses = {}
    for k in range(count):
        seed = start + k
        hands = deal(players, Random(seed))
        assert tuple(map(len, hands)) == SIZES[players]
        public = {}
        first = {}
        for name, rule in rules.items():
            target, history, remaining = opening_only(hands, players, rule)
            feasible = omniscient_two_rounds(target, remaining)
            physical[name][k] = int(feasible)
            stats[(name, "future_missing_rank")] += int(
                fatal_public_rank(target, history))
            assert not fatal_public_rank(target, history) or not feasible
            won, trace = play(hands, rule, Random(seed + 10000000),
                              trace=True, cards_per_turn=1)
            actual[name][k] = int(won)
            assert trace[:len(history)] == history
            assert not won or feasible
            public[name] = history
            first[name] = history[0][1]
            if k < audit or k % 237 == 0:
                assert (independent_replay(hands, trace) > 10) == won
                for round_no, (_before, moves, _after) in enumerate(trace):
                    assert tuple(s for s, _v in moves) == tuple(
                        s for s, h in enumerate(hands) if len(h) > round_no)
            if all(v != 1 for _seat, v in first[name]):
                stats[(name, "zero_claim")] += 1
                chosen = claimant(players, first[name], SIGNAL_MODE)
                stats[(name, "claimant_hit")] += int(1 in hands[chosen])
        ref_claimants = tuple(s for s, v in first["fixed"] if v == 1)
        assert all(tuple(s for s, v in first[name] if v == 1) == ref_claimants
                   for name in rules), (seed, ref_claimants, first)
        for name in ("active_odd", "soft_duplicate", "soft_duplicate_high"):
            stats[(name, "different_first_from_fixed")] += int(
                first[name] != first["fixed"])
            stats[(name, "different_first_from_active")] += int(
                first[name] != first["active_odd"])
            for measure, arr in (("physical", physical), ("naive_actual", actual)):
                if arr[name][k] and not arr["fixed"][k]:
                    witnesses.setdefault((name, measure, "rescue"), seed)
                if arr["fixed"][k] and not arr[name][k]:
                    witnesses.setdefault((name, measure, "loss"), seed)
        if (k + 1) % 250 == 0:
            print("H213_PROGRESS", players, start, k + 1, flush=True)
    print("H213_COMPLETE", players, start, count,
          "physically_possible", {key: sum(v) for key, v in physical.items()},
          "naive_actual", {key: sum(v) for key, v in actual.items()},
          "diagnostics", {str(k): v for k, v in stats.items()},
          "witnesses", {str(k): v for k, v in witnesses.items()}, flush=True)
    for measure, arr in (("physical", physical), ("naive_actual", actual)):
        for name in ("active_odd", "soft_duplicate", "soft_duplicate_high"):
            for control in ("fixed", "active_odd"):
                if name == control:
                    continue
                rescue = sum(x and not y for x, y in
                             zip(arr[name], arr[control]))
                loss = sum(y and not x for x, y in
                           zip(arr[name], arr[control]))
                print("H213_PAIRED", players, start, measure, name,
                      "vs", control, "rescue", rescue, "regress", loss,
                      "delta_pp", 100 * (rescue - loss) / count,
                      "exact_p", paired_p(rescue, loss), flush=True)
    return physical, actual


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("players", type=int, choices=(4, 5, 6))
    ap.add_argument("start", type=int)
    ap.add_argument("--count", type=int, default=COUNT)
    ap.add_argument("--audit", type=int, default=5)
    args = ap.parse_args()
    cohort(args.players, args.start, args.count, args.audit)
