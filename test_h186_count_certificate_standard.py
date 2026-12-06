"""Independent H186 exhaustive math and original one-card engine tests."""
import unittest
from random import Random
from game import deal
from h186_count_certificate_standard import (SIZES,CHARTERS,EXPECTED,MODES,
    count_only_optimum,brute_count_policy,CountCertificateCharter,cohort)


class H186Tests(unittest.TestCase):
    def test_global_optimum_count_conditioned(self):
        for p in (4,5,6):
            best,all_opt=count_only_optimum(p)
            self.assertEqual(best,EXPECTED[p])
            self.assertIn((tuple(int(i in CHARTERS[p]) for i in range(p)),
                           (1,)*p),all_opt)
            self.assertEqual(brute_count_policy(p,CHARTERS[p],set(range(p))),best)

    def test_private_boundary_and_legal_first_choice(self):
        for p in (4,5,6):
            for mode in MODES:
                rule=CountCertificateCharter(p,mode)
                for k in range(20):
                    hands=deal(p,Random(1001950000+p*1000+k))
                    for seat,hand in enumerate(hands):
                        a=rule(tuple(hand),1,(),seat,Random(0))
                        self.assertIn(a,hand)
                        self.assertEqual(a,rule(tuple(reversed(hand)),1,(),seat,Random(0)))

    def test_invalid_and_independent_original_game(self):
        with self.assertRaises(ValueError): CountCertificateCharter(3,'count_first')
        with self.assertRaises(ValueError): CountCertificateCharter(6,'unknown')
        for p in (4,5,6):
            f=cohort(p,1001960000+p*1000,2,audit=2)
            self.assertEqual(set(f),{'champion',*MODES})


if __name__=='__main__':unittest.main()
