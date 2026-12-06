"""H162: exact initial private spare geometry for FOUR/FIVE/SIX STANDARD.

This is a chance calculation on original uniformly shuffled 30-card
physical deals, not a live strategy performance claim. At initial target=1,
condition on a player holding at least one rank-1 card; ask whether that hand
also contains two or more copies of some higher rank as eligible collateral.
"""
from fractions import Fraction
from math import comb


def spare_probability(hand_size):
    if not 1 <= hand_size <= 30:
        raise ValueError('physical hand size must be between 1 and 30')
    eligible = comb(30, hand_size) - (comb(27, hand_size) if hand_size <= 27 else 0)
    not_backed = sum(comb(3,t) * comb(9,hand_size-t) * 3**(hand_size-t)
                     for t in range(1, min(3,hand_size)+1)
                     if 0 <= hand_size-t <= 9)
    return Fraction(eligible-not_backed, eligible)


def independent_spare_probability(hand_size):
    """Independent rank-multiplicity dynamic program, not closed-form use."""
    states = {(0,False,False): 1}
    for rank in range(1,11):
        next_states = {}
        for (cards,held_target,spare), ways in states.items():
            for copies in range(4):
                if cards+copies > hand_size:
                    continue
                key = (cards+copies, held_target or (rank==1 and copies>0),
                       spare or (rank>1 and copies>=2))
                next_states[key] = next_states.get(key,0) + ways*comb(3,copies)
        states = next_states
    denom = sum(v for (cards,has_target,spare),v in states.items()
                if cards==hand_size and has_target)
    num = sum(v for (cards,has_target,spare),v in states.items()
              if cards==hand_size and has_target and spare)
    return Fraction(num,denom)


if __name__=='__main__':
    for seats,hand_size in [('SIX',5),('FIVE',6),('FOUR short',7),('FOUR long',8)]:
        p = spare_probability(hand_size)
        assert p == independent_spare_probability(hand_size)
        print(f'{seats:10} hand={hand_size}: p={p} = {100*float(p):.6f}%')
