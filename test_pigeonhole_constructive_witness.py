"""H94 constructive, fully reachable and source-replayed FOUR pigeonhole rescue.

Unlike the synthetic six-card count fixture, this explicitly exhibits all
30 physical cards, six legal preparatory rounds, the two competing seventh
rounds, and a legal, winning eighth round. The scripted control is a fixed
predeal seat/round schedule with legal own-hand fallback; it does NOT read
opponent hands at play time.
"""
import unittest
from collections import Counter
from random import Random
from game import play
from final_round_reservation import independent_replay
from pigeonhole_crowding_standard import PigeonholeShield, crowding_certificate
from private_monopoly_certificate_standard import certificate as h92_certificate

PREFIX=((1,2,3,4), (5,6,7,8), (1,2,3,3),
        (4,4,5,5), (6,6,7,7), (8,8,10,10))
RESIDUAL=((1,10),(2,9),(9,),(9,))


def physical_hands():
    return [list(PREFIX[r][p] for r in range(6))+list(RESIDUAL[p])
            for p in range(4)]


class FixedControl:
    def __call__(self,hand,target,history,seat,rng):
        r=len(history)
        if r<6:
            required=PREFIX[r][seat]
        elif r==6:
            required=(10,2,9,9)[seat]
        else:
            required=(1,9)[seat]
        # Universal legal fallback makes the policy well-defined for any
        # physically possible hand, not merely the constructed deal.
        return required if required in hand else min(hand)


class ConstructiveCrowdingWitnessTests(unittest.TestCase):
    def test_original_game_independent_strict_rescue(self):
        hands=physical_hands()
        self.assertEqual([len(h) for h in hands],[8,8,7,7])
        self.assertEqual(Counter(v for h in hands for v in h),
                         Counter({v:3 for v in range(1,11)}))
        old,t_old=play(hands,FixedControl(),Random(4),trace=True)
        new,t_new=play(hands,PigeonholeShield(4,FixedControl()),
                       Random(4),trace=True)
        self.assertFalse(old)
        self.assertTrue(new)
        self.assertEqual(t_old[:6],t_new[:6])
        self.assertEqual(t_old[5][2],9)
        self.assertEqual(t_new[6][1],((0,1),(1,2),(2,9),(3,9)))
        self.assertEqual(t_new[7][1],((0,10),(1,9)))
        self.assertEqual(t_new[7][2],11)
        self.assertIsNone(h92_certificate(RESIDUAL[0],9,t_old[:6],10,4))
        self.assertEqual(crowding_certificate(
            RESIDUAL[0],9,t_old[:6],10,4),((9,),2,1))
        self.assertEqual(independent_replay(hands,t_old),10)
        self.assertEqual(independent_replay(hands,t_new),11)


if __name__=="__main__":unittest.main()
