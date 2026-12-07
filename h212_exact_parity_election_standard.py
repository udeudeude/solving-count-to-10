"""H212: EXACT ORIGINAL-30-CARD election and missing-seat reliability.

Conditional on an H186/H209 zero-rank-one-claim first round, all three 1s
occupy distinct outsider seats. FOUR requires no inference. FIVE/SIX have
four equal-size outsiders, exactly one of which is rank-one empty.

In a 30-card physical deck, the 27 non-one cards include 15 even ranks and
12 odd ranks. After fixing the three ranks ones, the positions of these 15
physical even non-one cards are uniform over C(27,15) subsets. H209's first
round chooses the preferred parity iff available in OWN hand, so the exact
public bit is a deterministic function of even-card counts. It is
independent of which rank within the available parity is selected.

No opponents' cards are used by the live policy; this is purely an OFFLINE
analytical enumerator of message reliability, not a game-playing oracle.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from h209_active_parity_signal_standard import MODES

EVEN_CARDS=15
ODD_CARDS=12
TOTAL_NONONES=EVEN_CARDS+ODD_CARDS


def messages(players,mode,missing,even_counts):
    if players not in (5,6) or mode not in MODES or missing not in range(4):
        raise ValueError("FIVE/SIX, two H209 codes, one missing of four outsiders")
    cap=30//players
    sizes=tuple(cap-int(i!=missing) for i in range(4))
    if len(even_counts)!=4 or any(e<0 or e>size
                                   for e,size in zip(even_counts,sizes)):
        raise ValueError("invalid local original-deal even counts")
    # Positive bit means observed first-round public discarded rank has
    # the preannounced HOLDER parity; fallbacks invert it.
    positive=[]
    for seat,(k,e) in enumerate(zip(sizes,even_counts)):
        if seat != missing:
            positive.append(e>0 if mode=="even_holder" else e<k)
        else:
            positive.append(e==k if mode=="even_holder" else e==0)
    return tuple(positive)


def exact_election(players,mode):
    """Return exact counts / denominator of four-indistinguishable-missing worlds."""
    if players not in (5,6) or mode not in MODES:
        raise ValueError("only original FIVE/SIX two preagreed parity modes")
    cap=30//players
    stats=Counter()
    total=0
    for missing in range(4):
        sizes=tuple(cap-int(i!=missing) for i in range(4))
        charter=TOTAL_NONONES-sum(sizes)
        assert charter==(6 if players==5 else 10)
        for even_counts in product(*(range(k+1) for k in sizes)):
            available=EVEN_CARDS-sum(even_counts)
            if not 0<=available<=charter:
                continue
            count=comb(charter,available)
            for k,e in zip(sizes,even_counts):
                count*=comb(k,e)
            assert count>0
            observed=messages(players,mode,missing,even_counts)
            candidate=next((i for i,is_holder in enumerate(observed)
                            if is_holder),0)
            stats["claimant_correct"]+=count*int(candidate!=missing)
            excluded=[i for i,is_holder in enumerate(observed)
                      if not is_holder]
            if len(excluded)==1:
                stats["missing_issued"]+=count
                stats["missing_correct"]+=count*int(excluded[0]==missing)
            stats["worlds"]+=count
            total+=count
    assert total==4*comb(TOTAL_NONONES,EVEN_CARDS)
    assert 0<=stats["missing_correct"]<=stats["missing_issued"]<=total
    assert 0<=stats["claimant_correct"]<=total
    return stats,total


def certificate():
    for players in (5,6):
        for mode in MODES:
            s,total=exact_election(players,mode)
            correct=s["claimant_correct"]
            issued=s["missing_issued"]
            missing=s["missing_correct"]
            print("H212_EXACT",players,mode,
                  "weighted_worlds",total,
                  "claimant_probability",str(Fraction(correct,total)),
                  "claimant_pct",round(100*correct/total,8),
                  "claimant_error_pct",round(100*(total-correct)/total,8),
                  "missing_label_coverage",str(Fraction(issued,total)),
                  "missing_issued_precision",str(Fraction(missing,issued)),
                  "missing_precision_pct",round(100*missing/issued,8),
                  "nonclaimant_worlds",total-correct,
                  "false_missing_labels",issued-missing,
                  flush=True)


if __name__=="__main__":
    certificate()
