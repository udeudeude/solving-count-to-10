"""H164: SIX payoff-relevant hidden-hand ambiguity, NOT generic entropy.

Offline auditor. The live H126/H155 policies never receive real opposing hands.
The public original-deal-weighted posterior and all hypothetical worlds are
constructed from public attributable moves plus each strategy's known opening.
A separate actual-hand auditor is used only to assess physical feasibility.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from math import factorial, prod, sqrt
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h155_reserve_six import reserve_six_plan
from h163_public_entropy_six import REFERENCES, LIVE, entropy_profile, private_entropy

CAP = 10000
NAMES = ("H126", "H155")


def ambiguity_totals(pivots, tables):
    """Exact one-seat value of opponent private information, fixed teammates.

    pivots[(seat, sorted own distinct pair)] = [weighted worlds in which only
    first card wins, weighted worlds in which only second card wins].
    World weights use ORIGINAL labeled initial deals, not residual permutations.
    """
    pivotal = tax = regret = conflict = conflicting_types = 0
    for key, (first, second) in pivots.items():
        if first < 0 or second < 0 or first + second == 0:
            raise ValueError("positive integer pivotal masses required")
        seat, pair = key
        if pair[0] >= pair[1] or len(pair) != 2:
            raise ValueError("distinct ordered private pair required")
        chosen = tables[seat][pair]
        if chosen not in pair:
            raise AssertionError("fixed team plan chooses absent card")
        pivotal += first + second
        tax += min(first, second)
        conflicting_types += int(first > 0 and second > 0)
        if first and second:
            conflict += first + second
        wrong = second if chosen == pair[0] else first
        regret += wrong - min(first, second)
    assert 0 <= 2*tax <= pivotal
    assert regret >= 0
    return {"pivotal": pivotal, "tax": tax, "regret": regret,
            "conflict_pivotal": conflict, "conflicting_types": conflicting_types}


def published_plan(public, name):
    if name == "H126":
        return exact_public_team_plan_six(
            public, CAP, 2, "forward", "h116", "initial")
    if name == "H155":
        return reserve_six_plan(public, "reserve_pair_crowded", CAP, 2)
    raise ValueError("only frozen H126 and H155 supported")


@lru_cache(maxsize=96)
def payoff_profile(public, name):
    """Exact public posterior and exact one-seat payoff ambiguity, no actual deal.

    This is a new independent enumerator; it checks the already published
    team-planner's total posterior mass and its actual weighted win score.
    """
    public = tuple(public)
    if name not in NAMES or len(public) != 3:
        raise ValueError("three rounds and registered SIX opening required")
    if any(tuple(p for p, _ in moves) != tuple(range(6))
           for _before, moves, _after in public):
        raise ValueError("attributable simultaneous one-card history required")
    target = public[-1][2]
    shown = Counter(v for _, moves, _ in public for _, v in moves)
    remaining = tuple(3 - shown[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 12:
        raise ValueError("invalid physical card conservation")
    if target > 10:
        return {"status": "won", "worlds": 0}
    if any(remaining[v-1] == 0 for v in range(target, 11)):
        return {"status": "dead", "worlds": 0}

    tables, reference_mass, stats = published_plan(public, name)
    worlds = stats[0]
    if not tables:
        if worlds <= CAP:
            raise AssertionError("nonfatal under-cap public planner missing")
        return {"status": "over_cap", "worlds": worlds}

    all_pairs = candidate_pairs([v for v in range(1, 11)
                                 for _ in range(remaining[v-1])])
    reference = REFERENCES[name]()
    options = tuple(tuple(pair for pair in all_pairs
                          if prior_play_compatible(reference, pair, public, seat))
                    for seat in range(6))
    if any(not choices for choices in options):
        raise AssertionError("realizable history has no private choices")
    for seat in range(6):
        if set(options[seat]) != set(tables[seat]):
            raise AssertionError("different support from independently coded planner")

    played = tuple(Counter(v for _, moves, _ in public for p, v in moves
                           if p == seat) for seat in range(6))
    denom = tuple(tuple(prod(factorial(played[seat][v] + pair.count(v))
                             for v in range(1, 11))
                        for pair in options[seat])
                  for seat in range(6))
    chosen = [None]*6
    weight_total = expected_score = enumerated = 0
    pivotal_by_pair = defaultdict(lambda: [0, 0])

    @lru_cache(maxsize=90000)
    def winner(actions):
        counts = [0]*10
        for card in actions:
            counts[card-1] += 1
        return int(win_from_fourth(target, tuple(counts), remaining))

    def visit(seat, left, divisor):
        nonlocal weight_total, expected_score, enumerated
        if seat == 6:
            if any(left):
                raise AssertionError("unassigned residual cards")
            if (6**10) % divisor:
                raise AssertionError("nonintegral original labeled-deal mass")
            weight = (6**10)//divisor
            weight_total += weight
            enumerated += 1
            actual = tuple(tables[p][chosen[p]] for p in range(6))
            expected_score += weight*winner(actual)
            for p, pair in enumerate(chosen):
                if pair[0] == pair[1]:
                    continue
                first = list(actual)
                second = list(actual)
                first[p], second[p] = pair
                a = winner(tuple(first))
                b = winner(tuple(second))
                if a != b:
                    pivotal_by_pair[(p, pair)][0 if a else 1] += weight
            return
        for index, pair in enumerate(options[seat]):
            a, b = pair[0]-1, pair[1]-1
            if left[a] < (2 if a == b else 1) or left[b] == 0:
                continue
            following = list(left)
            following[a] -= 1
            following[b] -= 1
            chosen[seat] = pair
            visit(seat+1, tuple(following), divisor*denom[seat][index])

    visit(0, remaining, 1)
    if enumerated != worlds or weight_total != reference_mass:
        raise AssertionError(("independent posterior mass mismatch",
                              name, enumerated, worlds, weight_total,
                              reference_mass))
    if expected_score != stats[2]:
        raise AssertionError(("independent public planner payoff mismatch",
                              name, expected_score, stats[2]))
    if not 0 <= stats[1] <= stats[2] <= reference_mass:
        raise AssertionError("invalid frozen planner conditional scores")
    assert reference_mass <= factorial(30)//factorial(5)**6
    sums = ambiguity_totals(pivotal_by_pair, tables)
    out = {"status": "measured", "worlds": worlds, "mass": reference_mass,
           "expected_win_pp": 100*expected_score/reference_mass,
           "optimized_gain_pp": 100*(stats[2]-stats[1])/reference_mass,
           "table_flips": stats[3]}
    out.update({key+"_pp": 100*value/(6*reference_mass)
                for key, value in sums.items()
                if key in ("tax", "pivotal", "regret", "conflict_pivotal")})
    out["conflicting_types"] = sums["conflicting_types"]
    out["pivotal_mass"] = sums["pivotal"]
    out["tax_mass"] = sums["tax"]
    out["regret_mass"] = sums["regret"]
    assert 0 <= out["tax_pp"] <= out["pivotal_pp"]/2 + 1e-10
    return out


def inspect_deal(seed, audit=False):
    physical = deal(6, Random(seed))
    if tuple(map(len, physical)) != (5,)*6:
        raise AssertionError("wrong SIX original physical deal")
    results = {}
    for name in NAMES:
        policy = LIVE[name]()
        target, public, residual = opening_only(physical, 6, policy)
        feasible = omniscient_two_rounds(target, residual)
        death = fatal_public_rank(target, public)
        if death and feasible:
            raise AssertionError("public fatal certificate wrong")
        win, trace = play(physical, policy, Random(seed+10000000),
                          trace=True, cards_per_turn=1)
        if trace[:len(public)] != public or (win and not feasible):
            raise AssertionError("physical replay or oracle contradiction")
        if audit:
            assert (independent_replay(physical, trace) > 10) == win
            assert all(tuple(p for p, _ in moves) == tuple(range(6))
                       for _, moves, _ in trace)
        rec = {"win": bool(win), "feasible": bool(feasible),
               "dead": bool(death), "target": target}
        if target > 10:
            rec["status"] = "won"
        else:
            profile = payoff_profile(public, name)
            rec.update(profile)
            if profile["status"] == "measured":
                for seat in range(6):
                    actual_pair = tuple(sorted(residual[seat]))
                    if actual_pair not in published_plan(public, name)[0][seat]:
                        raise AssertionError("real private hand excluded from posterior")
        results[name] = rec

    if all(results[name]["status"] == "measured" for name in NAMES):
        # Separate old Shannon implementation cross-checks posterior mass and
        # supplies a quantitative comparison on precisely the same deal.
        for name in NAMES:
            target, public, residual = opening_only(physical, 6, LIVE[name]())
            prior = entropy_profile(public, name)
            if prior["status"] != "measured":
                raise AssertionError("independent Shannon support disagreement")
            if prior["mass"] != results[name]["mass"]:
                raise AssertionError("Shannon and payoff mass disagreement")
            results[name]["private_bits"] = sum(
                private_entropy(prior, seat, residual[seat])
                for seat in range(6))/6
    return results


def paired_summary(deltas):
    n = len(deltas)
    if not n:
        return {"n": 0}
    mean = sum(deltas)/n
    half = (1.96*sqrt(sum((d-mean)**2 for d in deltas)/(n-1)/n)
            if n >= 2 else None)
    return {"n": n, "mean": mean, "approx_half95": half,
            "H155_gt_H126": sum(x > 1e-12 for x in deltas),
            "H155_lt_H126": sum(x < -1e-12 for x in deltas),
            "ties": sum(abs(x) <= 1e-12 for x in deltas)}


def cohort(start, count, audit=8):
    if count < 2 or not 0 <= audit <= count:
        raise ValueError("cohort n>=2 and valid engine audit")
    totals = Counter()
    deltas = {"all_tax_pp": [], "both_feasible_tax_pp": [],
              "both_feasible_private_bits": [],
              "both_feasible_pivotal_pp": [],
              "both_feasible_regret_pp": [],
              "both_feasible_conditional_score_pp": []}
    witnesses = {}
    for i in range(count):
        seed = start+i
        z = inspect_deal(seed, i<audit)
        for name in NAMES:
            for metric in ("win", "feasible", "dead"):
                totals[name+"_"+("public_dead" if metric == "dead" else metric)] += int(z[name][metric])
            totals[name+"_status_"+z[name]["status"]] += 1
            if z[name]["status"] == "measured":
                totals[name+"_tax_pp_sum"] += z[name]["tax_pp"]
                totals[name+"_regret_pp_sum"] += z[name]["regret_pp"]
                totals[name+"_conflicting_types"] += z[name]["conflicting_types"]
        if all(z[name]["status"] == "measured" for name in NAMES):
            old, new = z["H126"], z["H155"]
            delta = new["tax_pp"] - old["tax_pp"]
            deltas["all_tax_pp"].append(delta)
            witnesses.setdefault("first_joint_measured", seed)
            if old["feasible"] and new["feasible"]:
                deltas["both_feasible_tax_pp"].append(delta)
                for k, field in (("both_feasible_private_bits", "private_bits"),
                                 ("both_feasible_pivotal_pp", "pivotal_pp"),
                                 ("both_feasible_regret_pp", "regret_pp"),
                                 ("both_feasible_conditional_score_pp", "expected_win_pp")):
                    deltas[k].append(new[field]-old[field])
                if delta > 1e-12:
                    witnesses.setdefault("H155_higher_information_tax", seed)
                if delta < -1e-12:
                    witnesses.setdefault("H155_lower_information_tax", seed)
        if (i+1) % 40 == 0:
            print("H164_PROGRESS", start, i+1,
                  "wins", totals["H126_win"], totals["H155_win"],
                  "tax_pairs", len(deltas["both_feasible_tax_pp"]), flush=True)
    for name in NAMES:
        assert sum(totals[name+"_status_"+status]
                   for status in ("won", "dead", "over_cap", "measured")) == count
        assert totals[name+"_public_dead"] == totals[name+"_status_dead"]
    result = {k: paired_summary(v) for k,v in deltas.items()}
    print("H164_PAYOFF_INFORMATION", start, count,
          "totals", dict(totals), "paired", result,
          "witnesses", witnesses, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=8)
    a = parser.parse_args()
    cohort(a.start, a.count, a.audit)
