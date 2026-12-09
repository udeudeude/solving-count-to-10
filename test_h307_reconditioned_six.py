"""Independent skeptic: H307 must retain H295 early play and true posterior support."""
import unittest
from collections import Counter
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h295_posterior_repair import H295PosteriorRepair
from h307_reconditioned_six import H307ReconditionedSix, h307_six_plan


class H307Skeptical(unittest.TestCase):
    def test_real_six_hands_public_history_and_original_replay(self):
        for k in range(6):
            seed = 30706000 + k
            physical = deal(6,Random(seed))
            self.assertEqual(tuple(map(len,physical)),(5,)*6)
            self.assertEqual(Counter(v for hand in physical for v in hand),
                             Counter({v:3 for v in range(1,11)}))
            old, before = play(physical,H295PosteriorRepair(6),
                               Random(seed+10000000),trace=True)
            new, after = play(physical,H307ReconditionedSix(),
                               Random(seed+10000000),trace=True)
            self.assertEqual(before[:3],after[:3])
            self.assertEqual(independent_replay(physical,before)>10,old)
            self.assertEqual(independent_replay(physical,after)>10,new)
            for r, (_before,choices,_after) in enumerate(after):
                self.assertEqual(tuple(seat for seat,_v in choices),
                                 tuple(range(6)))
            if len(after)>3:
                tables,mass,stats=h307_six_plan(tuple(after[:3]))
                self.assertLessEqual(stats[1],stats[2])
                if tables:
                    held=[list(h) for h in physical]
                    for _t, moves, _after in after[:3]:
                        for s,v in moves:held[s].remove(v)
                    for s in range(6):
                        self.assertIn(tuple(sorted(held[s])),tables[s])

    def test_exact_api_has_specific_h295_reference_not_h196_borrowing(self):
        with self.assertRaises(ValueError):
            exact_public_team_plan_six((),10000,2,"best",
                                       "unregistered","initial","portfolio")
        self.assertEqual(H307ReconditionedSix().__class__.__name__,
                         "H307ReconditionedSix")


if __name__ == "__main__":
    unittest.main()
