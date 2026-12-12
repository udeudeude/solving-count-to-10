"""H586: UNIVERSAL constructive original FOUR/FIVE open-hands victory theorem.

Combines the H579 balanced target-representative flow, the H580
138,600-word <=3 ranks/row finite lemma, and a NEW no-new-obstruction
owner-transfer lemma. This is an OFFLINE cheating/full-communication
certificate, NOT an acceptable hidden-hand strategy.
"""
from collections import Counter
from h579_balanced_backbone import (
    legal_sizes, deal, possible_representatives, schedule_residual, verify,
)
from h580_rank_window_certificate import find_short_blocks


def residual_state(hands, assigned, times):
    """Return each seat's exact original physical cards minus reserved targets."""
    remains=[Counter(hand) for hand in hands]
    reserved=[set() for _ in hands]
    for i,seat in enumerate(assigned):
        rank=i+1
        row=times[i]
        assert row not in reserved[seat]
        assert remains[seat][rank]>0
        reserved[seat].add(row)
        remains[seat][rank]-=1
    return remains,reserved


def bad_seats(hands, assigned, times):
    """Exact local Hall obstructions (H579's one-forbidden-slot lemma)."""
    remains,reserved=residual_state(hands, assigned, times)
    R=11-len(hands)
    bad=[]
    for seat in range(len(hands)):
        residue=list(remains[seat].elements())
        assert len(residue)>=3
        forbidden={times[r-1] for r in residue}
        if len(forbidden)==1:
            block=next(iter(forbidden))
            if block not in reserved[seat] and block<R:
                bad.append((seat,block,len(residue)))
    return tuple(bad)


def universally_winning_schedule(hands, detailed=False):
    """Proved-total constructive solution for EVERY legal FOUR/FIVE original deal."""
    n=len(hands)
    if n not in (4,5):
        raise ValueError("H586 theorem applies to FOUR and FIVE")
    hands=tuple(tuple(h) for h in hands)
    assert tuple(map(len,hands))==legal_sizes(n)
    assert Counter(v for hand in hands for v in hand)==Counter(
        {r:3 for r in range(1,11)})
    # H579: integer balanced rank-owner flow guarantees q=2/3 (FOUR),
    # q=2 (FIVE), hence EVERY original seat starts with >=4 filler cards.
    assigned=list(next(possible_representatives(hands)))
    times=find_short_blocks(tuple(assigned),n)
    assert times is not None  # H580 exhaustive 25,200 / 113,400 word lemma.
    assert max(Counter(times).values())<=3
    first=bad_seats(hands,assigned,times)
    transfers=[]
    for _ in range(n+1):
        bad=bad_seats(hands,assigned,times)
        if not bad:
            break
        seat,block,m=bad[0]
        assert m>=4, "Contradiction of H586 Hall-repair invariant"
        # All this seat's unreserved cards belong to this counting block.
        # Its 4+ filler cards fit among 2*|block|<=6 residual cards globally.
        choices=[r for r in range(1,11)
                 if times[r-1]==block and r in hands[seat] and assigned[r-1]!=seat]
        assert choices
        r=choices[0]
        prior=assigned[r-1]
        assigned[r-1]=seat
        # The recipient now has a reserved target in the formerly bad row;
        # the donor gains one B-card, but has <=3 B-fillers and >=4 total.
        # All other rows remain safe because donor has that B-card.
        after=bad_seats(hands,assigned,times)
        assert len(after)<len(bad), (bad,after,seat,block,r)
        transfers.append((r,prior,seat,block))
    else:
        raise AssertionError("H586 strict descent should terminate within n transfers")

    assert not bad_seats(hands,assigned,times)
    rows=schedule_residual(hands,tuple(assigned),times)
    assert verify(hands,rows,tuple(assigned),times)
    if detailed:
        return {'rows':rows,'initial_bad':first,'transfers':tuple(transfers),
                'times':times,'final_owners':tuple(assigned)}
    return rows


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5),required=True)
    p.add_argument("--trials",type=int,default=1000)
    p.add_argument("--seed",type=int,default=20586000000)
    args=p.parse_args()
    histogram=Counter()
    for i in range(args.trials):
        hands=deal(args.players,args.seed+i)
        result=universally_winning_schedule(hands,True)
        histogram[len(result['transfers'])]+=1
    print("H586 UNIVERSAL CONSTRUCTIVE CHECK",args.players,args.trials,
          "original deals, repairs",dict(sorted(histogram.items())),flush=True)
