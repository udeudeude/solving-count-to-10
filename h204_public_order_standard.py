"""H204: human-computable highest/lowest public collateral signals.

All feature selection frozen from PRIOR H203 developmental evidence;
validation and physical cohorts are NEW, untouched seed blocks.
The live policies reuse H203's original-game legal adaptive behavior, but
their codebook is a simple publicly agreed ordering of revealed ranks.
"""
import argparse
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h186_count_certificate_standard import (
    SIZES, CHARTERS, CountCertificateCharter,
)
from h202_zero_claim_rescue_standard import (
    H202ZeroClaimCharter, SCHEDULE, paired_p,
)
from h203_passive_collateral_standard import (
    H203PassiveCollateral, public_first_round, zero_claim_world,
    public_claimant, predeal_model, outside,
)
from standard_champions import champion_standard

VALIDATION_STARTS = {
    5:(1161500000,1162500000),
    6:(1161600000,1162600000),
}
PHYSICAL_STARTS = {
    4:(1163400000,1164400000),
    5:(1163500000,1164500000),
    6:(1163600000,1164600000),
}


def simple_model(players, mode):
    if players not in SIZES or mode not in ("highest", "lowest"):
        raise ValueError("FOUR/FIVE/SIX, highest/lowest")
    sign = 1 if mode == "highest" else -1
    return {(seat,value): sign*value
            for seat in outside(players) for value in range(2,11)}


def policies(players):
    fixed = H202ZeroClaimCharter(players)
    return {
        "champion": champion_standard(players),
        "rotating": CountCertificateCharter(players,"count_rotate_certificate"),
        "fixed": fixed,
        "highest": H203PassiveCollateral(players, simple_model(players, "highest")),
        "lowest": H203PassiveCollateral(players, simple_model(players, "lowest")),
        "trained": H203PassiveCollateral(
            players, predeal_model(players) if players in (5,6) else None),
    }


def validation(players, start, n=40000):
    if players not in (5,6):
        raise ValueError("only 5/6 can have an uncertain zero-claim candidate")
    refs = CountCertificateCharter(players, "count_rotate_certificate")
    models = {kind:simple_model(players,kind) for kind in ("highest","lowest")}
    models["trained"] = predeal_model(players)
    statistics = Counter()
    witnesses = {}
    for k in range(n):
        seed = start + k
        hands = deal(players,Random(seed))
        moves = public_first_round(hands,refs)
        if not zero_claim_world(hands,moves,players):
            continue
        statistics["zero_worlds"] += 1
        choices = {"fixed":SCHEDULE[players][0]}
        choices.update({kind:public_claimant(players,moves,model)
                        for kind,model in models.items()})
        hits = {kind:int(1 in hands[seat]) for kind,seat in choices.items()}
        for kind,hit in hits.items():
            statistics[(kind,"correct")] += hit
        for kind in models:
            statistics[(kind,"changed_from_fixed")] += (
                choices[kind]!=choices["fixed"])
            for ctrl in ("fixed","trained"):
                if kind==ctrl:
                    continue
                diff = hits[kind]-hits[ctrl]
                if diff>0:
                    statistics[(kind,ctrl,"rescues")] += 1
                    witnesses.setdefault((kind,ctrl,"rescue"),seed)
                elif diff<0:
                    statistics[(kind,ctrl,"losses")] += 1
                    witnesses.setdefault((kind,ctrl,"loss"),seed)
    zeros=statistics["zero_worlds"]
    print("H204_PUBLIC_HOLDOUT",players,start,n,"zeros",zeros,
          "accuracies",{kind:(
              statistics[(kind,"correct")],
              100*statistics[(kind,"correct")]/zeros)
              for kind in ("fixed","highest","lowest","trained")},
          "witnesses",{str(k):v for k,v in witnesses.items()},flush=True)
    for kind,ctrl in (
        ("highest","fixed"),("highest","trained"),
        ("lowest","fixed"),("lowest","trained"),
        ("trained","fixed"),
    ):
        r=statistics[(kind,ctrl,"rescues")]
        l=statistics[(kind,ctrl,"losses")]
        print("H204_PUBLIC_PAIRED",players,start,n,
              kind,"vs",ctrl,"rescues",r,"losses",l,
              "delta_overall_pp",100*(r-l)/n,
              "exact_p",paired_p(r,l),flush=True)
    return statistics


def physical(players,start,n=1000,audit=5):
    arms=policies(players)
    feasible={kind:bytearray(n) for kind in arms}
    stats=Counter()
    witnesses={}
    for k in range(n):
        seed=start+k
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==SIZES[players]
        openings={}
        for name,rule in arms.items():
            target,history,residual=opening_only(hands,players,rule)
            yes=omniscient_two_rounds(target,residual)
            assert not fatal_public_rank(target,history) or not yes
            feasible[name][k]=int(yes)
            openings[name]=history
            stats[(name,"advanced_by_second")]+=int(
                any(after>1 for _b,_m,after in history[:2]))
            if k<audit:
                won,trace=play(hands,rule,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                assert trace[:len(history)]==history
                assert (independent_replay(hands,trace)>10)==won
                assert not won or yes
        assert all(openings[mode][0]==openings["fixed"][0]
                   for mode in ("highest","lowest","trained"))
        for mode in ("highest","lowest","trained"):
            stats[(mode,"changed_openings")]+=openings[mode]!=openings["fixed"]
            for ctrl in ("fixed","rotating","champion"):
                if feasible[mode][k] and not feasible[ctrl][k]:
                    witnesses.setdefault((mode,ctrl,"rescue"),seed)
                if feasible[ctrl][k] and not feasible[mode][k]:
                    witnesses.setdefault((mode,ctrl,"loss"),seed)
        if (k+1)%500==0:
            print("H204_PHYSICAL_PROGRESS",players,start,k+1,flush=True)
    print("H204_PHYSICAL",players,start,n,"feasible",
          {kind:sum(x) for kind,x in feasible.items()},
          "progress",{str(k):v for k,v in stats.items()},
          "witnesses",{str(k):v for k,v in witnesses.items()},flush=True)
    for mode in ("highest","lowest","trained"):
        for ctrl in ("fixed","rotating","champion","trained"):
            if mode==ctrl:
                continue
            r=sum(a and not b for a,b in zip(feasible[mode],feasible[ctrl]))
            l=sum(b and not a for a,b in zip(feasible[mode],feasible[ctrl]))
            print("H204_PHYSICAL_PAIRED",players,start,mode,"vs",ctrl,
                  "rescues",r,"losses",l,"delta_pp",100*(r-l)/n,
                  "exact_p",paired_p(r,l),flush=True)
    return feasible


def run(players):
    if players in (5,6):
        for start in VALIDATION_STARTS[players]:
            validation(players,start,40000)
    for start in PHYSICAL_STARTS[players]:
        physical(players,start,1000,5)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    run(ap.parse_args().players)
