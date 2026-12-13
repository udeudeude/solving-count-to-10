"""H631 independently validate LITERAL TWO H629 original-source job archives.
Every 600 original deal reconstructed for first-row card choices, one-card
per seat, first-rank and future-rank triple diagnostics. Complete-game outcome
bits are independently summed and paired. Full-game replay was verified in
the immutable 3 passing H629 source jobs; this script is an added skeptic.
"""
import json
from collections import Counter
from math import comb
from random import Random
from game import deal
from standard_champions import champion_standard
from h314_six_collision_firewall import H314Opening
from h348_single_nominee_safe_chart_six import H348Opening
from h629_one_nominee_low_six import H629Opening

PATH="H629_CAPTURED_VERIFIED_ORIGINAL.json"
STARTS=(20636060000,20636160000)
ARMS=("H196","H314_low","H348_conserve","H629")
BASES=ARMS[:-1]

def exact_p(r,l):
    m=r+l
    return min(1.0,2*sum(comb(m,j) for j in range(min(r,l)+1))/2**m) if m else 1.0

def independently_reconstruct_first_row(start,games):
    output=Counter()
    policies=dict(H196=champion_standard(6),
                  H314_low=H314Opening("low"),
                  H348_conserve=H348Opening("conserve"),
                  H629=H629Opening())
    for offset in range(games):
        seed=start+offset
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        assert Counter(v for h in hands for v in h)==Counter({v:3 for v in range(1,11)})
        rows={}
        for label,policy in policies.items():
            rng=Random(seed+10000000)
            row=[policy(tuple(h),1,(),seat,rng)
                 for seat,h in enumerate(hands)]
            assert all(type(v) is int and v in hand
                       for v,hand in zip(row,hands))
            rows[label]=row
            c=Counter(row)
            output[label+":rank1_unique"]+=int(c[1]==1)
            output[label+":rank1_collided"]+=int(c[1]>=2)
            output[label+":rank1_extinct"]+=int(c[1]==3)
            output[label+":future_rank_extinct"]+=int(
                any(c[v]==3 for v in range(2,11)))
            n=1
            while c[n]==1:n+=1
            output[label+":first_chain_through2"]+=int(n>=3)
        old,new=rows["H314_low"],rows["H629"]
        differences=[i for i in range(6) if old[i]!=new[i]]
        assert all(i==3 and hands[i].count(1)==1 for i in differences)
        output["H629:nominee_3_changed"]+=int(bool(differences))
        # H630 pointwise theorem, stronger than equality of sampled means.
        self_old=sum(x==1 for x in old)==1
        self_new=sum(x==1 for x in new)==1
        assert (self_old!=self_new)==bool(differences)
    return output

def verify(data):
    assert data["study"]=="H629" and data["original_run_id"]==49103960237
    assert data["source_jobs"]==[151048199440,151048199219]
    blocks=data["blocks"]
    assert len(blocks)==2 and tuple(x["start"] for x in blocks)==STARTS
    pooled={name:0 for name in ARMS}
    rescued=Counter();lost=Counter();stats=Counter()
    for b in blocks:
        n=b["games"];start=b["start"]
        assert n==300 and b["players"]==6
        assert b["original_deck_independent_full_replay"]
        assert b["posterior_reconditioned_on_new_opening"]
        assert b["holdouts_used"] is False
        flags={name:bytes.fromhex(b["flags_hex"][name]) for name in ARMS}
        assert set(b["flags_hex"])==set(ARMS)
        for name,arr in flags.items():
            assert len(arr)==n and all(c in (0,1) for c in arr)
            assert sum(arr)==b["wins"][name],(start,name)
            pooled[name]+=sum(arr)
        for label in BASES:
            r=sum(x and not y for x,y in zip(flags["H629"],flags[label]))
            l=sum(y and not x for x,y in zip(flags["H629"],flags[label]))
            ref=b["paired_H629_vs"][label]
            assert (r,l)==(ref["rescues"],ref["regressions"]),(start,label)
            assert abs(exact_p(r,l)-ref["exact_two_sided_p"])<1e-12
            assert abs(100*(r-l)/n-ref["delta_pp"])<1e-12
            rescued[label]+=r;lost[label]+=l
        independent=independently_reconstruct_first_row(start,n)
        for name,value in independent.items():
            assert value==b["stats"][name],(start,name,value,b["stats"][name])
        s=b["stats"]
        assert s["H629:rank1_extinct"]==0
        assert s["H629:rank1_unique"]==s["H348_conserve:rank1_unique"]
        assert s["H629:rank1_collided"]==s["H348_conserve:rank1_collided"]
        changed=s["H629:nominee_3_changed"]
        delta=s["H629:rank1_unique"]-s["H314_low:rank1_unique"]
        assert changed>=abs(delta) and (changed+delta)%2==0
        rescued_first=(changed+delta)//2
        lost_first=(changed-delta)//2
        assert rescued_first+lost_first==changed
        assert s["H314_low:rank1_collided"]-s["H629:rank1_collided"]==rescued_first
        stats["rank1_first_rescues"]+=rescued_first
        stats["rank1_first_regressions"]+=lost_first
        stats["role_changes"]+=changed
        for arm in ARMS:
            for key in ("rank1_unique","rank1_collided","rank1_extinct",
                        "future_rank_extinct","first_chain_through2"):
                stats[arm+":"+key]+=s[arm+":"+key]
        stats["H629:eligible_terminal"]+=s["H629:eligible_terminal"]
        stats["H629:capped"]+=s["H629:capped"]
    pairs={label:dict(rescues=rescued[label],regressions=lost[label],
                      exact_two_sided_p=exact_p(rescued[label],lost[label]))
           for label in BASES}
    return dict(original_games=600,complete_game_replays_in_source=2400,
                pooled_wins=pooled,paired_H629_vs=pairs,
                pooled_first_row_stats=dict(stats),
                all_original_first_rows_independently_reconstructed=True,
                all_four_outcome_flag_streams_verified=True,
                H630_pointwise_switch_identity_verified=True,
                championship_holdouts_used=False)

if __name__=="__main__":
    with open(PATH,"r",encoding="utf-8") as f:data=json.load(f)
    out=verify(data)
    print("H631_VERIFIED",json.dumps(out,sort_keys=True),flush=True)
