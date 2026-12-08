"""H294: exact counterexample to 'private rank1 majority must claim rank1'.

A single LOCAL table edit is compared against a fixed preagreed H292
codebook. This establishes a strict counterexample *in that team context*,
not a global first-round optimality theorem or complete-game win result.
"""
import json
from h292_dual_opening import SIZES,DEN,optimize,score

def majority_yield_witnesses(players):
    base=optimize(players)[0]
    old=score(players,base)[0]
    output=[]
    for seat,table in enumerate(base):
        for (ones,twos),choice in table.items():
            if ones<2 or twos<1 or choice!=2:
                continue
            changed=[dict(t) for t in base]
            changed[seat][(ones,twos)]=1
            new=score(players,changed)[0]
            output.append({'seat':seat,'private_rank1_copies':ones,
                           'private_rank2_copies':twos,
                           'action':'rank2',
                           'counterfactual_action':'rank1',
                           'benefit_integer_mass':old-new,
                           'benefit_percentage_points':100*(old-new)/DEN})
            assert old>=new  # finite unilateral best-response skepticism
    return output

def report():
    return {n:majority_yield_witnesses(n) for n in SIZES}

if __name__=='__main__':
    print('H294_MAJORITY_YIELD '+json.dumps(report(),sort_keys=True))
