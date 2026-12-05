"""Preregistered FIVE STANDARD public-team holdout (not a development tuner).

Compare exactly TWO frozen policies on identical physical deals:
  incumbent: ConditionedFifth(actual_shield(5))
  challenger: PublicTeamFive("best", 3, "shield")

The latter was selected on independent DEVELOPMENT cohorts 509500000/510500000.
Do not change the policy, starting seeds, sample size, or endpoints after
inspecting holdout results. Every agent still sees only private cards and
attributed public history. Hidden hands are accessed exclusively by auditor.
"""
from collections import Counter
from math import comb
from random import Random
import argparse

from final_round_reservation import independent_replay
from game import deal, play
from last_copy_shield_standard import paired
from policy_conditioned_posterior import ConditionedFifth, actual_shield
from public_team_five import PublicTeamFive, public_team_plan_five


def exact_discordant_p(rescues, regressions):
    n = rescues + regressions
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(rescues, regressions) + 1)) / 2**n)


def cohort(start, count, audit=32):
    baseline = ConditionedFifth(actual_shield(5))
    challenger = PublicTeamFive("best", 3, "shield")
    old, new = bytearray(count), bytearray(count)
    witnesses = {}
    compared = 0
    feasible_prefixes = 0
    for i in range(count):
        seed = start+i
        physical = deal(5, Random(seed))
        original, old_trace = play(physical, baseline, Random(seed+10_000_000),
                                   trace=True, cards_per_turn=1)
        alternative, new_trace = play(physical, challenger, Random(seed+10_000_000),
                                      trace=True, cards_per_turn=1)
        old[i], new[i] = original, alternative
        assert old_trace[:4] == new_trace[:4], ("early prefix changed", seed)
        compared += 1
        if len(old_trace) > 4:
            feasible_prefixes += 1
        if i < audit:
            assert (independent_replay(physical, old_trace)>10) == bool(original), ("old replay",seed)
            assert (independent_replay(physical, new_trace)>10) == bool(alternative), ("new replay",seed)
            for trace in (old_trace,new_trace):
                assert all(tuple(p for p,_ in moves)==tuple(range(5))
                           for _,moves,_ in trace), ("attribution",seed)
            if len(old_trace)>4:
                prefix=old_trace[:4]
                remaining=[list(hand) for hand in physical]
                for _before,moves,_after in prefix:
                    for seat,value in moves:
                        remaining[seat].remove(value)
                tables,mass,(before,after),flips=public_team_plan_five(
                    tuple(prefix),"best",3,"shield")
                assert after>=before, ("nonmonotone objective",seed)
                if not tables:
                    # An already-exhausted target makes victory impossible
                    # after the fixed prefix; the planner deliberately abstains.
                    assert mass==0 and before==after==0, ("abstention",seed)
                else:
                    assert 0<mass<=113400, ("posterior mass",seed)
                    for seat,pair in enumerate(remaining):
                        private=tuple(sorted(pair))
                        assert len(pair)==2 and private in tables[seat], ("support",seed,seat)
                        assert tables[seat][private] in pair, ("private legality",seed,seat)
        if alternative and not original:
            witnesses.setdefault("rescue", seed)
        if original and not alternative:
            witnesses.setdefault("regression", seed)
    r,l,d,h = paired(new,old)
    print("FIVE_PUBLIC_HOLDOUT", "start",start, "n",count,
          "incumbent_wins",sum(old), "challenger_wins",sum(new),
          "rescues",r, "regressions",l,
          "delta_pp",round(d,6),"half95_pp",round(h,6),
          "exact_p",round(exact_discordant_p(r,l),8),
          "paired_prefixes",compared,"reached_endgame",feasible_prefixes,
          "audited",min(audit,count),"first_witnesses",witnesses,flush=True)
    return old,new


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=32)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
