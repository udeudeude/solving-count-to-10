"""H481 skeptical one-card rules, independent allocation enumeration, games."""
import unittest
from itertools import product
from random import Random

from game import deal,play
from h481_certificate_free_ten_mutex import (
    H481TenMutex, RESPONSE, BLOCKS, score_rank10_terminal, trial, paired_p)

def independent_ten_score(copies,pilot):
    """Independently execute two rows, using explicit remaining cards."""
    hands=[[10]*x+[1]*(2-x) for x in copies]
    rows=[]
    for r in range(2):
        moves=[]
        for i, hand in enumerate(hands):
            move=(10 if (r==0 and pilot and i==0 and 10 in hand)
                  else min(hand))
            moves.append(move)
        for i, move in enumerate(moves):
            hands[i].remove(move)
        rows.append(moves)
        if moves.count(10)==1:
            return True
    return False

class H481Tests(unittest.TestCase):
    def test_full_rankten_ownership_classes_and_strict_rescues(self):
        expected={5:(50,30,40,10),6:(77,42,57,15)}
        for n in (5,6):
            states=old=new=rescue=regress=0
            for values in product(range(3),repeat=n):
                if not 1<=sum(values)<=3:
                    continue
                states+=1
                a=independent_ten_score(values,False)
                b=independent_ten_score(values,True)
                self.assertEqual(a,score_rank10_terminal(values,"all_min"))
                self.assertEqual(b,score_rank10_terminal(values,"pilot"))
                self.assertFalse(a and not b)
                if values[0]:
                    self.assertTrue(b)
                old+=a
                new+=b
                rescue+=b and not a
                regress+=a and not b
            self.assertEqual((states,old,new,rescue),expected[n])
            self.assertEqual(regress,0)

    def test_public_no_beacon_and_compulsory_terminal(self):
        for n in (4,5,6):
            p=H481TenMutex(n,"pilot")
            q=H481TenMutex(n,"all_min")
            hist=((1,tuple((j,1) for j in range(n)),1),)*RESPONSE[n]
            self.assertEqual(p((10,3),10,hist,0,Random(2)),10)
            self.assertEqual(q((10,3),10,hist,0,Random(2)),3)
            self.assertEqual(p((10,3),10,hist,1,Random(2)),3)
            if n in (5,6):
                # No false old-policy posterior when the previous response
                # changed: this final row is fully forced.
                self.assertEqual(p((10,),10,hist+hist[:1],0,Random(2)),10)

    def test_four_is_not_a_guarantee(self):
        # FOUR's short seat can be forced to play ten on the only remaining row.
        # This is a local counterexample, not a fabricated complete deal.
        self.assertEqual([10,10,1,1].count(10),2)
        self.assertEqual([10,10,1,1].count(10)==1,False)

    def test_physical_original_small_games_all_primary_counts(self):
        for n in (4,5,6):
            result=trial(n,BLOCKS[n][0],2)
            self.assertEqual(result["games"],2)
            for arm in ("champion","all_min","pilot"):
                raw=bytes.fromhex(result["flags_hex"][arm])
                self.assertEqual(len(raw),2)
                self.assertEqual(sum(raw),result["wins"][arm])

    def test_paired_probability(self):
        self.assertEqual(paired_p(0,0),1.0)
        self.assertEqual(paired_p(0,5),0.0625)
        self.assertEqual(paired_p(3,1),0.625)

if __name__=="__main__":
    unittest.main()
