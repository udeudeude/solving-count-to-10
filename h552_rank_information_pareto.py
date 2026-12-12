"""H552 exact risk-information Pareto frontier across every H543 rank4 role chart.

Derived from separately verified H550 one-seat physical marginal enumerations.
A chart's public action reveals own residual rank4 holding; this is a marginal
communication-and-stock frontier, NOT the 30-card coupled team posterior, not
first-four-rank throughput, and not whole-game optimization.
"""
import json
from h550_public_action_information_atlas import seat_information

def exact_frontier(n):
    assert n in (4,5,6)
    info = tuple((seat_information(n,s,0),seat_information(n,s,1<<s)) for s in range(n))
    candidates={}
    for mask in range(1<<n):
        chosen=[info[s][(mask>>s)&1] for s in range(n)]
        survival=sum(v["rank_information"]["4"]["prob_retained"] for v in chosen)/n
        signal=sum(v["rank_information"]["4"]["mutual_information_bits"] for v in chosen)/n
        uncertainty=sum(v["rank_information"]["4"]["conditional_entropy_bits"] for v in chosen)/n
        candidates[mask]=(survival,signal,uncertainty)
    eps=1e-13
    pareto=[]
    dominated_by={}
    for a,(asurv,asig,_unc) in candidates.items():
        dominators=[b for b,(bsurv,bsig,_bu) in candidates.items() if
                    b!=a and bsurv>=asurv-eps and bsig>=asig-eps
                    and (bsurv>asurv+eps or bsig>asig+eps)]
        if not dominators:
            pareto.append(a)
        else:
            dominated_by[a]=dominators
    from h543_four_rank_mask_trial import RISK,BEST
    risk,best=RISK[n],BEST[n]
    return {"players":n,"tested_masks":len(candidates),
            "pareto_masks":pareto,
            "pareto_count":len(pareto),
            "risk_mask":risk,
            "risk":dict(survival=candidates[risk][0],
                        mutual_information_bits=candidates[risk][1],
                        conditional_entropy_bits=candidates[risk][2],
                        is_pareto=risk in pareto,
                        dominators=dominated_by.get(risk,[])[:10]),
            "throughput_mask":best,
            "throughput":dict(survival=candidates[best][0],
                              mutual_information_bits=candidates[best][1],
                              is_pareto=best in pareto,
                              dominators=dominated_by.get(best,[])[:10]),
            "frontier_coordinates":{str(mask):{"survival":candidates[mask][0],
                "mutual_information_bits":candidates[mask][1]} for mask in pareto}
    }

if __name__=="__main__":
    print("H552_EXACT_PARETO",json.dumps(
        {"experiment":"H552","source":"H550 physical single-seat marginals",
         "not_full_game":True,"no_virgin_holdouts":True,
         "counts":[exact_frontier(n) for n in (4,5,6)]},
        sort_keys=True),flush=True)
