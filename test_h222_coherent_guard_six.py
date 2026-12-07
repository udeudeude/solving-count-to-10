"""H222 independent skepticism for SIX true physical-deal guarded posteriors."""
import unittest
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h196_bidirectional_six import H196BidirectionalSix
from h219_last_copy_guard import LastCopyGuard
from h222_coherent_guard_six import (H222GuardedSix, REFERENCE, MODES,
                                     SEEDS, DEVELOPMENT_COUNT, cohort)
from standard_champions import champion_standard


class H222Skeptic(unittest.TestCase):
    def test_frozen_six_and_separate_champions(self):
        self.assertEqual(MODES,("obsolete_only","resource_reroute"))
        self.assertEqual(len(SEEDS),2)
        self.assertEqual(DEVELOPMENT_COUNT,250)
        self.assertIsInstance(champion_standard(4),type(champion_standard(4)))
        self.assertEqual(type(champion_standard(5)).__name__,"H216FivePortfolio")
        self.assertEqual(type(champion_standard(6)).__name__,"H196BidirectionalSix")
        self.assertRaises(ValueError,H222GuardedSix,"unregistered")
        self.assertRaises(ValueError,H222GuardedSix,"obsolete_only",999)
        self.assertRaises(ValueError,cohort,1391600000,2)
        self.assertRaises(ValueError,cohort,SEEDS[0],251)

    def test_valid_original_game_and_own_pair_support(self):
        for mode in MODES:
            rule = H222GuardedSix(mode)
            for k in range(6):
                seed=1515600000 + 100*k
                physical=deal(6,Random(seed))
                self.assertEqual(tuple(map(len,physical)),(5,)*6)
                won,history=play(physical,rule,Random(seed+10000000),
                                  trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,history)>10,won)
                self.assertTrue(all(tuple(p for p,_v in moves)==tuple(range(6))
                                    for _before,moves,_after in history))
                if len(history)<=3:
                    continue
                prefix=tuple(history[:3])
                left=[list(hand) for hand in physical]
                for _before,moves,_after in prefix:
                    for p,v in moves:
                        left[p].remove(v)
                for p in range(6):
                    own=tuple(sorted(left[p]))
                    self.assertTrue(prior_play_compatible(
                        LastCopyGuard(6,mode),own,prefix,p))
                tables,mass,stats=exact_public_team_plan_six(
                    prefix,10000,2,"best",REFERENCE[mode],"initial","portfolio")
                if tables:
                    self.assertGreater(mass,0)
                    self.assertLessEqual(stats[1],stats[2])
                    for p in range(6):
                        own=tuple(sorted(left[p]))
                        self.assertIn(own,tables[p])
                        self.assertEqual(dict(history[3][1])[p],tables[p][own])

    def test_changed_public_opening_is_replayed_not_borrowed(self):
        for mode in MODES:
            old=H196BidirectionalSix()
            new=H222GuardedSix(mode)
            changed=0
            for k in range(80):
                physical=deal(6,Random(1516600000+k))
                a,ta=play(physical,old,Random(0),trace=True,cards_per_turn=1)
                b,tb=play(physical,new,Random(0),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,ta)>10,a)
                self.assertEqual(independent_replay(physical,tb)>10,b)
                changed+=int(ta[:3]!=tb[:3])
            self.assertGreater(changed,0)

    def test_original_engine_four_five_six_invariant(self):
        for p in (4,5,6):
            for i in range(6):
                physical=deal(p,Random(1517600000+p*100+i))
                sizes=(8,8,7,7) if p==4 else (30//p,)*p
                self.assertEqual(tuple(map(len,physical)),sizes)
                policy=champion_standard(p) if p != 6 else H222GuardedSix()
                won,trace=play(physical,policy,Random(0),trace=True,
                               cards_per_turn=1)
                self.assertEqual(independent_replay(physical,trace)>10,won)
                for rnd,(_before,moves,_after) in enumerate(trace):
                    active=tuple(s for s,hand in enumerate(physical) if len(hand)>rnd)
                    self.assertEqual(tuple(s for s,_value in moves),active)


if __name__=="__main__":
    unittest.main()
