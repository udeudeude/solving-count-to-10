"""H307 SIX coherent original-deck Bayesian terminal after H295's changed opening.

Only public attributable history and actor's own remaining pair enter live
choices. No real opponents' hands are visible. Uses the verified H117/H122
six-private-pair weighted original 30-card posterior with an H295 reference.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from math import comb
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h295_posterior_repair import H295PosteriorRepair
from h303_terminal_oracle_gap import audit_game
from standard_champions import champion_standard

STARTS = (2406300600, 2407300600)
GAMES = 300
CAP = 10000


@lru_cache(maxsize=128)
def h307_six_plan(public):
    """Public six-seat private pair -> action maps and exact posterior metrics.

    stats are (rank-world-count, H295 weighted wins, optimized weighted wins,
    table flips). The physical initial-deal likelihood is conditioned on
    H295's actual *three* early rounds, not H196's unrelated opening.
    """
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h307_h295", "initial", "portfolio")


class H307ReconditionedSix:
    def __init__(self):
        self.opening = H295PosteriorRepair(6)

    def __call__(self, hand, target, history, seat, rng):
        baseline = self.opening(hand, target, history, seat, rng)
        if len(history) != 3 or len(hand) != 2:
            return baseline
        tables, mass, stats = h307_six_plan(tuple(history))
        if not tables:
            return baseline
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("ACTUAL own pair absent from H295-conditioned posterior",
                                  seat, own))
        move = tables[seat][own]
        if move not in hand:
            raise AssertionError("H307 nonexistent physical chosen card")
        if not 0 <= stats[1] <= stats[2] <= mass:
            raise AssertionError("H307 conditional objective regressed H295")
        return move


def paired_p(rescues, regressions):
    n = rescues + regressions
    return min(1., 2 * sum(comb(n, k) for k in
                          range(min(rescues, regressions)+1))/2**n) if n else 1.


def cohort(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("H307 frozen SIX STANDARD cohort only")
    policies = {"H196": champion_standard(6),
                "H295": H295PosteriorRepair(6),
                "H307": H307ReconditionedSix()}
    totals = Counter()
    examples = {}
    for k in range(games):
        seed = start + k
        hands = deal(6, Random(seed))
        assert tuple(map(len, hands)) == (5,)*6
        assert Counter(v for hand in hands for v in hand) == Counter(
            {v:3 for v in range(1,11)})
        wins, histories = {}, {}
        for name, policy in policies.items():
            won, trace = play(hands, policy, Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            wins[name], histories[name] = won, trace
            totals[name+"_wins"] += int(won)
            if k < audit:
                assert (independent_replay(hands, trace)>10)==won
                for r, (_before,moves,_after) in enumerate(trace):
                    assert tuple(seat for seat,_ in moves)==tuple(range(6))
        assert histories["H295"][:3] == histories["H307"][:3], (
            seed, "H307 altered registered H295 opening")
        if len(histories["H307"]) > 3:
            tables, mass, stats = h307_six_plan(tuple(histories["H307"][:3]))
            totals["posterior_was_eligible"] += int(bool(tables))
            totals["posterior_capped"] += int(
                not tables and stats[0] > CAP)
            if tables:
                n, before, after, flips = stats
                assert 0 <= before <= after <= mass
                totals["strict_expected_improvements"] += int(after>before)
                totals["total_weighted_worlds"] += n
                if k < audit:
                    remaining=[list(hand) for hand in hands]
                    for _before,moves,_after in histories["H307"][:3]:
                        for seat,v in moves:
                            remaining[seat].remove(v)
                    for seat,hand in enumerate(remaining):
                        assert tuple(sorted(hand)) in tables[seat]
            if histories["H295"][3] != histories["H307"][3]:
                totals["changed_fourth_round"] += 1
        bound=audit_game(hands,wins["H307"],histories["H307"],
                         6,independent=False)
        totals["H307_opening_physically_winnable_by_cut"] += int(bound["possible"])
        totals["H307_opening_missing_future_rank_by_cut"] += int(bound["missing"])
        for reference in ("H196","H295"):
            if wins["H307"] and not wins[reference]:
                totals["rescue_vs_"+reference] += 1
                examples.setdefault("rescue_vs_"+reference,seed)
            elif wins[reference] and not wins["H307"]:
                totals["regression_vs_"+reference] += 1
                examples.setdefault("regression_vs_"+reference,seed)
        if (k+1)%50==0:
            print("H307_PROGRESS",start,k+1,flush=True)
    output={"start":start,"games":games,"players":6,
            "counts":dict(sorted(totals.items())),
            "paired_exact_p":{ref:paired_p(totals["rescue_vs_"+ref],
                                           totals["regression_vs_"+ref])
                              for ref in ("H196","H295")},
            "witness_seeds":examples,
            "true_H295_first_three_public_rounds_unchanged":True,
            "virgin_championship_holdouts_used":False,
            "private_hand_only":True}
    print("H307_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=STARTS)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games,a.audit)
