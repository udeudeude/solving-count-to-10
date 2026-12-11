"""H544: skeptical tests detect modified literal flags and false cohort provenance."""
import copy
import unittest
from collections import Counter
from h544_independent_four_rank_audit import STARTS,archive,physical,verify

class H544Tests(unittest.TestCase):
    def test_original_archive_provenance_and_coverage(self):
        data=archive()
        self.assertEqual(data['source_run_id'],48897697565)
        self.assertEqual(len(data['original_cohorts']),6)
        self.assertEqual({(x['n'],x['start']) for x in data['original_cohorts']},
                         {(n,k) for n,starts in STARTS.items() for k in starts})
        for p in data['original_cohorts']:
            self.assertEqual(p['games'],300)
            self.assertTrue(p['original_decks'] and p['one_card_per_seat'])
            for mode in ('champion','best_four','low_extinction'):
                for metric in ('through3','through4','fatal_needed'):
                    self.assertEqual(len(bytes.fromhex(p['flags_hex'][mode][metric])),300)

    def test_false_per_deal_flag_detected(self):
        data=archive()
        a=data['original_cohorts'][0]
        wrong=copy.deepcopy(a)
        old=bytes.fromhex(wrong['flags_hex']['best_four']['through4'])
        corrupted=bytes([1-old[0]])+old[1:]
        wrong['flags_hex']['best_four']['through4']=corrupted.hex()
        with self.assertRaises(AssertionError):
            verify(wrong,a['n'],a['start'],limit=1)

    def test_wrong_seed_provenance_detected(self):
        data=archive(); a=data['original_cohorts'][2]
        wrong=copy.deepcopy(a)
        wrong['start']+=1
        with self.assertRaises(AssertionError):
            verify(wrong,a['n'],a['start'],limit=1)

    def test_independent_physical_deal_uses_thirty_cards_and_correct_seats(self):
        for n in (4,5,6):
            for i in range(25):
                hands=physical(n,20900000+n*100+i)
                self.assertEqual(len(hands),n)
                self.assertEqual(tuple(map(len,hands)),
                                 (8,8,7,7) if n==4 else (30//n,)*n)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({r:3 for r in range(1,11)}))
if __name__=='__main__':unittest.main()
