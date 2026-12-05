"""H98: unbiased sets of one-seat last-opening rescuers, 4/5/6 STANDARD.

OFFLINE DIAGNOSTIC ONLY: candidate alternatives are evaluated against the
complete physical deal and an omniscient two-round ending. No playable policy
is allowed to call this auditor, which does not define a champion.
"""
from collections import Counter, defaultdict
from random import Random
import argparse

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from terminal_cut_balance_standard import CUT_ROUNDS, state_from_prefix
from last_opening_rescue_standard import evaluate_replacement


def all_single_rescuers(pre_hands, target, old):
    """All possible (seat, replacement VALUE) one-seat rescue witnesses.

    Values, not indistinguishable copies, are enumerated. A winner already
    present under old is not a rescue and returns an empty mapping.
    """
    if len(pre_hands) != len(old):
        raise ValueError("one action per active seat")
    if evaluate_replacement(pre_hands, target, old):
        return {}
    found = {}
    for seat, hand in enumerate(pre_hands):
        alternatives = []
        for v in sorted(set(hand)):
            if v == old[seat]:
                continue
            trial = list(old)
            trial[seat] = v
            if evaluate_replacement(pre_hands, target, tuple(trial)):
                alternatives.append(v)
        if alternatives:
            found[seat] = tuple(alternatives)
    return found


def score_support(support, seats):
    """Symmetric per-deal credits, with integer weights and no first-index bias.

    The first-witness credit is recorded separately as a deliberately BIASED
    historical comparator. Each rescuable deal contributes 60 total fair
    credits, so fractional weights are exact for 1..6 rescuing seats.
    """
    if not support:
        return Counter()
    keys = sorted(support)
    if any(not 0 <= p < seats for p in keys) or not (1 <= len(keys) <= seats):
        raise ValueError("invalid rescue seat set")
    if 60 % len(keys):
        raise ValueError("unsupported number of primary seats")
    out = Counter({"one_seat_rescuable":1, "rescue_seat_count_"+str(len(keys)):1,
                   "first_witness_"+str(keys[0]):1,
                   "total_winning_substitutions":sum(len(support[p]) for p in keys)})
    for p in keys:
        out["eligible_"+str(p)] += 1
        out["fair_credit_60ths_"+str(p)] += 60 // len(keys)
        if len(keys) == 1:
            out["exclusive_"+str(p)] += 1
    return out


def cohort(players, start, n, audit=16):
    if players not in (4, 5, 6) or n <= 0:
        raise ValueError("primary STANDARD one-card counts only")
    cut = CUT_ROUNDS[players]
    policy = champion_standard(players)
    counts = Counter()
    witnesses = {}
    for offset in range(n):
        seed = start + offset
        hands = deal(players, Random(seed))
        won, history = play(hands, policy, Random(seed+10_000_000),
                            trace=True, cards_per_turn=1)
        counts["deals"] += 1
        counts["wins"] += int(won)
        if offset < audit:
            assert (independent_replay(hands, history)>10) == won
            for r, (_, moves, _) in enumerate(history):
                assert tuple(p for p,_ in moves) == tuple(
                    p for p,h in enumerate(hands) if len(h)>r)
        if won:
            continue
        counts["defeats"] += 1
        assert len(history) >= cut
        pre, target = state_from_prefix(hands, history[:cut-1])
        assert target == history[cut-1][0]
        old = tuple(v for _,v in history[cut-1][1])
        assert len(old) == players
        if evaluate_replacement(pre, target, old):
            counts["old_last_opening_omnisciently_winnable"] += 1
            continue
        support = all_single_rescuers(pre, target, old)
        if support:
            counts.update(score_support(support, players))
            witnesses.setdefault("any", (seed, target, old, support))
            if len(support) > 1:
                witnesses.setdefault("multiple", (seed, target, old, support))
            if offset < audit:
                for p, variants in support.items():
                    for v in variants:
                        trial = list(old)
                        trial[p] = v
                        assert evaluate_replacement(pre, target, trial)
        else:
            counts["no_single_seat_rescue"] += 1
    assert counts["deals"] == counts["wins"] + counts["defeats"]
    assert counts["defeats"] == (counts["old_last_opening_omnisciently_winnable"]
                  + counts["one_seat_rescuable"]+counts["no_single_seat_rescue"])
    assert sum(counts["fair_credit_60ths_"+str(p)] for p in range(players)) == (
        60 * counts["one_seat_rescuable"])
    assert sum(counts["first_witness_"+str(p)] for p in range(players)) == (
        counts["one_seat_rescuable"])
    print("H98_RESCUER_SET",players,start,n,"counts",dict(counts),
          "witnesses",witnesses,flush=True)
    return counts, witnesses


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("n",type=int)
    p.add_argument("--audit",type=int,default=16)
    a = p.parse_args()
    cohort(a.players,a.start,a.n,a.audit)
