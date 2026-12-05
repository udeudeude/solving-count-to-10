"""H125 prospective TWO independent 3000-deal FIVE STANDARD holdouts.

One frozen candidate against original H75. No hidden-hand access.
"""
from math import comb
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from policy_conditioned_posterior import actual_shield
from standard_champions import champion_standard
from h124_correct_five import CorrectedChampionFive, corrected_public_team_five
from last_copy_shield_standard import paired


def exact_sign_p(a,b):
    n=a+b
    return min(1.0,2*sum(comb(n,i) for i in range(min(a,b)+1))/2**n) if n else 1.0


def cohort(start,n,audit=48):
    if n<2:raise ValueError("at least two paired games")
    strategies={"h75":champion_standard(5),
                "corrected":CorrectedChampionFive(2)}
    out={key:bytearray(n) for key in strategies}
    touched=0
    witness={}
    for k in range(n):
        seed=start+k
        original=deal(5,Random(seed))
        traces={}
        for name,policy in strategies.items():
            won,trace=play(original,policy,Random(seed+10_000_000),
                           cards_per_turn=1,trace=True)
            traces[name]=trace
            out[name][k]=won
            if k<audit or name=="corrected" and trace!=traces["h75"]:
                assert (independent_replay(original,trace)>10)==won,(seed,name)
                assert all(tuple(p for p,v in moves)==tuple(range(5))
                           for before,moves,after in trace),(seed,name)
        a,b=traces["h75"],traces["corrected"]
        assert a[:4]==b[:4],(seed,"changed opening")
        if a!=b:
            touched+=1
            public=a[:4]
            tables,mass,scores=corrected_public_team_five(public,2)
            assert scores[1]>=scores[0],(seed,"conditional score regression")
            if tables:
                remaining=[list(h) for h in original]
                for _t,moves,_after in public:
                    for p,v in moves:remaining[p].remove(v)
                actual=dict(b[4][1])
                for p,hand in enumerate(remaining):
                    pair=tuple(sorted(hand))
                    assert len(pair)==2
                    assert prior_play_compatible(actual_shield(5),pair,public,p)
                    assert pair in tables[p] and actual[p]==tables[p][pair],(seed,p)
        if out["corrected"][k] and not out["h75"][k]:
            witness.setdefault("first_rescue",seed)
        if out["h75"][k] and not out["corrected"][k]:
            witness.setdefault("first_regression",seed)
        if (k+1)%250==0:
            print("H125_PROGRESS",start,k+1,
                  {x:sum(y) for x,y in out.items()},flush=True)
    r,l,d,h=paired(out["corrected"],out["h75"])
    print("H125_FIVE",start,n,"wins",{x:sum(y) for x,y in out.items()},
          "rescues",r,"regressions",l,"delta_pp",round(d,6),
          "half95_pp",round(h,6),"exact_p",round(exact_sign_p(r,l),9),
          "changed_games",touched,"witnesses",witness,flush=True)
    return out


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=48)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
