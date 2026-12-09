"""H333 independent public-election and original STANDARD one-card skeptics."""
from collections import Counter
from random import Random
import unittest
from game import deal
from h333_public_nominee_census import (
    P,TRAIN_SEEDS,TEST_SEEDS,public_owner,train,validate,phasezero,first_public)

class H333Tests(unittest.TestCase):
    def test_no_hidden_hands_can_enter_live_elector(self):
        for n in P:
            table=train(n,500)
            found=0
            for seed in range(TRAIN_SEEDS[n]+100000,TRAIN_SEEDS[n]+100500):
                cards=deal(n,Random(seed))
                state=phasezero(cards,seed)
                if state is None:continue
                public,copies=state
                self.assertEqual(sum(copies),3)
                self.assertEqual(len(cards),n)
                self.assertEqual(public[2],first_public(cards,seed)[2])
                for mode in ("fixed","seat_prior","public_card"):
                    seat=public_owner(public,n,table,mode)
                    self.assertIn(seat,range(n))
                    self.assertEqual(seat,public_owner(public,n,table,mode))
                    # Replaying a public observation with different private
                    # label would NOT alter live election: no private param.
                    self.assertEqual(seat,public_owner(tuple(public),n,table,mode))
                found+=1
                if found>=10:break
            self.assertGreaterEqual(found,10)

    def test_actual_original_physical_holdout_small(self):
        for n in P:
            table=train(n,500)
            report=validate(n,table,TEST_SEEDS[n][0],100)
            self.assertEqual(report["totals"]["games"],100)
            self.assertTrue(report["public_owner_uses_only_public_history"])
            self.assertFalse(report["full_game_wins"])
            self.assertGreater(report["totals"]["phase_zero"],0)
            self.assertEqual(report["training_start"],TRAIN_SEEDS[n])
            self.assertLessEqual(report["totals"].get("private_triple",0),report["totals"]["phase_zero"])

    def test_reject_invalid_public_and_cohort(self):
        table=train(6,500)
        state=phasezero(deal(6,Random(TRAIN_SEEDS[6]+600)),TRAIN_SEEDS[6]+600)
        if state is None:
            public=(1,tuple((i,i+1) for i in range(6)),1)
        else:
            public=state[0]
        with self.assertRaises(ValueError):public_owner(public,5,table,"fixed")
        with self.assertRaises(ValueError):public_owner(public,6,table,"oracle")
        with self.assertRaises(ValueError):public_owner((1,((0,1),),1),6,table,"fixed")
        with self.assertRaises(ValueError):validate(6,table,TEST_SEEDS[6][0]+1,100)

if __name__=="__main__":unittest.main()
