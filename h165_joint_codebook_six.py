"""H165: public, two-seat contingent-codebook coordination escape for SIX STANDARD.

The analysis enumerates hypothetical deals consistent with public attributable
opening play. Live decisions use only public history and the acting seat's pair.
No physical deal or hidden opposing hand enters a policy or its planner.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import factorial, prod, sqrt
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h122_physical_posterior_six import CorrectedTeamSix
from standard_champions import pre_h126_six

CAP = 10000


def choose_pair(singles, synergies):
    """Exact two-information-set flip gain, including interaction.

    Delta(i,j) = Delta(i) + Delta(j) + interaction(i,j).
    Restrict the two information sets to DIFFERENT seats. Return best
    strictly improving pair and a diagnostic local-trap gain.
    """
    keys = sorted(singles)
    best = None
    best_gain = 0
    strict_gain = 0
    for a, b in combinations(keys, 2):
        if a[0] == b[0]:
            continue
        value = singles[a] + singles[b] + synergies.get((a, b), 0)
        if value > best_gain:
            best, best_gain = (a, b), value
        if singles[a] <= 0 and singles[b] <= 0:
            strict_gain = max(strict_gain, value)
    return best, best_gain, strict_gain


@lru_cache(maxsize=128)
def joint_escape_plan(history):
    """One exact joint codebook update on top of frozen H126.

    Return (public seat/pair tables, original-deal mass, diagnostics).
    The treatment optimizes a public conditional winning probability; it
    does not claim improvement for each *particular* hidden physical deal.
    """
    history = tuple(history)
    base, mass, frozen = exact_public_team_plan_six(
        history, CAP, 2, "forward", "h116", "initial")
    if not base:
        return (), 0, {"status": "skipped", "worlds": frozen[0]}
    target = history[-1][2]
    used = Counter(v for _, moves, _ in history for _, v in moves)
    remaining = tuple(3 - used[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 12:
        raise AssertionError("incorrect original-deal conservation")
    pairs = candidate_pairs([v for v in range(1, 11)
                             for _ in range(remaining[v-1])])
    opening = pre_h126_six()
    options = tuple(tuple(pair for pair in pairs if prior_play_compatible(
                    opening, pair, history, seat)) for seat in range(6))
    for seat in range(6):
        if set(options[seat]) != set(base[seat]):
            raise AssertionError("posterior support differs from frozen H126")

    observed = [Counter(v for _, moves, _ in history for p, v in moves
                        if p == seat) for seat in range(6)]
    divisor_for = tuple({pair: prod(factorial(observed[seat][v] + pair.count(v))
                                    for v in range(1, 11))
                         for pair in options[seat]} for seat in range(6))
    worlds = []
    selected = [None]*6

    def visit(seat, remaining_counts, divisor):
        if seat == 6:
            if any(remaining_counts) or (6**10) % divisor:
                raise AssertionError("unphysical or noninteger initial mass")
            worlds.append((tuple(selected), (6**10)//divisor))
            return
        for pair in options[seat]:
            a, b = pair[0]-1, pair[1]-1
            if remaining_counts[a] < (2 if a == b else 1) or not remaining_counts[b]:
                continue
            left = list(remaining_counts)
            left[a] -= 1
            left[b] -= 1
            selected[seat] = pair
            visit(seat+1, tuple(left), divisor*divisor_for[seat][pair])

    visit(0, remaining, 1)
    if len(worlds) != frozen[0] or sum(w for _, w in worlds) != mass:
        raise AssertionError("independent original 30-card prior mismatch")

    @lru_cache(maxsize=120000)
    def winner(actions):
        counts = [0]*10
        for card in actions:
            counts[card-1] += 1
        return int(win_from_fourth(target, tuple(counts), remaining))

    original = 0
    singles = defaultdict(int)
    synergy = defaultdict(int)
    for held, weight in worlds:
        actions = tuple(base[seat][pair] for seat, pair in enumerate(held))
        score = winner(actions)
        original += weight*score
        alternative = {}
        for seat, pair in enumerate(held):
            if pair[0] == pair[1]:
                continue
            key = (seat, pair)
            alt = list(actions)
            alt[seat] = pair[1] if actions[seat] == pair[0] else pair[0]
            value = winner(tuple(alt))
            singles[key] += weight*(value-score)
            alternative[seat] = (key, alt[seat], value)
        for i, j in combinations(alternative, 2):
            key_i, card_i, one_i = alternative[i]
            key_j, card_j, one_j = alternative[j]
            alt = list(actions)
            alt[i], alt[j] = card_i, card_j
            interaction = winner(tuple(alt))-one_i-one_j+score
            synergy[(key_i, key_j)] += weight*interaction

    if original != frozen[2]:
        raise AssertionError(("independent H126 posterior score mismatch",
                              original, frozen[2]))
    flip, gain, strict_gain = choose_pair(singles, synergy)
    out = [dict(table) for table in base]
    if flip:
        for seat, pair in flip:
            action = out[seat][pair]
            out[seat][pair] = pair[1] if action == pair[0] else pair[0]

    # Independent whole-world score check: the algebra must predict the
    # exact improvement, including interaction from simultaneous changes.
    revised = sum(weight*winner(tuple(out[s][held[s]] for s in range(6)))
                  for held, weight in worlds)
    if revised != original + gain or revised < original:
        raise AssertionError(("two-seat interaction calculation invalid",
                              original, revised, gain))
    return tuple(out), mass, {
        "status": "measured", "worlds": len(worlds), "score_old": original,
        "score_new": revised, "gain": gain,
        "max_single_gain": max(singles.values(), default=0),
        "positive_singles": sum(v > 0 for v in singles.values()),
        "strict_pair_gain": strict_gain,
        "full_single_seat_local_trap": (
            gain > 0 and max(singles.values(), default=0) <= 0),
        "flipped": flip,
    }


@dataclass(frozen=True)
class H165JointSix:
    """Legal one-card strategy: unchanged H126 opening; pair-codebook cut."""
    def __call__(self, hand, target, history, player, rng):
        reference = CorrectedTeamSix(CAP, False, 2)
        baseline = reference(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2:
            return baseline
        tables, _mass, _stats = joint_escape_plan(tuple(history))
        if not tables:
            return baseline
        pair = tuple(sorted(hand))
        if pair not in tables[player] or tables[player][pair] not in pair:
            raise AssertionError("own pair absent from legal public table")
        return tables[player][pair]


def paired(old, new):
    if len(old) != len(new):
        raise ValueError("paired original deals required")
    rescue = sum(a == 0 and b == 1 for a, b in zip(old, new))
    regress = sum(a == 1 and b == 0 for a, b in zip(old, new))
    n = len(old)
    delta = 100*(rescue-regress)/n
    variance = ((rescue+regress)/n - ((rescue-regress)/n)**2)
    half = 196*sqrt(variance/(n-1)) if n > 1 else 0
    return rescue, regress, delta, half


def cohort(start, count, audit=8):
    if count < 2 or audit < 0 or audit > count:
        raise ValueError("need >=2 distinct deals and bounded audit")
    old = CorrectedTeamSix(CAP, False, 2)
    new = H165JointSix()
    outcomes = {"H126": bytearray(count), "H165": bytearray(count)}
    census = Counter()
    witnesses = {}
    gains = []
    for index in range(count):
        seed = start + index
        physical = deal(6, Random(seed))
        if tuple(map(len, physical)) != (5,)*6:
            raise AssertionError("invalid STANDARD hands")
        prior, history_a = play(physical, old, Random(seed+10000000),
                                trace=True, cards_per_turn=1)
        revised, history_b = play(physical, new, Random(seed+10000000),
                                  trace=True, cards_per_turn=1)
        outcomes["H126"][index] = prior
        outcomes["H165"][index] = revised
        if history_a[:3] != history_b[:3]:
            raise AssertionError("experiment must keep identical opening")
        if index < audit or prior != revised:
            for did_win, transcript in ((prior, history_a),
                                        (revised, history_b)):
                if (independent_replay(physical, transcript) > 10) != did_win:
                    raise AssertionError("original physical engine mismatch")
                if any(tuple(p for p, _ in moves) != tuple(range(6))
                       for _, moves, _ in transcript):
                    raise AssertionError("public attributable moves corrupted")
        if len(history_a) >= 4:
            tables, mass, stats = joint_escape_plan(tuple(history_a[:3]))
            census[stats["status"]] += 1
            if tables:
                if stats["gain"] < 0:
                    raise AssertionError("negative exact conditional update")
                gains.append(100*stats["gain"]/mass)
                census["changed"] += int(stats["gain"] > 0)
                census["full_traps"] += int(stats["full_single_seat_local_trap"])
                census["strict_pairs"] += int(stats["strict_pair_gain"] > 0)
                census["positive_singles"] += int(stats["positive_singles"] > 0)
                if stats["gain"] > 0:
                    witnesses.setdefault("first_conditional_improvement", seed)
                if stats["full_single_seat_local_trap"]:
                    witnesses.setdefault("first_local_trap", seed)
                if index < audit:
                    residual = [list(hand) for hand in physical]
                    for _before, moves, _after in history_a[:3]:
                        for seat, value in moves:
                            residual[seat].remove(value)
                    for seat in range(6):
                        pair = tuple(sorted(residual[seat]))
                        assert pair in tables[seat] and tables[seat][pair] in pair
        if not prior and revised:
            witnesses.setdefault("rescue", seed)
        if prior and not revised:
            witnesses.setdefault("regression", seed)
        if (index+1) % 50 == 0:
            print("H165_PROGRESS", start, index+1,
                  {k: sum(v) for k,v in outcomes.items()}, dict(census),
                  flush=True)
    rescue, regression, delta, half = paired(outcomes["H126"],
                                              outcomes["H165"])
    result = {"start": start, "count": count,
              "H126_wins": sum(outcomes["H126"]),
              "H165_wins": sum(outcomes["H165"]),
              "rescues": rescue, "regressions": regression,
              "delta_pp": delta, "approx_half95_pp": half,
              "census": dict(census), "witnesses": witnesses,
              "mean_exact_conditional_gain_pp": sum(gains)/len(gains)
                  if gains else 0.0}
    print("H165_JOINT_SIX", result, flush=True)
    return result


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("start", type=int)
    ap.add_argument("count", type=int)
    ap.add_argument("--audit", type=int, default=8)
    args = ap.parse_args()
    cohort(args.start, args.count, args.audit)
