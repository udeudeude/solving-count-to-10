"""Independent H503 private-multiplicity certificate tests."""
import unittest
from h503_private_multiplicity_veto import multiplicity_veto,MODES,BLOCKS


def hist(*ranks):
    return tuple((1,((0,r),),1) for r in ranks)


class H503Tests(unittest.TestCase):
    def test_private_monopoly_with_two_unplayed_copies(self):
        # One r publicly spent, two r in own hand: nobody else has an r.
        h=(4,4,8)
        prior=hist(4,8,8)
        self.assertEqual(multiplicity_veto("public_only",h,4,prior,8)[0],8)
        for mode in ("private_min","private_obsolete"):
            c,w=multiplicity_veto(mode,h,4,prior,8)
            self.assertEqual(c,4)
            self.assertEqual(w["owned_count"],2)
    def test_all_three_private_copies_are_certificate(self):
        h=(3,3,3,9)
        prior=hist(9,9)
        c,w=multiplicity_veto("private_min",h,2,prior,9)
        self.assertEqual(c,3)
        self.assertEqual(w["owned_count"],3)
    def test_obsolete_filler_and_public_one_copy(self):
        h=(1,4,4,8)
        prior=hist(4,8,8)
        self.assertEqual(multiplicity_veto("private_obsolete",h,3,prior,8)[0],1)
        self.assertEqual(multiplicity_veto("private_min",h,3,prior,8)[0],4)
    def test_two_public_copies_supported(self):
        h=(4,8)
        prior=hist(4,4,8,8)
        for mode in MODES[1:]:
            self.assertEqual(multiplicity_veto(mode,h,4,prior,8)[0],4)
    def test_no_certificate_when_another_seat_may_have_rank(self):
        h=(4,8)
        for mode in MODES[1:]:
            self.assertEqual(multiplicity_veto(mode,h,4,hist(4,8,8),8)[0],8)
            self.assertEqual(multiplicity_veto(mode,h,4,hist(4,4,8),8)[0],8)
    def test_new_seed_blocks_distinct(self):
        allseeds={n:list(BLOCKS[n]) for n in (4,5,6)}
        self.assertEqual(len(set(x for a in allseeds.values() for x in a)),6)
        self.assertTrue(all(b-a==1000 for a,b in allseeds.values()))


if __name__=="__main__":
    unittest.main()
