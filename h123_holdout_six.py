"""H123 prospective SIX STANDARD independent physical holdout.

Frozen before opening holdout seeds: H116 vs two no-signal cap10k planners,
one H121 historical residual-weight scheme and one H122 corrected
ORIGINAL-deal-weight scheme. Neither challenger sees opponents' real hands.
"""
from collections import Counter
from math import comb
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h121_h116_ablation_six import H121ExactChampionSix
from h122_physical_posterior_six import CorrectedTeamSix
from last_copy_shield_standard import paired
from standard_champions import champion_standard


def exact_paired_p(rescues, regressions):
    k = rescues+regressions
    if not k:
        return 1.0
    return min(1.0, 2*sum(comb(k,i) for i in range(min(rescues,regressions)+1))/2**k)


def cohort(start,n,audit=32):
    if n<2:raise ValueError("at least two physical deals")
    arms={
        "h116":champion_standard(6),
        "legacy_unsignaled_10000":H121ExactChampionSix(10000,2),
        "corrected_unsignaled_10000":CorrectedTeamSix(10000,False,2),
    }
    out={key:bytearray(n) for key in arms}
    changed=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        physical=deal(6,Random(seed))
        observations={}
        for name,policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10_000_000),
                           trace=True,cards_per_turn=1)
            out[name][i]=won
            observations[name]=trace
            if i<audit or (name!="h116" and trace!=observations["h116"]):
                assert (independent_replay(physical,trace)>10)==won,(seed,name)
                assert all(tuple(p for p,v in moves)==tuple(range(6))
                           for before,moves,after in trace),(seed,name)
        old=observations["h116"]
        for name in arms:
            if name=="h116":continue
            trace=observations[name]
            assert trace[:3]==old[:3],(seed,name,"not same original opening")
            if trace!=old:changed[name]+=1
            if out[name][i] and not out["h116"][i]:
                witnesses.setdefault((name,"rescue"),seed)
            if out["h116"][i] and not out[name][i]:
                witnesses.setdefault((name,"regression"),seed)
        if len(old)>3 and (i<audit or any(
                observations[name]!=old for name in arms if name!="h116")):
            public=tuple(old[:3])
            remaining=[list(h) for h in physical]
            for _before,moves,_after in public:
                for seat,value in moves:
                    remaining[seat].remove(value)
            for mode,name in (("legacy","legacy_unsignaled_10000"),
                              ("initial","corrected_unsignaled_10000")):
                tables,mass,scores=exact_public_team_plan_six(
                    public,10000,2,"forward","h116",mode)
                assert scores[2]>=scores[1],(seed,name)
                if tables:
                    assert mass>0
                for seat in range(6):
                    pair=tuple(sorted(remaining[seat]))
                    assert len(pair)==2
                    assert prior_play_compatible(champion_standard(6),
                                                 pair,public,seat),(seed,seat)
                    if tables:
                        assert pair in tables[seat],(seed,name,seat)
                        if len(observations[name])>3:
                            action=dict(observations[name][3][1])[seat]
                            assert action==tables[seat][pair],(seed,name,seat)
        if (i+1)%250==0:
            print("H123_PROGRESS",start,i+1,
                  {name:sum(v) for name,v in out.items()},flush=True)
    print("H123_SIX",start,n,"wins",
          {name:sum(v) for name,v in out.items()},
          "changed",dict(changed),
          "witnesses",{str(k):v for k,v in witnesses.items()},
          flush=True)
    for name in ("legacy_unsignaled_10000","corrected_unsignaled_10000"):
        r,l,d,h=paired(out[name],out["h116"])
        print("H123_PAIRED",start,name,"vs_h116","rescues",r,
              "regressions",l,"delta_pp",round(d,6),
              "half95_pp",round(h,6),
              "exact_two_sided_p",round(exact_paired_p(r,l),10),flush=True)
    a,b="corrected_unsignaled_10000","legacy_unsignaled_10000"
    r,l,d,h=paired(out[a],out[b])
    print("H123_CORRECTED_VS_LEGACY",start,"rescues",r,
          "regressions",l,"delta_pp",round(d,6),
          "half95_pp",round(h,6),
          "exact_two_sided_p",round(exact_paired_p(r,l),10),flush=True)
    return out


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=32)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
