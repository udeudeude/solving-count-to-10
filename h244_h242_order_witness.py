"""H244: original-engine application of the UNIVERSAL rank-order decoder.

The source H242 4/5 worlds each had an older pair-specific decoder. Here
the receiver does not know or hardcode which obsolete ranks the sender holds:
it compares the sender's consecutive public cards. This is a constructive
witness, NOT a natural champion trial. SIX's one-step H242 signal does not
supply the two-round order channel early enough.
"""
from random import Random

from final_round_reservation import independent_replay
from game import play
from h240_indistinguishable_original_worlds import physical_hands
from h242_obsolete_action_signal import ObsoleteTimingBit, SIGNAL, CUT, SENDER
from h244_order_channel import decode_pair


class OrderDecoderWitness(ObsoleteTimingBit):
    def __call__(self, hand, target, history, seat, rng):
        if self.players in (4,5) and len(history)==CUT[self.players] and seat==0:
            r=SIGNAL[self.players][0]
            first=dict(history[r][1])[SENDER]
            second=dict(history[r+1][1])[SENDER]
            bit=decode_pair(first,second,history[r][0])
            if bit is not None:
                card=9 if bit else 10
                return card if card in hand else min(hand)
        return super().__call__(hand,target,history,seat,rng)


def verify():
    for n in (4,5):
        for world,bit in (("A",0),("B",1)):
            hands=physical_hands(n,world)
            won,history=play(hands,OrderDecoderWitness(n),
                             Random(2442000+n),trace=True,cards_per_turn=1)
            r=SIGNAL[n][0]
            cards=(dict(history[r][1])[SENDER],dict(history[r+1][1])[SENDER])
            decoded=decode_pair(*cards,history[r][0])
            actual=dict(history[CUT[n]][1])[0]
            assert decoded==bit,(n,world,cards,decoded)
            assert actual==(9 if bit else 10),(n,world,actual)
            assert won and independent_replay(hands,history)>10,(n,world,history)
            print("H244_ORDER_WITNESS",n,world,dict(cards=cards,bit=decoded,
                        actor=actual,won=won,rounds=len(history)),flush=True)


if __name__=="__main__":
    verify()
