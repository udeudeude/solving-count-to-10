"""H101 exhaustive witness classification and original-engine skepticism."""
import unittest
from immediate_rescue_standard import partition_witnesses,cohort
from rescuer_set_geometry_standard import all_single_rescuers

class ImmediateRescueTests(unittest.TestCase):
    def test_immediate_competing_rescuers_at_target_ten(self):
        pre=((10,1),(10,2),(3,4),(5,6),(7,8))
        old=(1,2,3,5,7)
        imm,delay=partition_witnesses(pre,10,old,
            all_single_rescuers(pre,10,old))
        self.assertEqual(imm,{0:(10,),1:(10,)})
        self.assertEqual(delay,{})
    def test_insufficient_first_round_capacity_to_finish(self):
        # Five cards cannot simultaneously count all six ranks 5..10.
        pre=((5,1),(6,2),(7,3),(8,4),(9,10))
        old=(1,2,3,4,9)
        support=all_single_rescuers(pre,5,old)
        imm,delay=partition_witnesses(pre,5,old,support)
        self.assertFalse(imm)
        self.assertTrue(delay or not support)
    def test_source_engine_all_three_primary_variants(self):
        for n in (4,5,6):
            counts,_=cohort(n,777000000+n*1000,2,audit=2)
            self.assertEqual(counts["deals"],2)

if __name__=="__main__":unittest.main()
