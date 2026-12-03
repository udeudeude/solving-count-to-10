"""Frozen independent confirmation of the single-specialist belief policy.

First two held-out cohorts (76100000 and 76200000) were used to select the
specific policy; NONE of these new confirmation seeds were used to tune it.
All plays remain one card per active player, no opponent hidden cards shared.

Run: python -u confirm_bayesian_endgame.py
"""
from bayesian_endgame import champion, BeliefEndgame, cohort, report, paired

def run():
    old = champion()
    policies = {
        "old":old,
        "frozen_target_specialist":BeliefEndgame(
            old, "target", 16, "win", True, 0.0),
        "absence_ablation":BeliefEndgame(
            old, "target", 16, "win", False, 0.0),
    }
    all_observations=[]
    for start, n, label in (
        (76300000, 20000, "frozen confirmation one"),
        (76400000, 20000, "frozen confirmation two"),
    ):
        data=cohort(start,n,policies,audit=100)
        report(label,start,data)
        all_observations.append(data)
    collected = {name:sum((data[name] for data in all_observations),
                          bytearray()) for name in policies}
    print("COMBINED_CONFIRMED",flush=True)
    report("frozen pooled confirmations",76300000,collected)
    print("RESULT",{
        name:{"wins":sum(collected[name]),"deals":len(collected[name]),
              "paired_against_old":paired(collected[name],collected["old"])}
        for name in policies
    },flush=True)

if __name__=="__main__":
    run()
