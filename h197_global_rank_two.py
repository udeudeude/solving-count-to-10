"""H197: globally optimize ALL seats' private 1/2-multiplicity claimant codebooks.

Exact 30-card original physical count model. Objective: EXACTLY ONE rank-one
claim in first simultaneous STANDARD round. This does not optimize game wins.

Eight free bits per seat: number of own ones = 1 or 2, and own twos = 0..3.
Zero ones cannot claim; three ones should always claim, as sole rank-one
holder. Joint all-seat problem linearizes a degree-3 pseudo-Boolean score
to an exact mixed-INTEGER linear optimization (within numeric MILP tolerance).
"""
import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb, prod

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

CAP = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}
LEAD = {4:(0,),5:(0,),6:(0,1)}
TARGET = {4:9090900, 5:8295300, 6:7488000}
DENOM = comb(30,3)*comb(27,3)


@lru_cache(None)
def parts(total, seats):
    if seats == 1:
        return ((total,),)
    return tuple((first,)+rest for first in range(total+1)
                 for rest in parts(total-first,seats-1))


def index(seat, ones, twos):
    if ones not in (1,2) or twos not in range(4):
        raise ValueError("only physically contingent private-count actions")
    return seat*8+(ones-1)*4+twos


def baseline_bits(players):
    return tuple(int(ones==2 or seat in LEAD[players])
                 for seat in range(players) for ones in (1,2)
                 for twos in range(4))


def coefficient_model(players):
    """Exact integer expansion of first-round singleton indicator.

    Distinct layouts of 3 ones: (3), (2,1), or (1,1,1).
    The singleton indicators are 1, x+y-2xy, and
    x+y+z-2(xy+xz+yz)+3xyz respectively.
    Remaining rank counts do not affect this FIRST-ROUND objective.
    """
    cap=CAP[players]
    coeff=defaultdict(int)
    constant=0
    total=0
    enumerated=0
    for ones in parts(3,players):
        for twos in parts(3,players):
            if any(ones[k]+twos[k]>cap[k] for k in range(players)):
                continue
            weight=prod(comb(cap[k],ones[k]) *
                        comb(cap[k]-ones[k],twos[k])
                        for k in range(players))
            total+=weight
            enumerated+=1
            holders=tuple((seat,n,twos[seat])
                          for seat,n in enumerate(ones) if n)
            if len(holders)==1:
                assert holders[0][1]==3
                constant+=weight
                continue
            keys=tuple(index(seat,n,d) for seat,n,d in holders)
            for key in keys:
                coeff[(key,)]+=weight
            for pair in combinations(keys,2):
                coeff[tuple(sorted(pair))]-=2*weight
            if len(keys)==3:
                coeff[tuple(sorted(keys))]+=3*weight
            else:
                assert len(keys)==2
    assert total==DENOM
    return dict(coeff),constant,enumerated


def direct_score(players, bits):
    """Independent weighted-world scorer from the older H193 enumerator."""
    from h193_pair_signal import worlds
    if len(bits)!=8*players or any(x not in (0,1) for x in bits):
        raise ValueError("exactly eight binary bits per seat")
    result=0
    for ones,twos,weight in worlds(players):
        claims=0
        for seat, count in enumerate(ones):
            if count==3:
                claims+=1
            elif count in (1,2):
                claims+=bits[index(seat,count,twos[seat])]
        if claims==1:
            result+=weight
    return result


def polynomial_score(players,bits,model=None):
    if model is None:
        model,constant,_=coefficient_model(players)
    else:
        model,constant=model
    return constant+sum(v*prod(bits[i] for i in key)
                        for key,v in model.items())


def build_problem(players):
    coeff,constant,nworlds=coefficient_model(players)
    keys=tuple(sorted(coeff,key=lambda x:(len(x),x)))
    indices={key:i for i,key in enumerate(keys)}
    lower=[];upper=[];rows=[];cols=[];values=[]
    def add(data,low=-np.inf,high=np.inf):
        row=len(lower)
        for j,value in data.items():
            rows.append(row);cols.append(j);values.append(value)
        lower.append(low);upper.append(high)
    for monomial,i in indices.items():
        if len(monomial)==1:
            continue
        # For binary variables this is an EXACT AND product:
        # y<=x_i for every factor and y>=sum x_i-(degree-1).
        for factor in monomial:
            add({i:1,indices[(factor,)]:-1},high=0)
        add({i:-1,**{indices[(factor,)]:1 for factor in monomial}},
            high=len(monomial)-1)
    matrix=coo_matrix((values,(rows,cols)),
                      shape=(len(lower),len(keys))).tocsr()
    objective=np.array([-coeff[key]/DENOM for key in keys])
    return {"objective":objective,"matrix":matrix,
            "lower":np.array(lower),"upper":np.array(upper),
            "constant":constant,"coefficients":coeff,
            "keys":keys,"indices":indices,"nworlds":nworlds}


def global_certificate(players,seconds=90):
    if players not in CAP:raise ValueError("FOUR/FIVE/SIX STANDARD only")
    data=build_problem(players)
    result=milp(data["objective"],
                integrality=np.ones(len(data["keys"])),
                bounds=Bounds(0,1),
                constraints=LinearConstraint(data["matrix"],
                                             data["lower"],data["upper"]),
                options={"time_limit":seconds,"mip_rel_gap":0})
    if result.status!=0 or result.x is None or result.mip_gap>1e-9:
        raise AssertionError(("global mixed-integer solve incomplete",
                              players,result.status,result.message))
    if max(abs(a-round(a)) for a in result.x)>1e-6:
        raise AssertionError("reported optimum violates binary integrality")
    bits=tuple(round(result.x[data["indices"][(k,)]])
               for k in range(8*players))
    independent=direct_score(players,bits)
    expanded=data["constant"]+sum(
        weight*round(result.x[i]) for i,weight in enumerate(
            data["coefficients"][key] for key in data["keys"]))
    known=direct_score(players,baseline_bits(players))
    assert independent==expanded==known==TARGET[players],(
        players,independent,expanded,known)
    upper=data["constant"]-result.mip_dual_bound*DENOM
    # The exact integer objective has unit granularity. A numerical solver
    # upper bound strictly below incumbent+1 suffices within its tolerance.
    if upper>=known+0.1:
        raise AssertionError(("numerical bound too weak",players,upper,known))
    return {"players":players,"world_types":data["nworlds"],
            "decision_bits":8*players,"linearized_variables":len(data["keys"]),
            "constraints":data["matrix"].shape[0],
            "weighted_placements":DENOM,
            "baseline_mass":known,"global_optimum_mass":independent,
            "probability":independent/DENOM,
            "solver_dual_upper_mass":upper,
            "solver_relative_gap":result.mip_gap,
            "max_rounding_error":max(abs(a-round(a)) for a in result.x),
            "optimal_bits":bits}


if __name__=="__main__":
    args=argparse.ArgumentParser()
    args.add_argument("players",type=int,choices=(4,5,6))
    args.add_argument("--seconds",type=float,default=90)
    x=args.parse_args()
    result=global_certificate(x.players,x.seconds)
    print("H197_GLOBAL",result,flush=True)
