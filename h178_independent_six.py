"""H178: untouched, frozen independent confirmation of H176 SIX.

Use ONLY the two H176 preregistered 4000-deal ranges. Never select a new
opening or tune the endgame on these deals. The analytic function compares
paired original-game victories; feasibility is a separate oracle audit.
"""
import argparse
import json
from math import comb

from h176_selective_six import cohort


BLOCKS = (983600000, 984600000)
COUNT = 4000


def exact_p(rescues, regressions):
    discordant = rescues+regressions
    if not discordant:
        return 1.0
    return min(1.0, 2*sum(comb(discordant,k)
                        for k in range(min(rescues,regressions)+1))
               / (2**discordant))


def block(start, audit=5):
    if start not in BLOCKS:
        raise ValueError("Only the two prospectively frozen blocks are valid")
    wins, feasible = cohort(start, COUNT, audit)
    champion = wins["champion"]
    exact = wins["selected_exact"]
    plain = wins["selected_plain"]
    rescues = sum(a and not b for a,b in zip(exact,champion))
    regressions = sum(b and not a for a,b in zip(exact,champion))
    assert sum(exact)-sum(champion) == rescues-regressions
    f0=sum(feasible["champion"])
    f1=sum(feasible["selected_exact"])
    assert f1 == sum(feasible["selected_plain"])
    results = dict(seed_start=start,n=COUNT,
                   champion_wins=sum(champion),
                   selective_plain_wins=sum(plain),
                   selective_exact_wins=sum(exact),
                   champion_physical=f0,selective_physical=f1,
                   rescues=rescues,regressions=regressions,
                   exact_p_two_sided=exact_p(rescues,regressions),
                   net_victory_gain=sum(exact)-sum(champion),
                   net_physical_gain=f1-f0,
                   net_conversion_gain=(sum(exact)-sum(champion))-(f1-f0))
    print("H178_INDEPENDENT",json.dumps(results,sort_keys=True),flush=True)
    with open("h178_block_%d.json" % start,"w",encoding="utf8") as out:
        json.dump(results,out,sort_keys=True,indent=2)
    return results


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=BLOCKS)
    p.add_argument("--audit",type=int,default=5)
    args=p.parse_args()
    block(args.start,args.audit)
