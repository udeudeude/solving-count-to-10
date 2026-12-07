"""H242: constructive no-sacrifice public one-bit signaling on H240 ORIGINAL worlds.

A single, preagreed, private-hand/public-history-only policy wins BOTH H240
opposite-outcome worlds in EACH FOUR/FIVE/SIX STANDARD variant by transmitting
which seat will play the last other 10. A formerly fixed obsolete rank is
reordered, not replaced by a precious future rank. This is a constructed
witness, NOT an actual champion win-rate trial or universally safe policy.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from final_round_reservation import independent_replay
from game import play
from h240_indistinguishable_original_worlds import WORLDS, physical_hands, SIZES

CUT = {4:6, 5:4, 6:3}
# (round used as public signal, ordinary card, B-world signal card,
#  next-round swapped card for B, or None for SIX's one-round substitution)
SIGNAL = {4:(4,5,7,5), 5:(2,2,7,2), 6:(2,4,3,None)}
SENDER = 2


@dataclass(frozen=True)
class ObsoleteTimingBit:
    players: int
    force_actor: int | None = None

    def __post_init__(self):
        if self.players not in CUT or self.force_actor not in (None,9,10):
            raise ValueError("FOUR/FIVE/SIX one-card and optional forced audit")

    def __call__(self, hand, target, history, seat, rng):
        r=len(history)
        signal_round,normal,transmit,swap_next=SIGNAL[self.players]
        original_prefix=WORLDS[self.players]['prefix']
        if r<CUT[self.players]:
            desired=original_prefix[r][seat]
            if seat==SENDER:
                if r==signal_round and 10 in hand:
                    desired=transmit
                elif r==signal_round+1 and swap_next is not None and 10 in hand:
                    desired=swap_next
            return desired if desired in hand else min(hand)
        if r==CUT[self.players]:
            if seat==0:
                if self.force_actor is not None:
                    return self.force_actor if self.force_actor in hand else min(hand)
                public_sender=dict(history[signal_round][1])[SENDER]
                if public_sender not in (normal,transmit):
                    return min(hand)  # legal conservative off-witness fallback
                choice=9 if public_sender==transmit else 10
                return choice if choice in hand else min(hand)
            return max(hand) if seat==SENDER else min(hand)
        return min(hand)


def original_advance(target,values):
    counts=Counter(values)
    while target<=10 and counts[target]==1:
        target+=1
    return target


def prove(players):
    if players not in CUT:
        raise ValueError("FOUR/FIVE/SIX only")
    control=ObsoleteTimingBit(players)
    outcomes={}
    for name in ('A','B'):
        hands=physical_hands(players,name)
        assert tuple(map(len,hands))==SIZES[players]
        assert Counter(v for hand in hands for v in hand)==Counter({v:3 for v in range(1,11)})
        base_prefix=WORLDS[players]['prefix']
        for actor in (None,9,10):
            won,trace=play(hands,ObsoleteTimingBit(players,actor),
                           Random(242000+players),trace=True,cards_per_turn=1)
            assert (independent_replay(hands,trace)>10)==won
            if actor is None:
                assert won, (players,name,trace)
            for r, (before,moves,after) in enumerate(trace):
                assert tuple(s for s,_ in moves)==tuple(
                    s for s,n in enumerate(SIZES[players]) if n>r)
                assert original_advance(before,[v for _,v in moves])==after
            assert len(trace)>CUT[players]
            signal_round,normal,transmit,_=SIGNAL[players]
            assert tuple(trace[r][0] for r in range(CUT[players]))==tuple(
                simulate_target(base_prefix, r) for r in range(CUT[players]))
            assert all(trace[r][2]==simulate_target(base_prefix,r+1)
                       for r in range(CUT[players]))
            decoded=dict(trace[signal_round][1])[SENDER]
            assert decoded==(transmit if name=='B' else normal)
            actual_action=dict(trace[CUT[players]][1])[0]
            assert actual_action==({None:(9 if name=='B' else 10),9:9,10:10}[actor])
            outcomes[(name,actor)]=bool(won)
        # Reorder only obsolete cards; never sacrifice a future target 9 or 10
        champion_prefix=base_prefix
        final=play(hands,control,trace=True,cards_per_turn=1)[1]
        for r in range(CUT[players]):
            old=champion_prefix[r][SENDER]
            changed=dict(final[r][1])[SENDER]
            if old!=changed:
                assert old<9 and changed<9 and final[r][0]==9
    assert outcomes=={
        ('A',None):True,('A',9):False,('A',10):True,
        ('B',None):True,('B',9):True,('B',10):False},outcomes
    assert tuple(physical_hands(players,'A')[0])==tuple(physical_hands(players,'B')[0])
    print('H242_SIGNAL_PROOF',players,'signal',SIGNAL[players],
          'fixed_own_hand',tuple(physical_hands(players,'A')[0]),
          'outcomes',{str(k):v for k,v in outcomes.items()},flush=True)
    return outcomes


def simulate_target(prefix, rounds):
    target=1
    for row in prefix[:rounds]:
        target=original_advance(target,row)
    return target


if __name__=='__main__':
    for n in (4,5,6):
        prove(n)
