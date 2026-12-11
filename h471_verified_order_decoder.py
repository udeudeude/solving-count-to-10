"""H471 exactly verifiable delayed 1-bit channel from own obsolete-card order.

Decoder uses ONLY the named seat's two PUBLICLY ATTRIBUTED plays and the
PUBLIC target at start of the two-round phase. No hidden hands, no chat.
Not a standalone winning strategy; no-cost claim is conditional on fixed
actions of other seats and comparison of the two sender orderings only.
"""
from itertools import combinations
from collections import Counter


def eligible(hand,target):
    return len({v for v in hand if v<target})>=2


def public_decode(target,first,second):
    """None means no verified bit; 0 ascending; 1 descending."""
    if first>=target or second>=target or first==second:
        return None
    assert first>=1 and second>=1
    return int(first>second)


def encoded_pair(hand,target,bit):
    """A legal sender's fixed two-card commitment, not a full-game policy."""
    if bit not in (0,1):
        raise ValueError("one bit")
    options=sorted({v for v in hand if v<target})
    if len(options)<2:
        return None
    a,b=options[:2]
    return (a,b) if bit==0 else (b,a)


def independent_advance(target,values):
    counts=Counter(values)
    while target<=10 and counts[target]==1:
        target+=1
    return target


def verify_pair_against_others(target,first,second,others_first,others_second):
    """Counting neutrality, with other players' actions frozen across worlds."""
    assert first!=second and first<target and second<target
    t0=independent_advance(target,(first,)+tuple(others_first))
    t1=independent_advance(target,(second,)+tuple(others_first))
    assert t0==t1
    t2=independent_advance(t0,(second,)+tuple(others_second))
    t3=independent_advance(t1,(first,)+tuple(others_second))
    assert t2==t3
    return (t0,t2)


def check_public_transcript(initial_target,history,seat,phase_round):
    """Observe two completed original public rows. No inference from cards held."""
    if phase_round+1>=len(history): return None
    before0,moves0,_after0=history[phase_round]
    _before1,moves1,_after1=history[phase_round+1]
    assert before0==initial_target
    vals0=dict(moves0)
    vals1=dict(moves1)
    assert seat in vals0 and seat in vals1
    return public_decode(initial_target,vals0[seat],vals1[seat])
