"""H163: exact original-deal posterior entropy of SIX STANDARD openings.

Auditor only. Never passes opponent hands into a live policy.
Entropy is over attributed rank-worlds of six residual two-card hands,
weighted by counts of compatible ORIGINAL 30-card labeled deals.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from math import factorial, log2, prod, sqrt
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from final_round_reservation import independent_replay
from game import deal, play
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h153_duplicate_reserve import DuplicateReserveFanout
from h155_reserve_six import H155ReserveSix
from h122_physical_posterior_six import CorrectedTeamSix
from standard_champions import pre_h126_six

CAP = 10000
REFERENCES = {
    "H126": pre_h126_six,
    "H155": lambda: DuplicateReserveFanout(6, "reserve_pair_crowded"),
}
LIVE = {
    "H126": lambda: CorrectedTeamSix(10000, False, 2),
    "H155": lambda: H155ReserveSix("reserve_pair_crowded", 10000, 2),
}


@lru_cache(maxsize=384)
def entropy_profile(public, name, cap=CAP):
    """Public-only posterior, independent of the actual physical deal."""
    if name not in REFERENCES or cap < 1:
        raise ValueError("registered SIX opening and positive cap required")
    public = tuple(public)
    if len(public) != 3 or any(tuple(p for p, _ in moves) != tuple(range(6))
                               for _, moves, _ in public):
        raise ValueError("exactly three attributable SIX one-card rounds")
    target = public[-1][2]
    used = Counter(v for _, moves, _ in public for _, v in moves)
    left = tuple(3 - used[v] for v in range(1, 11))
    if min(left) < 0 or sum(left) != 12:
        raise ValueError("invalid physical remainder")
    if target > 10:
        return {"status": "won", "worlds": 0}
    if any(left[v-1] == 0 for v in range(target, 11)):
        return {"status": "dead", "worlds": 0}
    choices = candidate_pairs([v for v in range(1, 11)
                               for _ in range(left[v-1])])
    reference = REFERENCES[name]()
    options = tuple(tuple(pair for pair in choices
                          if prior_play_compatible(reference, pair, public, seat))
                    for seat in range(6))
    if any(not x for x in options):
        raise AssertionError("physical true opening has no local support")
    played = [Counter(v for _, moves, _ in public for p, v in moves if p == seat)
              for seat in range(6)]
    denominator = tuple(tuple(prod(
        factorial(played[seat][v] + pair.count(v)) for v in range(1, 11))
        for pair in options[seat]) for seat in range(6))

    @lru_cache(maxsize=None)
    def number(seat, available):
        if seat == 6:
            return int(not any(available))
        total = 0
        for pair in options[seat]:
            a, b = pair[0]-1, pair[1]-1
            if available[a] < (2 if a == b else 1) or available[b] == 0:
                continue
            nxt = list(available)
            nxt[a] -= 1
            nxt[b] -= 1
            total += number(seat+1, tuple(nxt))
        return total

    worlds = number(0, left)
    if not worlds:
        raise AssertionError("observed legal opening excluded from rank worlds")
    if worlds > cap:
        return {"status": "over_cap", "worlds": worlds}
    marginal_mass = [defaultdict(int) for _ in range(6)]
    marginal_wlog = [defaultdict(float) for _ in range(6)]
    selected = [None] * 6
    total_mass = 0
    total_wlog = 0.0
    enumerated = 0

    def visit(seat, available, denom):
        nonlocal total_mass, total_wlog, enumerated
        if seat == 6:
            if any(available):
                raise AssertionError("unallocated card copies")
            if 6**10 % denom:
                raise AssertionError("labeled-deal multiplicity not integer")
            w = (6**10) // denom
            wl = w * log2(w)
            total_mass += w
            total_wlog += wl
            enumerated += 1
            for p, pair in enumerate(selected):
                marginal_mass[p][pair] += w
                marginal_wlog[p][pair] += wl
            return
        for idx, pair in enumerate(options[seat]):
            a, b = pair[0]-1, pair[1]-1
            if available[a] < (2 if a == b else 1) or available[b] == 0:
                continue
            nxt = list(available)
            nxt[a] -= 1
            nxt[b] -= 1
            selected[seat] = pair
            visit(seat+1, tuple(nxt), denom * denominator[seat][idx])

    visit(0, left, 1)
    if enumerated != worlds or total_mass <= 0:
        raise AssertionError("enumerated world count/mass disagreement")
    if total_mass > factorial(30)//factorial(5)**6:
        raise AssertionError("posterior exceeds original labeled-deal space")
    hworld = log2(total_mass) - total_wlog / total_mass
    mean_private = []
    for p in range(6):
        assert sum(marginal_mass[p].values()) == total_mass
        hown = log2(total_mass) - sum(
            w*log2(w) for w in marginal_mass[p].values())/total_mass
        mean_private.append(hworld - hown)
    return {"status": "measured", "worlds": worlds, "mass": total_mass,
            "world_entropy": hworld, "private_mean": tuple(mean_private),
            "marginal_mass": tuple(dict(x) for x in marginal_mass),
            "marginal_wlog": tuple(dict(x) for x in marginal_wlog)}


def private_entropy(profile, seat, own_pair):
    """Entropy of other five residual pairs given own pair and public."""
    if profile["status"] != "measured" or seat not in range(6):
        raise ValueError("requires measured public belief and valid seat")
    pair = tuple(sorted(own_pair))
    mass = profile["marginal_mass"][seat].get(pair, 0)
    if not mass:
        raise AssertionError("actual private pair not in public support")
    value = log2(mass) - profile["marginal_wlog"][seat][pair] / mass
    if not -1e-8 <= value <= log2(profile["worlds"])+1e-8:
        raise AssertionError("invalid conditional Shannon entropy")
    return max(0., value)


def inspect_deal(seed, audit=False):
    hands = deal(6, Random(seed))
    if tuple(map(len, hands)) != (5,)*6:
        raise AssertionError("wrong physical SIX deal")
    results = {}
    for name, ref_factory in REFERENCES.items():
        target, prefix, residual = opening_only(hands, 6, ref_factory())
        if audit:
            won, transcript = play(hands, LIVE[name](), Random(seed+10000000),
                                   trace=True, cards_per_turn=1)
            if tuple(transcript[:len(prefix)]) != prefix:
                raise AssertionError("changed opening not source-identical")
            assert (independent_replay(hands, transcript)>10) == won
        feasible = omniscient_two_rounds(target, residual)
        dead = fatal_public_rank(target, prefix)
        assert not (dead and feasible)
        if target > 10:
            results[name] = {"status": "won", "feasible": True}
            continue
        profile = entropy_profile(prefix, name)
        info = {"status": profile["status"], "feasible": feasible,
                "target": target, "worlds": profile["worlds"]}
        if profile["status"] == "measured":
            per_seat = tuple(private_entropy(profile, seat, residual[seat])
                             for seat in range(6))
            info.update(public_bits=profile["world_entropy"],
                        private_bits=sum(per_seat)/6,
                        marginal_expected_bits=sum(profile["private_mean"])/6)
        results[name] = info
    return results


def cohort(start, count, audit=8):
    if count < 2 or audit < 0 or audit > count:
        raise ValueError("positive independent cohort and audit range")
    counts = Counter()
    measurements = {"all": [], "both_feasible": []}
    witnesses = {}
    for i in range(count):
        seed = start+i
        z = inspect_deal(seed, i<audit)
        for name in REFERENCES:
            x = z[name]
            counts[name+"_"+x["status"]] += 1
            counts[name+"_feasible"] += int(x["feasible"])
            if x["status"] == "over_cap":
                counts[name+"_over_cap_world_sum"] += x["worlds"]
            if x["status"] == "measured":
                counts[name+"_private_bits_sum"] += x["private_bits"]
                counts[name+"_public_bits_sum"] += x["public_bits"]
        if all(z[name]["status"] == "measured" for name in REFERENCES):
            diff = z["H155"]["private_bits"] - z["H126"]["private_bits"]
            measurements["all"].append(diff)
            witnesses.setdefault("first_comparable", seed)
            if all(z[name]["feasible"] for name in REFERENCES):
                measurements["both_feasible"].append(diff)
                if diff > 0:
                    witnesses.setdefault("reserve_higher_private_entropy", seed)
                if diff < 0:
                    witnesses.setdefault("reserve_lower_private_entropy", seed)
        if (i+1) % 40 == 0:
            print("H163_PROGRESS", start, i+1, "comparable",
                  len(measurements["all"]), "both_feasible",
                  len(measurements["both_feasible"]), flush=True)
    summaries = {}
    for group, differences in measurements.items():
        n = len(differences)
        mean = sum(differences)/n if n else None
        half = (1.96*sqrt((sum((d-mean)**2 for d in differences)/(n-1))/n)
                if n > 1 else None)
        summaries[group] = {"n": n, "H155_minus_H126_bits": mean,
                            "approx_half95_bits": half,
                            "positive": sum(d > 0 for d in differences),
                            "negative": sum(d < 0 for d in differences)}
    print("H163_ENTROPY", start, count, "counts", dict(counts),
          "paired", summaries, "witnesses", witnesses, flush=True)
    return summaries


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=8)
    a = parser.parse_args()
    cohort(a.start, a.count, a.audit)
