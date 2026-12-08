"""H293: exact public 0/1/2 symbol entropy of H292 original-deck codebooks.

The public actual rank greater than 2 is deliberately coarsened to symbol 0.
For the PRIVATE (rank1 count,rank2 count) vector, this is a deterministic
channel, and I(private-count vector; coarsened public actions) = H(actions).
It is NOT the complete post-round information about all cards.
"""
from collections import Counter
from math import log2
import json

from h292_dual_opening import DEN,SIZES,default_table,optimize,worlds,score

def distribution(players,tables):
    freq=Counter()
    for counts,weight in worlds(players):
        signature=tuple(tables[i][counts[i]] for i in range(players))
        freq[signature]+=weight
    assert sum(freq.values())==DEN
    return freq

def information(players,tables):
    freq=distribution(players,tables)
    entropy=-sum((mass/DEN)*log2(mass/DEN) for mass in freq.values())
    both=score(players,tables)[0]
    return {'count':players,'symbols':len(freq),'entropy_bits':entropy,
            'exact_both_count':both,'denominator':DEN}

def evaluate():
    result={}
    for n in (4,5,6):
        before=information(n,default_table(n))
        after=information(n,optimize(n)[0])
        result[n]={'initial':before,'optimized':after,
                   'entropy_change_bits':
                       after['entropy_bits']-before['entropy_bits'],
                   'success_change_pp':
                       100*(after['exact_both_count']-
                            before['exact_both_count'])/DEN}
    return result

if __name__=='__main__':
    print('H293_INFORMATION '+json.dumps(evaluate(),sort_keys=True))
