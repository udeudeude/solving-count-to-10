"""H226: original-deal, post-hoc Bayesian coverage decomposition for FOUR/FIVE/SIX.

No actual opponent hand is passed to any live strategy. Physical residual hands
enter ONLY the offline ceiling calculation after the entire game is played.
A capped posterior is not proof of an unwinnable position. An extinct future
rank is proof. The distinction matters for allocating research effort.
"""
import argparse
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import omniscient_two_rounds, missing_rank_certificate
from h224_terminal_repair_atlas import residual_after_public
from h220_coherent_guard_four import H220CoherentFour, h220_plan
from h216_five_portfolio import H216FivePortfolio
from h188_count_five import h188_count_five_plan
from h196_bidirectional_six import H196BidirectionalSix
from exact_public_team_six import exact_public_team_plan_six

CUT = {4: 6, 5: 4, 6: 3}
SIZES = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}
CAP = {4: None, 5: 5000, 6: 10000}
STARTS = {4: (1571400000, 1572400000),
          5: (1571500000, 1572500000),
          6: (1571600000, 1572600000)}
COUNT = 250


def frozen_champion(players):
    return {4: H220CoherentFour, 5: H216FivePortfolio,
            6: H196BidirectionalSix}[players]()


def classify_public(players, public):
    """Return (mutually exclusive status, count of compatible rank worlds).

    This classifier sees PUBLIC data only. Extinction is a theorem about the
    already spent three copies; the cap check is a computational limit only.
    """
    if players not in CUT or len(public) != CUT[players]:
        raise ValueError("requires a completed standard opening")
    if any(tuple(s for s, _v in moves) != tuple(range(players))
           for _before, moves, _after in public):
        raise ValueError("non-attributable or incomplete opening")
    target = public[-1][2]
    if target > 10:
        return "early_win", 0
    if missing_rank_certificate(target, public):
        return "rank_extinct", 0
    if players == 4:
        tables, info = h220_plan(tuple(public))
        assert tables and info[0] > 0
        return "eligible", info[0]
    if players == 5:
        tables, mass, info = h188_count_five_plan(
            tuple(public), "count_rotate_certificate", 5000, 2)
    else:
        tables, mass, info = exact_public_team_plan_six(
            tuple(public), 10000, 2, "best", "h116", "initial", "portfolio")
    nworld = info[0]
    if nworld <= 0:
        raise AssertionError(("nonextinct public with no physical support", players))
    if nworld > CAP[players]:
        if tables or mass:
            raise AssertionError("over-cap exact model unexpectedly used")
        return "cap_exceeded", nworld
    if not tables or mass <= 0:
        raise AssertionError("under-cap original-deal posterior absent")
    return "eligible", nworld


def cohort(players, start, count=COUNT):
    if players not in CUT or start not in STARTS[players] or not 2 <= count <= COUNT:
        raise ValueError("registered independent 4/5/6 original-deal blocks only")
    stats = Counter()
    witnesses = {}
    bucket_worlds = Counter()
    for k in range(count):
        seed = start + k
        physical = deal(players, Random(seed))
        assert tuple(map(len, physical)) == SIZES[players]
        actual, trace = play(physical, frozen_champion(players),
                             Random(seed+10000000), trace=True, cards_per_turn=1)
        assert (independent_replay(physical, trace) > 10) == actual
        for r, (_before, moves, _after) in enumerate(trace):
            expected = tuple(i for i, n in enumerate(SIZES[players]) if n > r)
            assert tuple(s for s, _v in moves) == expected, (players, seed, r)
        stats["games"] += 1
        stats["actual_wins"] += int(actual)
        public = trace[:CUT[players]]
        if len(public) < CUT[players]:
            assert actual and trace[-1][2] > 10
            status, worlds = "early_win", 0
            possible = True
        else:
            status, worlds = classify_public(players, public)
            target = public[-1][2]
            if status == "early_win":
                assert actual
                possible = True
            else:
                residual = residual_after_public(physical, public)
                expected_sizes = (2, 2, 1, 1) if players == 4 else (2,)*players
                assert tuple(map(len, residual)) == expected_sizes
                possible = omniscient_two_rounds(target, residual)
                assert not actual or possible
                if status == "rank_extinct":
                    assert not possible, ("false extinction theorem", players, seed)
        stats[status] += 1
        stats[status + "_actual_wins"] += int(actual)
        stats[status + "_physical_possible"] += int(possible)
        stats[status + "_recoverable"] += int(possible and not actual)
        stats["physical_possible"] += int(possible)
        stats["recoverable"] += int(possible and not actual)
        if status in ("eligible", "cap_exceeded"):
            bucket = ("1-100" if worlds <= 100
                      else "101-1000" if worlds <= 1000
                      else "1001-5000" if worlds <= 5000
                      else "5001-10000" if worlds <= 10000
                      else "10001-50000" if worlds <= 50000
                      else ">50000")
            bucket_worlds[status + ":" + bucket] += 1
            stats[status + "_max_worlds"] = max(stats[status+"_max_worlds"], worlds)
        witnesses.setdefault(status, seed)
        if possible and not actual:
            witnesses.setdefault(status + "_recoverable", seed)
        if (k + 1) % 50 == 0:
            print("H226_PROGRESS", players, start, k+1, flush=True)
    assert stats["games"] == sum(stats[s] for s in
         ("early_win", "rank_extinct", "cap_exceeded", "eligible"))
    assert stats["physical_possible"] == stats["actual_wins"] + stats["recoverable"]
    print("H226_COMPLETE", players, start, count,
          "stats", dict(sorted(stats.items())),
          "world_buckets", dict(sorted(bucket_worlds.items())),
          "witnesses", witnesses, flush=True)
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4,5,6))
    parser.add_argument("start", type=int)
    parser.add_argument("count", nargs="?", type=int, default=COUNT)
    args = parser.parse_args()
    cohort(args.players, args.start, args.count)
