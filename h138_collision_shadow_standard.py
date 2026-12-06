"""H138: LIVE-LEGAL one-round collision-avoidance policies, shadow-audited.

An actual acting player receives ONLY own hand, current target, prior
attributable public rounds and seat. The frozen original champion choice
is obtained on that same information, not from another physical hand.
Each proposed intervention is evaluated for ONE simultaneous round on the
same original prefix; NO modified history is subsequently spliced into
the old exact-policy posterior. This diagnostic is not a victory-rate test.
"""
import argparse
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import CUT, OPENINGS, common_prefix
from h137_fatal_collision_standard import public_death
from standard_champions import pre_h160_standard, pre_h141_five

MODES = ("last", "role", "scarce", "fresh")


def owner(rank, public_round, players):
    """Predeal published rotating rank owner, independent of hidden cards."""
    if not 1 <= rank <= 10 or players not in CUT:
        raise ValueError("unsupported rank or player count")
    return (rank - 1 + public_round) % players


def alternative(hand, target, history, seat, normal, players, mode):
    """One legal own-hand/public-only action; no opponent choices available."""
    if players not in CUT or mode not in MODES:
        raise ValueError("4/5/6 STANDARD and registered modes only")
    candidates = sorted(set(hand))
    if not candidates or normal not in candidates or not 1 <= target <= 10:
        raise ValueError("invalid physically available normal action")
    shown = Counter(v for _before, moves, _after in history
                    for _p, v in moves)
    r = len(history)
    # Only experiment on the unoptimized opening, never silently reuse the
    # incumbent's exact posterior after changing its generating convention.
    if r >= CUT[players] or normal <= target:
        return normal
    if mode == "last":
        triggered = shown[normal] == 2
    else:
        triggered = (
            owner(normal, r, players) != seat and
            (mode == "role" or
             (mode == "scarce" and shown[normal] >= 1) or
             (mode == "fresh" and shown[normal] == 0)))
    if not triggered:
        return normal
    alternatives = [v for v in candidates if v != normal]
    if not alternatives:
        return normal
    # Obsolete cards cannot cause a new death certificate in THIS round,
    # but spending one is NOT guaranteed to improve the eventual game.
    obsolete = [v for v in alternatives if v < target]
    if obsolete:
        return min(obsolete)
    if mode == "last":
        # Preserve a known last copy when another physical option exists.
        # Never assert this is pointwise safe: another seat may still play it.
        return min(alternatives, key=lambda v: (
            shown[v], v != target, abs(v-target), v))
    owned = [v for v in alternatives
             if owner(v, r, players) == seat and
             (v == target or (v > target and shown[v] == 0))]
    if not owned:
        return normal
    return min(owned, key=lambda v: (
        v != target, shown[v], v-target, v))


def one_round_shadow(players, physical, opening, mode):
    """Research-only paired same-prefix counterfactual, not full-game play.

    The evaluator reconstructs real private hands for each seat. Each
    PLAYER's proposed choice is calculated from ONLY that seat's own hand,
    current target and already public history. Other current choices are
    never arguments to alternative(), even though the auditor compares
    the resulting simultaneous slate with the original slate.
    """
    residual = [list(h) for h in physical]
    prior = Counter()
    counts, witnesses = Counter(), {}
    reference = OPENINGS[players]()
    for r, (target, original, after) in enumerate(opening):
        if any(prior[v] == 3 for v in range(target, 11)):
            break  # Terminal doom already public; no useful prevention metric.
        assert r < CUT[players]
        proposed = []
        for seat, baseline in original:
            own = tuple(residual[seat])
            check = reference(own, target, opening[:r], seat, Random(0))
            assert check == baseline, ("reference action mismatch", r, seat)
            candidate = alternative(
                own, target, opening[:r], seat, baseline, players, mode)
            assert candidate in own
            proposed.append((seat, candidate))
        predicted, old_dead = public_death(target, prior, original)
        updated, new_dead = public_death(target, prior, tuple(proposed))
        assert predicted == after
        assert all(seat == p for seat, (p, _v) in enumerate(original))
        changed = sum(a != b for (_p, a), (_q, b) in zip(original, proposed))
        counts["eligible_rounds"] += 1
        counts["changed_seats"] += changed
        counts["changed_rounds"] += bool(changed)
        counts["baseline_fatal_rounds"] += bool(old_dead)
        counts["shadow_fatal_rounds"] += bool(new_dead)
        counts["averted_fatal_rounds"] += bool(old_dead and not new_dead)
        counts["introduced_fatal_rounds"] += bool(new_dead and not old_dead)
        counts["both_fatal_rounds"] += bool(old_dead and new_dead)
        counts["baseline_dead_rank_events"] += len(old_dead)
        counts["shadow_dead_rank_events"] += len(new_dead)
        counts["target_advanced_more"] += updated > predicted
        counts["target_advanced_less"] += updated < predicted
        if old_dead and not new_dead:
            witnesses.setdefault("averted", (r+1, original, tuple(proposed)))
        if new_dead and not old_dead:
            witnesses.setdefault("introduced", (r+1, original, tuple(proposed)))
        if changed:
            witnesses.setdefault("changed", (r+1, original, tuple(proposed)))
        for seat, v in original:
            residual[seat].remove(v)
        prior.update(v for _p, v in original)
    return counts, witnesses


def cohort(players, start, n, audit=8):
    """Two independent DEVELOPMENT cohorts per count; never a holdout."""
    if players not in CUT or n < 2 or not 0 <= audit <= n:
        raise ValueError("primary one-card STANDARD and n>=2 only")
    stats = {mode: Counter() for mode in MODES}
    examples = {mode: {} for mode in MODES}
    for i in range(n):
        seed = start+i
        hands = deal(players, Random(seed))
        _target, opening, _residual = common_prefix(hands, players, seed)
        if i < audit:
            won, trace = play(hands, (pre_h141_five() if players==5 else pre_h160_standard(players)),
                              Random(seed+10000000), trace=True,
                              cards_per_turn=1)
            assert trace[:len(opening)] == opening
            assert (independent_replay(hands, trace) > 10) == won
        for mode in MODES:
            counts, witness = one_round_shadow(players, hands, opening, mode)
            stats[mode].update(counts)
            for kind, value in witness.items():
                examples[mode].setdefault(kind, (seed, *value))
        if (i+1)%500 == 0:
            print("H138_PROGRESS", players, start, i+1, flush=True)
    for mode in MODES:
        c = stats[mode]
        assert c["eligible_rounds"] >= n - c["baseline_fatal_rounds"]
        assert (c["averted_fatal_rounds"] + c["both_fatal_rounds"]
                <= c["baseline_fatal_rounds"])
        assert (c["introduced_fatal_rounds"] + c["both_fatal_rounds"]
                <= c["shadow_fatal_rounds"])
        print("H138_SHADOW", players, start, n, mode, dict(c),
              "witnesses", examples[mode], flush=True)
    return stats


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4,5,6))
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=8)
    args=p.parse_args()
    cohort(args.players, args.start, args.count, args.audit)
