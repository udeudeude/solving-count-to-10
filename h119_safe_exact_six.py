"""H119: compose exact public SIX coordination with a pointwise-safe certificate.

The H110 zero-support shield may wrap *any* terminal base policy. In
particular, it cannot forfeit a physically winning game of the exact H117
team planner. All live decisions use only own hand, public attributable
history, and the prearranged protocol; exhaustive full-hand auditing is offline.
"""
from collections import Counter
from random import Random

from anonymous_terminal_standard import AnonymousTerminal, anonymous_scores
from exact_public_team_six import ExactPublicTeamSix
from final_round_reservation import independent_replay
from game import deal, play
from last_copy_shield_standard import paired
from standard_champions import champion_standard, pre_h116_six
from zero_certificate_standard import physical_fixed_action_impossible


def policies():
    exact = ExactPublicTeamSix(10000, 2, "forward")
    return {
        "old_shield": pre_h116_six(),
        "h116_champion": champion_standard(6),
        "h118_exact": exact,
        "h119_certified_exact": AnonymousTerminal(6, exact, "all", 0, True),
    }


def cohort(start, count, audit=24):
    if count < 2: raise ValueError("at least two paired physical games")
    arms = policies()
    results = {name: bytearray(count) for name in arms}
    changes = Counter()
    witnesses = {}
    for k in range(count):
        seed = start + k
        physical = deal(6, Random(seed))
        histories = {}
        for name,policy in arms.items():
            win,history = play(physical, policy, Random(seed+10_000_000),
                                trace=True, cards_per_turn=1)
            results[name][k] = win
            histories[name] = history
            if k < audit:
                assert (independent_replay(physical, history) > 10) == win
                assert all(tuple(p for p,_v in moves) == tuple(range(6))
                           for _before,moves,_after in history)
        assert all(histories[name][:3] == histories["old_shield"][:3]
                   for name in arms), seed
        # Exact H110 theorem: certified override cannot destroy an exact-team
        # victory, even though exact-team itself can regress vs shield.
        assert not (results["h118_exact"][k] and
                    not results["h119_certified_exact"][k]), seed
        assert not (results["old_shield"][k] and
                    not results["h116_champion"][k]), seed
        for name in ("h116_champion", "h118_exact", "h119_certified_exact"):
            if results[name][k] and not results["old_shield"][k]:
                witnesses.setdefault((name,"rescued_old"),seed)
            if results["old_shield"][k] and not results[name][k]:
                witnesses.setdefault((name,"regressed_old"),seed)
        if histories["h118_exact"] == histories["h119_certified_exact"]:
            continue
        changes["changed_deals"] += 1
        witnesses.setdefault(("h119_certified_exact","changed"), seed)
        exact_hist = histories["h118_exact"]
        filtered_hist = histories["h119_certified_exact"]
        assert (independent_replay(physical, exact_hist)>10) == results["h118_exact"][k]
        assert (independent_replay(physical, filtered_hist)>10) == results["h119_certified_exact"][k]
        prefix = exact_hist[:3]
        left = [list(h) for h in physical]
        for _before,moves,_after in prefix:
            for p,v in moves:left[p].remove(v)
        old_actions = dict(exact_hist[3][1])
        new_actions = dict(filtered_hist[3][1])
        for p,old_rank in old_actions.items():
            if new_actions[p] == old_rank:continue
            score,_norm = anonymous_scores(
                6, tuple(sorted(left[p])), prefix[-1][2], prefix)
            assert dict(score)[old_rank] == 0
            assert dict(score)[new_actions[p]] > 0
            assert physical_fixed_action_impossible(physical,prefix,p,old_rank)
            changes["certified_overrides"] += 1
    print("H119_SIX", start, count,
          "wins", {name:sum(x) for name,x in results.items()},
          "certificates", dict(changes), "witnesses",
          {str(k):v for k,v in witnesses.items()}, flush=True)
    for name in ("h116_champion","h118_exact","h119_certified_exact"):
        rescues,regressions,delta,half = paired(results[name],results["old_shield"])
        print("H119_PAIRED",name,"vs old",rescues,regressions,
              "delta_pp",round(delta,6),"half95_pp",round(half,6),flush=True)
    r,l,d,h = paired(results["h119_certified_exact"],results["h116_champion"])
    print("H119_PAIRED certified_exact vs H116 champion",r,l,
          "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return results


if __name__ == "__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("count",type=int)
    ap.add_argument("--audit",type=int,default=24)
    args=ap.parse_args()
    cohort(args.start,args.count,args.audit)
