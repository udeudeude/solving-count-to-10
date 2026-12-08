"""H248: public first-round election of an authenticated SIX sender.

Experimental hypothesis: H247's fixed seat sent a real bit in just 2/400 games.
Electing an actor who did not visibly spend 1 or 2 may enlarge the
true conditional low-pair support. This remains a real original-deck
one-card policy, with a separately conditioned exact fourth-round posterior.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h245_one_round_channel import remaining_after
from h246_one_round_erasure import sender_action, receiver_decode
from h247_coherent_early_signal_six import H247CoherentSix
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six
from exact_public_team_six import exact_public_team_plan_six

STARTS = (1749600000, 1750600000)
GAMES = 200


def public_sender(history):
    """Election requires only first-round attributed public moves.

    Sender must not have spent either 1 or 2. We make NO assumption
    about that player's remaining hidden ranks.
    """
    if not history:
        return None
    first = history[0][1]
    candidates = [seat for seat, rank in first if rank not in (1, 2)]
    return min(candidates) if candidates else None


def public_receiver(history):
    sender = public_sender(history)
    return None if sender is None else (sender + 1) % 6


@dataclass(frozen=True)
class H248Opening:
    def __call__(self, hand, target, history, seat, rng):
        baseline = pre_h191_standard(6)(hand, target, history, seat, rng)
        round_no = len(history)
        sender = public_sender(history)
        if round_no == 1 and target >= 3 and seat == sender:
            bit = int(target in hand)
            if 1 in hand and 2 in hand:
                return sender_action(hand, target, bit)
            if baseline >= 3:
                return baseline
            return sender_action(hand, target, bit)
        if round_no == 2 and seat == public_receiver(history):
            signal_target = history[1][0]
            if signal_target >= 3 and target == signal_target:
                action = dict(history[1][1])[sender]
                bit = receiver_decode(action, signal_target)
                if bit == 0 and target in hand:
                    return target
                if bit == 1 and baseline == target and target in hand:
                    obsolete = [v for v in hand if v < target]
                    if obsolete:
                        return min(obsolete)
        return baseline


@dataclass(frozen=True)
class H248CoherentSix:
    def __call__(self, hand, target, history, seat, rng):
        if len(history) != 3 or len(hand) != 2:
            return H248Opening()(hand, target, history, seat, rng)
        tables, mass, stats = exact_public_team_plan_six(
            tuple(history), 10000, 2, "best",
            "h248_elected_one_shot", "initial", "portfolio")
        if not tables:
            return pre_h126_six()(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H248 true pair absent from changed-policy posterior", seat, own))
        result = tables[seat][own]
        if result not in hand:
            raise AssertionError("planner selected card absent from own physical hand")
        return result


def paired_exact_p(rescues, regressions):
    n = rescues + regressions
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(rescues, regressions)+1)) / 2**n)


def audit(hands, history):
    output = Counter()
    if len(history) < 2 or history[1][0] < 3:
        return output
    sender = public_sender(history)
    receiver = public_receiver(history)
    if sender is None or receiver == sender:
        raise AssertionError("invalid public elected roles")
    own = remaining_after(hands, history[:1])[sender]
    eligible = 1 in own and 2 in own
    encoded = dict(history[1][1])[sender]
    bit = receiver_decode(encoded, history[1][0])
    output["channel_rounds"] += 1
    if encoded not in own:
        raise AssertionError("note: own here is prior to the broadcast")
    if eligible:
        if bit != int(history[1][0] in own):
            raise AssertionError("bit does not reflect sender's own target")
        output["authenticated_bit"] += 1
        output["bit_" + str(bit)] += 1
    else:
        if bit is not None:
            raise AssertionError("ineligible sender forged an authenticated bit")
        output["erasure"] += 1
    if len(history) > 2:
        before, moves, _after = history[2]
        own2 = remaining_after(hands, history[:2])[receiver]
        expected = pre_h191_standard(6)(
            tuple(own2), before, history[:2], receiver, Random(0))
        actual = dict(moves)[receiver]
        if actual != expected:
            output["receiver_override"] += 1
    return output


def cohort(start, games):
    if start not in STARTS or not 2 <= games <= GAMES:
        raise ValueError("H248 requires one of the two preregistered development blocks")
    controls = (
        ("H196", champion_standard(6)),
        ("H247", H247CoherentSix()),
        ("H248", H248CoherentSix()),
    )
    wins = Counter()
    stats = Counter()
    first = {}
    for index in range(games):
        seed = start + index
        hands = deal(6, Random(seed))
        if tuple(map(len, hands)) != (5,)*6:
            raise AssertionError("not the original one-card SIX physical deal")
        results, histories = {}, {}
        for name, policy in controls:
            results[name], histories[name] = play(
                hands, policy, Random(seed+10_000_000),
                cards_per_turn=1, trace=True)
            wins[name] += int(results[name])
            if independent_replay(hands, histories[name]) > 10 != results[name]:
                # Do not rely on a chained comparison with booleans.
                raise AssertionError("independent physical replay diverged")
            if bool(independent_replay(hands, histories[name])>10) != bool(results[name]):
                raise AssertionError("independent replay")
            for _before, moves, _after in histories[name]:
                if tuple(s for s, _v in moves) != tuple(range(6)):
                    raise AssertionError("lost attributable active player")
        if histories["H196"][:1] != histories["H247"][:1] or histories["H196"][:1] != histories["H248"][:1]:
            raise AssertionError("changed opening before designated signal")
        stats.update(audit(hands, histories["H248"]))
        if histories["H248"] != histories["H196"]:
            stats["changed_vs_H196"] += 1
            first.setdefault("changed_vs_H196", seed)
        if histories["H248"] != histories["H247"]:
            stats["changed_vs_H247"] += 1
        for control in ("H196", "H247"):
            if results["H248"] and not results[control]:
                stats["rescues_vs_" + control] += 1
                first.setdefault("rescue_vs_" + control, seed)
            if not results["H248"] and results[control]:
                stats["regressions_vs_" + control] += 1
                first.setdefault("regression_vs_" + control, seed)
        if (index+1) % 25 == 0:
            print("H248_PROGRESS", start, index+1, flush=True)
    out = dict(
        start=start, games=games, wins=dict(wins), counts=dict(sorted(stats.items())),
        first_seeds=first,
        paired_exact_p={c:paired_exact_p(stats["rescues_vs_"+c],stats["regressions_vs_"+c])
                        for c in ("H196","H247")})
    print("H248_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("games",type=int)
    a=ap.parse_args()
    cohort(a.start,a.games)
