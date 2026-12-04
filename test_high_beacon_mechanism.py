"""Independent physical-hand and paired-effect checks for beacon strata."""
import unittest
from itertools import combinations
from math import comb
from random import Random
from high_beacon_mechanism import cohort, effect
from high_beacon_six import HighBeaconSix, REBALANCED
from game import deal, play

DECK=tuple(v for v in range(1,11) for _ in range(3))


class BeaconMechanismTests(unittest.TestCase):
    def test_exact_common_gate_has_nonzero_mass_and_no_certificate_exception(self):
        total={s:0 for s in (7,8,9)}
        for indices in combinations(range(30),5):
            hand=tuple(DECK[i] for i in indices)
            if hand.count(1)!=1 or 10 not in hand:
                continue
            for s in (7,8,9):
                if s not in hand:
                    continue
                total[s]+=1
                self.assertEqual(REBALANCED(hand,1,(),0,Random(0)),1)
        self.assertEqual(total,{7:6849,8:6849,9:6849})
        expected=3*(comb(27,4)-2*comb(24,4)+comb(21,4))
        self.assertEqual(expected,6849)

    def test_common_gate_same_first_round_advancement(self):
        witnessed={s:0 for s in (7,8,9)}
        policies={s:HighBeaconSix(s) for s in (7,8,9,10)}
        for seed in range(219600000,219601500):
            hands=deal(6,Random(seed))
            hand=tuple(hands[0])
            if hand.count(1)!=1 or 10 not in hand:
                continue
            if REBALANCED(hand,1,(),0,Random(0))!=1:
                continue
            ref=play(hands,policies[10],trace=True,cards_per_turn=1)[1]
            for s in (7,8,9):
                if s not in hand:
                    continue
                other=play(hands,policies[s],trace=True,cards_per_turn=1)[1]
                self.assertEqual(ref[0][2],other[0][2])
                self.assertEqual(ref[0][1][1:],other[0][1][1:])
                self.assertEqual(other[0][1][0],(0,s))
                witnessed[s]+=1
        for s,count in witnessed.items():
            self.assertGreater(count,40,(s,count))

    def test_stratification_partitions_paired_deals(self):
        n=150
        results=cohort(220600000,n,audit=15)
        for s in (7,8,9):
            self.assertEqual(sum(results[(s,a,b)][0]
                                 for a in (0,1) for b in (0,1)),n)
            self.assertEqual(sum(results[(s,a,b)][1]-results[(s,a,b)][2]
                                 for a in (0,1) for b in (0,1)),
                             sum(results[(s,a,b)][3]-results[(s,a,b)][4]
                                 for a in (0,1) for b in (0,1)))
        self.assertEqual(effect(0,0,150),(0.,0.))


if __name__=="__main__":
    unittest.main()
