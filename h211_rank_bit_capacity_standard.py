"""H211 exact one-public-card rank-bit channel capacity for FIVE/SIX STANDARD.

In an H186 zero-first-claim physical deal: among four outside-charter seats,
exactly three have one 1 and one has none. Their other cards are uniform
samples without replacement from all 27 non-one physical cards (three copies
of each rank 2..10), conditioned only on those rank-one physical positions.

This certificate concerns INDIVIDUAL rank-only decoding, not joint
whole-public-history decoding and not complete game victory.
"""
from fractions import Fraction
from itertools import product
from math import comb


def nonone_count(players,holder):
    if players not in (5,6):
        raise ValueError("unique missing outside-charter seat only in FIVE/SIX")
    return 30//players - int(holder)


def absence_probability(players,holder,alphabet_size):
    """Exact probability that a specified local hand lacks every rank in A."""
    if not 0 <= alphabet_size <= 9:
        raise ValueError("nine available non-one ranks")
    draw=nonone_count(players,holder)
    complement=3*(9-alphabet_size)
    if complement<draw:
        return Fraction()
    return Fraction(comb(complement,draw),comb(27,draw))


def optimal_disjoint_alphabet(players):
    """Complete 3**9 rank assignments: holder-only/empty-only/unused.

    Both alphabets are disjoint because the receiver must decode a SINGLE
    sender's displayed rank without other private input. For uniform seats
    in a no-claim event, P(holder)=3/4, P(empty)=1/4.
    """
    if players not in (5,6):
        raise ValueError("FIVE/SIX conditional topology")
    best=None
    achievers=[]
    no_error=[]
    count=0
    for tags in product((0,1,2),repeat=9):
        # 0 unassigned; 1 rank only communicates holder; 2 empty.
        a=tags.count(1)
        b=tags.count(2)
        count+=1
        if not a or not b:
            continue
        holder=absence_probability(players,True,a)
        empty=absence_probability(players,False,b)
        if holder==0 and empty==0:
            no_error.append((a,b,tags))
        risk=(3*holder+empty)/4
        if best is None or risk<best:
            best=risk
            achievers=[(a,b)]
        elif risk==best and (a,b) not in achievers:
            achievers.append((a,b))
    assert count==3**9==19683
    assert not no_error, "a deterministic one-rank channel unexpectedly became perfect"
    assert achievers==[(5,4)], achievers
    return best,tuple(achievers),count


def parity_table(players):
    # H209 even_holder uses 5 even ranks for holders and 4 odd ranks
    # for empty seats. H209 odd_holder reverses those alphabets.
    return {
        mode:{
            "holder_absent":str(absence_probability(players,True,a)),
            "empty_absent":str(absence_probability(players,False,b)),
            "weighted_bit_error":str(
                (3*absence_probability(players,True,a)+
                 absence_probability(players,False,b))/4),
            "weighted_bit_error_pct":float(
                (3*absence_probability(players,True,a)+
                 absence_probability(players,False,b))/4)*100,
        }
        for mode,(a,b) in (("even_holder",(5,4)),("odd_holder",(4,5)))
    }


def certificate():
    for n in (5,6):
        error,alphabets,inspected=optimal_disjoint_alphabet(n)
        # Separate direct capacity argument: 4/5 nonones in a holder
        # and 5/6 in an empty hand. A zero-error alphabet must include
        # at least eight of the nine ranks, for EACH type, impossible
        # for disjoint decoder symbol sets.
        for holder in (True,False):
            assert absence_probability(n,holder,7)>0
            assert absence_probability(n,holder,8)==0
        assert error>0
        print("H211_EXACT",n,"disjoint_alphabets",inspected,
              "zero_error_options",0,"best_partition",alphabets,
              "optimal_per_seat_error",str(error),
              "optimal_per_seat_error_pct",float(error)*100,
              "h209_parity",parity_table(n),flush=True)


if __name__=="__main__":
    certificate()
