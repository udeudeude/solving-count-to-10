"""Independent H172 posterior and original-game tests."""
import unittest
from random import Random
from game import deal,play
from h172_selfconsistent_six import SIX_LEARNED,H172Reference,H172CorrectedSix
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only

class H172Tests(unittest.TestCase):
    def test_frozen_h171_evidence(self):
        self.assertEqual(SIX_LEARNED,{
            ("high",0,1):"high_singleton",
            ("low",0,0):"high_future",
            ("target",1,0):"high_future"})
    def test_original_game_public_and_true_posterior(self):
        for mode in ("learned","far"):
            for i in range(16):
                deal6=deal(6,Random(994600000+i))
                anon=H172Reference(mode)
                own=opening_only(deal6,6,anon)
                won,hist=play(deal6,anon,Random(0),trace=True)
                self.assertEqual(hist[:len(own[1])],own[1])
                self.assertIsInstance(won,bool)
                self.assertTrue(omniscient_two_rounds(own[0],own[2]) or not won)
                if len(hist)<=3:continue
                public=hist[:3]
                left=[list(h) for h in deal6]
                for _t,moves,_u in public:
                    for s,v in moves:left[s].remove(v)
                for seat,hand in enumerate(left):
                    self.assertTrue(prior_play_compatible(
                        anon,tuple(sorted(hand)),public,seat))
                tables,mass,stats=exact_public_team_plan_six(
                    tuple(public),10000,2,"forward","h172_"+mode,"initial")
                if tables:
                    self.assertGreater(mass,0)
                    self.assertLessEqual(stats[1],stats[2])
                    for seat,hand in enumerate(left):
                        self.assertIn(tuple(sorted(hand)),tables[seat])
                exact=H172CorrectedSix(mode)
                win2,trace2=play(deal6,exact,Random(0),trace=True)
                self.assertEqual(hist[:3],trace2[:3])
                self.assertIsInstance(win2,bool)
if __name__=="__main__": unittest.main()
