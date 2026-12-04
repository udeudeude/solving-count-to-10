"""FOUR STANDARD: per-seat proof-aware public decoder for early last-copy protection.

The global warning in EarlyShieldAwareClock suppresses every player's ranked
absence deductions whenever ANY distant last-copy could be shielded. That is
unnecessarily broad. A player proven not to hold ANY protected value cannot
activate the shield; therefore the ordinary inverse-choice proof is valid
for that player's attributed reveal, even if another player might shield.

The certificates and decisions use ONLY the public transcript and own hand.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import champion, paired
from prefetch_aware_standard import PrefetchAwareRankedClock
from rank_absence_standard import RankedPluralityRescue
from selective_prefetch_standard import SelectivePrefetch
from early_shield_four import EarlyShieldFour
from early_shield_sound_four import strategy as conservative_strategy


@dataclass(frozen=True)
class PerSeatShieldClock(PrefetchAwareRankedClock):
    def public_absences(self, history):
        absent = [set() for _ in range(self.players)]
        shown = Counter()
        original_lengths = (8, 8, 7, 7)
        for r, (target, moves, _after) in enumerate(history):
            assigned = {v: self.owner(v, target, r, absent)
                        for v in range(target, 11)}
            active = sum(int(r < length) for length in original_lengths)
            endangered = {v for v in range(target + active, 11)
                          if shown[v] == 2}
            viable = all(shown[v] < 3 for v in range(target, 11))
            updates = [set() for _ in range(self.players)]
            for seat, played in moves:
                # Original last-copy guard cannot change this seat's choice
                # when every possibly guarded value is *already certified
                # absent* from this seat's residual private hand.
                could_shield = (viable and r <= 6
                                and r + 1 < original_lengths[seat]
                                and bool(endangered - absent[seat]))
                if could_shield:
                    continue
                # The separate successor prefetch overrides ordinary priority.
                if played == target + 1 and shown[played] == 2:
                    continue
                if played < target:
                    updates[seat].update(v for v, owner in assigned.items()
                                         if owner == seat)
                elif played >= target + self.horizon:
                    if assigned[played] == seat:
                        updates[seat].update(
                            v for v, owner in assigned.items()
                            if owner == seat and v < played)
                    else:
                        updates[seat].update(
                            v for v, owner in assigned.items()
                            if owner == seat)
            for seat in range(self.players):
                absent[seat].update(updates[seat])
            shown.update(v for _, v in moves)
        return absent


def strategy(ordering="obsolete"):
    clock = PerSeatShieldClock(4, step=-1, horizon=1, reroute="all")
    base = SelectivePrefetch(RankedPluralityRescue(baseline=clock),
                             frozenset((1, 2, 3)))
    return EarlyShieldFour(base, ordering)


def cohort(start, count, audit=150):
    policies = {
        "previous": champion(4),
        "conservative": conservative_strategy("obsolete"),
        "seat_aware": strategy("obsolete"),
    }
    results = {name: bytearray(count) for name in policies}
    witnesses = {}
    changes = 0
    more_information = 0
    for k in range(count):
        seed = start + k
        hands = deal(4, Random(seed))
        traces = {}
        for name, policy in policies.items():
            win, hist = play(hands, policy, Random(seed + 10_000_000),
                             trace=True, cards_per_turn=1)
            results[name][k] = win
            traces[name] = hist
            if k < audit:
                assert (independent_replay(hands, hist) > 10) == win
                assert [len(h) for h in hands] == [8, 8, 7, 7]
                remaining = [list(h) for h in hands]
                for r, (_target, moves, _after) in enumerate(hist):
                    assert [p for p, _v in moves] == [
                        p for p, hand in enumerate(remaining) if hand]
                    for seat, v in moves:
                        remaining[seat].remove(v)
                    if name != "previous":
                        decoder = policy.base.base.baseline
                        absent = decoder.public_absences(hist[:r + 1])
                        for seat, hand in enumerate(remaining):
                            assert not (set(hand) & absent[seat]), (
                                name, seed, r, seat, set(hand) & absent[seat])
            if name != "previous" and win != results["previous"][k]:
                witnesses.setdefault((name, "rescue" if win else "regression"),
                                     seed)
        if traces["seat_aware"] != traces["conservative"]:
            changes += 1
            if results["seat_aware"][k] != results["conservative"][k]:
                witnesses.setdefault(
                    ("seat_vs_conservative",
                     "rescue" if results["seat_aware"][k] else "regression"),
                    seed)
        # Full-public-history comparison does not require opponent private
        # cards and is diagnostic only, never fed to a policy decision.
        if k < audit:
            old_decoder = policies["conservative"].base.base.baseline
            new_decoder = policies["seat_aware"].base.base.baseline
            for prefix in range(1, len(traces["seat_aware"]) + 1):
                hist = traces["seat_aware"][:prefix]
                old = old_decoder.public_absences(hist)
                new = new_decoder.public_absences(hist)
                more_information += sum(len(new[s] - old[s]) for s in range(4))
    print("PER_SEAT_FOUR", start, count, "previous",
          sum(results["previous"]), "conservative",
          sum(results["conservative"]), "seat_aware",
          sum(results["seat_aware"]), "changed_vs_conservative", changes,
          "extra_certificates_audit", more_information, flush=True)
    for reference in ("previous", "conservative"):
        r, l, d, h = paired(results["seat_aware"], results[reference])
        print("PER_SEAT_FOUR_PAIRED", "reference", reference,
              "rescues", r, "regressions", l,
              "delta_pp", round(d, 6), "half95_pp", round(h, 6),
              "rescue_seed", witnesses.get(("seat_vs_conservative", "rescue")
                             if reference == "conservative"
                             else ("seat_aware", "rescue")),
              "regression_seed", witnesses.get(
                   ("seat_vs_conservative", "regression")
                   if reference == "conservative"
                   else ("seat_aware", "regression")), flush=True)
    return results


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=150)
    args = parser.parse_args()
    cohort(args.start, args.count, args.audit)
