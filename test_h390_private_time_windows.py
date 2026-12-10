"""Independent exhaustive check of H390 chronological counting theorem."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement,product
from h390_private_time_windows import (rank_window,private_appointments,
                                        private_certificate)

class PrivateRankWindowTheoremTests(unittest.TestCase):
    def test_witness_examples(self):
        self.assertEqual(private_certificate(5,(5,),4,2)["forced_now"],5)
        self.assertEqual(private_appointments(5,(5,6),4,3),((1,2),))
        self.assertEqual(private_certificate(1,(1,2,3),5,3)["status"],"impossible")
        self.assertEqual(private_appointments(6,(6,9,10),6,3),((1,2,3),))
        self.assertEqual(private_certificate(5,(7,),4,2)["status"],"optional")
    def test_independently_exhaust_all_abstract_chronological_count_timelines(self):
        # Every nondecreasing rank-to-round calendar with <=P counted ranks
        # in every row must obey the derived per-rank window necessities.
        checked=0
        for players in (4,5,6):
            for m in range(1,8):
                for target in range(1,11):
                    count=11-target
                    for round_for_rank in combinations_with_replacement(range(1,m+1),count):
                        if max(Counter(round_for_rank).values())>players:
                            continue
                        for ix,round_number in enumerate(round_for_rank):
                            lo,hi=rank_window(target,target+ix,players,m)
                            self.assertTrue(lo<=round_number<=hi,(
                                players,m,target,round_for_rank,ix,(lo,hi)))
                        checked+=1
        self.assertGreater(checked,10000)
    def test_independent_cartesian_private_appointment_checker(self):
        # Independent product enumeration, not the implementation's
        # combinations enumerator. Every window-fit strictly increasing
        # assignment must be included, including empty/no-monopoly cases.
        for players in (4,5,6):
            for target in (1,3,5,7,9):
                for m in (1,2,3,4):
                    choices=list(range(target,11))
                    for k in range(0,min(3,m,len(choices))+1):
                        for vals in combinations_with_replacement(choices,k):
                            if len(set(vals))!=k:
                                continue
                            found=[]
                            if 11-target<=players*m:
                                for slots in product(range(1,m+1),repeat=k):
                                    if tuple(sorted(set(slots)))!=slots:
                                        continue
                                    if all(rank_window(target,v,players,m)[0]<=r<=
                                           rank_window(target,v,players,m)[1]
                                           for v,r in zip(vals,slots)):
                                        found.append(slots)
                            actual=private_appointments(target,vals,players,m)
                            self.assertEqual(actual,tuple(found))
    def test_invalid_and_already_undercapacity(self):
        self.assertEqual(private_certificate(1,(),4,2)["status"],"impossible")
        for args in ((0,(1,),4,2),(1,(1,1),4,2),(5,(4,),4,2),(5,(5,),3,2)):
            with self.assertRaises(ValueError):
                private_certificate(*args)

if __name__=="__main__":
    unittest.main()
