"""H308: paired opening-feasibility crossover at FOUR/FIVE/SIX STANDARD.

The oracle has COMPLETE HANDS after play and is forbidden to live strategies.
This observational experiment uses previously consumed diagnostic cohorts and
cannot be interpreted as an independent champion comparison or promotion.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h303_terminal_oracle_gap import CUT, audit_game
from standard_champions import champion_standard

STARTS = {
    4: (2304300400, 2305300400),
    5: (2304300500, 2305300500),
    6: (2406300600, 2407300600),
}
GAMES = 300
SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}


def alternative(players):
    if players == 4:
        from h295_posterior_repair import H295PosteriorRepair
        return H295PosteriorRepair(4), "H295"
    if players == 5:
        from h302_reconditioned_five import H302ReconditionedFive
        return H302ReconditionedFive(), "H302"
    if players == 6:
        from h307_reconditioned_six import H307ReconditionedSix
        return H307ReconditionedSix(), "H307"
    raise ValueError("Only original FOUR/FIVE/SIX STANDARD")


def paired_exact_p(rescues, regressions):
    n = rescues + regressions
    return min(1., 2 * sum(comb(n, k) for k in
                        range(min(rescues, regressions) + 1)) / 2 ** n) if n else 1.


def summarize_one(hands, policies, players, audit=True):
    """Live policy stage, followed strictly by retrospective omniscient stage."""
    results = {}
    for name, policy in policies.items():
        won, history = play(hands, policy, Random(991600),
                            cards_per_turn=1, trace=True)
        if audit:
            assert (independent_replay(hands, history) > 10) == won
            for j, (_before, moves, _after) in enumerate(history):
                assert tuple(seat for seat, _ in moves) == tuple(
                    s for s, hand in enumerate(hands) if len(hand) > j)
        # Crucial anti-leakage boundary: the true hands enter ONLY after the
        # complete original game, never inside either live policy.
        oracle = audit_game(hands, won, history, players, independent=audit)
        results[name] = (bool(won), bool(oracle["possible"]),
                         bool(oracle["missing"]), history)
    return results


def crossover_counts(results, players):
    """Exact matched-deal 2x2 feasibility and outcome decomposition."""
    bw, bf, bm, _ = results["champion"]
    aw, af, am, _ = results["alternative"]
    assert not bw or bf
    assert not aw or af
    c = Counter()
    c["champion_wins"] += int(bw)
    c["alternative_wins"] += int(aw)
    c["champion_feasible_at_cut"] += int(bf)
    c["alternative_feasible_at_cut"] += int(af)
    c["both_feasible"] += int(bf and af)
    c["champion_only_feasible"] += int(bf and not af)
    c["alternative_only_feasible"] += int(af and not bf)
    c["neither_feasible"] += int(not bf and not af)
    c["either_feasible_oracle"] += int(bf or af)
    c["champion_missing_future_rank"] += int(bm)
    c["alternative_missing_future_rank"] += int(am)
    c["champion_missed_feasible_suffix"] += int(bf and not bw)
    c["alternative_missed_feasible_suffix"] += int(af and not aw)
    c["both_win"] += int(bw and aw)
    c["neither_win"] += int(not bw and not aw)
    c["alternative_rescue"] += int(aw and not bw)
    c["alternative_regression"] += int(bw and not aw)
    c["rescue_champion_opening_impossible"] += int(aw and not bf)
    c["rescue_champion_opening_feasible"] += int(aw and bf and not bw)
    c["regression_alternative_opening_impossible"] += int(bw and not af)
    c["regression_alternative_opening_feasible"] += int(bw and af and not aw)
    c["different_public_prefix"] += int(
        results["champion"][3][:CUT[players]] !=
        results["alternative"][3][:CUT[players]])
    return c


def cohort(players, start, games=GAMES, audit=GAMES):
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("H308 frozen original diagnostic cohorts only")
    if not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("H308 frozen cohort size")
    alternative_policy, alt_label = alternative(players)
    policies = {"champion": champion_standard(players),
                "alternative": alternative_policy}
    totals = Counter()
    examples = {}
    for k in range(games):
        seed = start + k
        hands = deal(players, Random(seed))
        assert tuple(map(len, hands)) == SIZES[players]
        assert Counter(v for h in hands for v in h) == Counter({v: 3 for v in range(1, 11)})
        outcomes = summarize_one(hands, policies, players, k < audit)
        b = crossover_counts(outcomes, players)
        totals.update(b)
        for category in ("champion_only_feasible", "alternative_only_feasible",
                         "both_feasible", "neither_feasible", "alternative_rescue",
                         "alternative_regression", "rescue_champion_opening_impossible",
                         "regression_alternative_opening_impossible"):
            if b[category]:
                examples.setdefault(category, seed)
        if (k + 1) % 50 == 0:
            print("H308_PROGRESS", players, start, k + 1, flush=True)
    assert totals["both_feasible"] + totals["champion_only_feasible"] + totals["alternative_only_feasible"] + totals["neither_feasible"] == games
    assert totals["alternative_only_feasible"] + totals["both_feasible"] == totals["alternative_feasible_at_cut"]
    assert totals["alternative_rescue"] - totals["alternative_regression"] == totals["alternative_wins"] - totals["champion_wins"]
    result = {"players": players, "start": start, "games": games,
              "champion": {4: "H262", 5: "H216", 6: "H196"}[players],
              "alternative": alt_label,
              "counts": dict(sorted(totals.items())),
              "paired_exact_p": paired_exact_p(totals["alternative_rescue"],
                                                totals["alternative_regression"]),
              "examples": examples,
              "retrospective_forbidden_hindsight_only": True,
              "holdouts_consumed": False,
              "previously_used_diagnostic_seeds": True,
              "one_card_per_active_player": True}
    print("H308_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4, 5, 6))
    p.add_argument("start", type=int)
    p.add_argument("games", nargs="?", type=int, default=GAMES)
    p.add_argument("--audit", type=int, default=GAMES)
    a = p.parse_args()
    cohort(a.players, a.start, a.games, a.audit)
