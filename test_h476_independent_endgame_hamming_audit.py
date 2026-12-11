"""H476 deliberately independent archive and source-byte adversarial checks."""
import copy
import unittest
from random import Random

from game import deal
from h476_independent_endgame_hamming_audit import (
    dealer, replay, finish, mirror_block, compare_record, STARTS)


class H476IndependentTests(unittest.TestCase):
    def test_exact_original_deal_shuffles_not_new_deck_order(self):
        for n in (4,5,6):
            for k in range(40):
                seed=20408300000+n*100+k
                self.assertEqual(dealer(n,seed),deal(n,Random(seed)))

    def test_tamper_detection_every_source_field(self):
        record=mirror_block(4,STARTS[4][0],2)
        record["experiment"]="H475"
        self.assertTrue(compare_record(record,record))
        for key in ("observations","wins","flags_hex","witnesses"):
            corrupted=copy.deepcopy(record)
            if key in ("observations","wins"):
                first=next(iter(corrupted[key]))
                corrupted[key][first]+=1
            elif key=="flags_hex":
                corrupted[key]["champion"]="00"*2
            else:
                corrupted[key]["fake"]={"seed":0}
            with self.subTest(key=key):
                with self.assertRaises(AssertionError):
                    compare_record(record,corrupted)

    def test_complete_tiny_original_mirrors_no_leaks(self):
        for n in (4,5,6):
            obs=mirror_block(n,STARTS[n][0],2)
            self.assertEqual(obs["games"],2)
            self.assertGreaterEqual(obs["wins"]["oracle"],
                                    obs["wins"]["two_flips"])
            self.assertGreaterEqual(obs["wins"]["two_flips"],
                                    obs["wins"]["one_flip"])
            self.assertGreaterEqual(obs["wins"]["one_flip"],
                                    obs["wins"]["champion"])


if __name__=="__main__":
    unittest.main()
