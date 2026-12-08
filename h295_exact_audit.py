"""H295 exact one-round conditioned census, independent of complete games.

All weights use original 30 labeled physical slots, THREE copies of each rank;
no true opponents' cards are passed to live policies. This script conditions
ONLY on the publicly visible 1/2/other symbols after H292's first round,
not all actual numerical upper-rank actions. Reproduces H295_EXACT_RESULTS.md.
"""
import json
from collections import Counter,defaultdict
from h292_dual_opening import DEN,SIZES,optimize,worlds
from h295_posterior_repair import public_claimants,score_subset

EXPECTED={
    4:(29,5416936,5381656,2191672,2089192,0),
    5:(79,6478480,5902120,5496760,3791440,0),
    6:(127,6915400,5545725,3179800,2976900,0),
}

def audit(players):
    tables=optimize(players)[0]
    grouped=defaultdict(list)
    for counts,weight in worlds(players):
        projected=tuple(tables[s][counts[s]]
                        for s in range(players))
        # First-turn rank3+ may advance further; analyze only when target
        # remains rank 1 or 2, unambiguously determined by these symbols.
        if projected.count(1)!=1:target=1
        elif projected.count(2)!=1:target=2
        else:continue
        grouped[(projected,target)].append((counts,weight))
    aggregate=Counter()
    for (symbol,target),rows in grouped.items():
        claimants,info=public_claimants(players,symbol,target)
        got=score_subset(rows,symbol,target,claimants)
        static=score_subset(rows,symbol,target,
                            (0 if target==1 else 1,))
        private=score_subset(rows,symbol,target,())
        assert got==tuple(info[k] for k in ('hit','collision','silent'))
        assert sum(got)==sum(w for _,w in rows)
        aggregate['mass']+=sum(w for _,w in rows)
        for label,r in (('adaptive',got),('static',static),
                        ('certificate_only',private)):
            for field,v in zip(('unique','collision','silent'),r):
                aggregate[label+'_'+field]+=v
        aggregate['owner_count_'+str(len(claimants))]+=1
    actual=(len(grouped),aggregate['mass'],
            aggregate['adaptive_unique'],
            aggregate['static_unique'],aggregate['certificate_only_unique'],
            aggregate['adaptive_collision'])
    assert actual==EXPECTED[players],(players,actual,EXPECTED[players])
    assert aggregate['mass']<DEN
    return {'players':players,'denominator':DEN,
            'eligible_public_transcripts':len(grouped),
            **dict(sorted(aggregate.items()))}

if __name__=='__main__':
    for n in (4,5,6):
        print('H295_EXACT '+json.dumps(audit(n),sort_keys=True))
