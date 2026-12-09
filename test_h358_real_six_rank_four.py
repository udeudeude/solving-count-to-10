"""Skeptical H358 own-hand, altered-original-posterior, game legality checks."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from h358_real_six_rank_four import (
    H358Opening,H358CoherentSix,h358_plan,cohort,STARTS,MODES
)
from h355_rank_four_firebreak import first_card

class H358Skeptics(unittest.TestCase):
    def test_exact_all_physically_possible_private_initial_hands(self):
        for hand in combinations_with_replacement(range(1,11),5):
            if max(Counter(hand).values())>3:
                continue
            for seat in range(6):
                for mode in MODES:
                    x=first_card(hand,seat,6,mode)
                    self.assertIn(x,hand)
                    if mode!="baseline_min4":
                        if x==4:
                            self.assertTrue(hand.count(4)>=2 or seat==4)
                    self.assertEqual(x,first_card(tuple(reversed(hand)),seat,6,mode))

    def test_full_original_physical_replay_and_private_reference_support(self):
        for mode in MODES:
            opening=H358Opening(mode)
            coherent=H358CoherentSix(mode)
            for seed in range(8):
                original=deal(6,Random(15239800000+seed))
                self.assertEqual(tuple(map(len,original)),(5,)*6)
                first=tuple(opening(tuple(hand),1,(),seat,Random(seed))
                            for seat,hand in enumerate(original))
                self.assertTrue(all(v in original[s] for s,v in enumerate(first)))
                counts=Counter(first)
                self.assertTrue(all(counts[r]<=2 for r in (1,2,3)))
                if mode!="baseline_min4":
                    self.assertLessEqual(counts[4],2)
                won,hist=play(original,coherent,Random(seed),trace=True)
                self.assertEqual((independent_replay(original,hist)>10),won)
                self.assertLessEqual(len(hist),5)
                if not won:self.assertEqual(len(hist),5)
                self.assertTrue(all(tuple(s for s,_ in moves)==tuple(range(6))
                                    for _,moves,_ in hist))
                if len(hist)>3:
                    public=tuple(hist[:3])
                    tables,mass,stats=h358_plan(public,mode)
                    if tables:
                        remaining=[list(hand) for hand in original]
                        for before,moves,after in public:
                            for seat,value in moves:
                                remaining[seat].remove(value)
                        for seat,hand in enumerate(remaining):
                            private=tuple(sorted(hand))
                            self.assertTrue(prior_play_compatible(
                                opening,private,public,seat))
                            self.assertIn(private,tables[seat])
                            self.assertEqual(dict(hist[3][1])[seat],
                                             tables[seat][private])
                    self.assertLessEqual(stats[1],stats[2])

    def test_frozen_seeds_and_real_two_game_source_smoke(self):
        out=cohort(STARTS[0],2,2)
        self.assertEqual(out["games"],2)
        self.assertTrue(out["physically_replayed_all"])
        self.assertEqual(out["stats"]["games"],2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+1,2,2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0],2,3)

    def test_invalid_configuration_and_independent_reference_identity(self):
        with self.assertRaises(ValueError):
            H358Opening("invented")
        with self.assertRaises(ValueError):
            H358CoherentSix("invented")
        with self.assertRaises(ValueError):
            h358_plan((),"idle_cycle5")
        for mode in MODES:
            self.assertIn("h358_"+mode,
                ("h358_baseline_min4","h358_idle_min5","h358_idle_cycle5"))

if __name__=="__main__":
    unittest.main()
