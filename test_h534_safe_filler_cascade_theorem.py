"""H534 separate exhaustive matrix crosscheck and physically reachable game witness."""
import unittest
from collections import Counter
from random import Random
from game import play
from h534_safe_filler_cascade_theorem import (
    bounded_exhaustion_atlas,legal_original_witness,
    FIRST_ROW,CONTROL_SECOND)


class H534Tests(unittest.TestCase):
    def test_every_bounded_four_five_six_case(self):
        expected={
            (4,"obsolete"):(425,33),
            (4,"duplicate"):(155,9),
            (5,"obsolete"):(520,36),
            (5,"duplicate"):(173,9),
            (6,"obsolete"):(572,36),
            (6,"duplicate"):(179,9),
        }
        for (players,kind),(count,changed) in expected.items():
            with self.subTest(players=players,kind=kind):
                result=bounded_exhaustion_atlas(players,kind)
                self.assertEqual((result["checked"],result["newly_fatal_cases"]),
                                 (count,changed))
                self.assertTrue(result["first_example"])

    def test_complete_legal_original_five_deal_witness_both_kinds(self):
        for kind in ("obsolete","duplicate"):
            witness=legal_original_witness(kind)
            original=[list(x) for x in witness["original_hands"]]
            self.assertEqual(Counter(v for h in original for v in h),
                             Counter({r:3 for r in range(1,11)}))
            for changed in (False,True):
                def scripted(hand,target,history,seat,rng):
                    if not history:
                        chosen=FIRST_ROW[seat]
                    elif len(history)==1:
                        chosen=(witness["alternative_second"] if changed else
                                CONTROL_SECOND)[seat]
                    else:
                        chosen=min(hand)
                    self.assertIn(chosen,hand)
                    return chosen
                _won,rows=play(original,scripted,Random(0),
                                trace=True,cards_per_turn=1)
                self.assertEqual(tuple(v for s,v in rows[0][1]),FIRST_ROW)
                self.assertEqual(rows[0][2],3)
                self.assertEqual(tuple(v for s,v in rows[1][1]),
                                 witness["alternative_second"] if changed
                                 else CONTROL_SECOND)
                self.assertEqual(rows[1][2],3 if changed else 6)
                used=Counter(v for _before,moves,_after in rows[:2]
                             for _seat,v in moves)
                self.assertEqual(used[4],3)
                self.assertEqual(int(4>=rows[1][2]),int(changed))
                self.assertEqual(len(rows),6)

    def test_rejects_invalid_domain(self):
        with self.assertRaises(ValueError):
            bounded_exhaustion_atlas(3,"duplicate")
        with self.assertRaises(ValueError):
            bounded_exhaustion_atlas(6,"random")
        with self.assertRaises(ValueError):
            legal_original_witness("unsafe")


if __name__=="__main__":
    unittest.main()
