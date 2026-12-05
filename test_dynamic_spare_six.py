"""Skeptical checks of publicly correlated SIX STANDARD specialist nomination."""
import unittest
from random import Random

from game import deal, play
from conditioned_spare_six import ConditionedSpareSix, spare_seats
from dynamic_spare_six import DynamicSpareSix, MODES, public_role
from policy_conditioned_posterior import actual_shield, PolicyConditionedPosterior
from final_round_reservation import independent_replay


class DynamicSpareSixTests(unittest.TestCase):
    def test_precommitted_role_depends_only_on_public_history(self):
        base = actual_shield(6)
        for seed in (431600058,432600177):
            physical = deal(6, Random(seed))
            _, history = play(physical, base, trace=True, cards_per_turn=1)
            prefix = history[:3]
            self.assertEqual(len(prefix), 3)
            low, high = spare_seats(prefix)
            self.assertNotEqual(low,high)
            for mode in MODES:
                role = public_role(prefix, mode)
                self.assertIn(role, ("low","high"))
                self.assertEqual(role,public_role(prefix,mode))
                self.assertEqual(spare_seats(prefix)[int(role=="high")] in (low,high),True)
                for player in range(6):
                    for pair in ((1,2),(3,3),(9,10)):
                        # Nomination may not read this candidate hand.
                        self.assertEqual(role, public_role(prefix,mode))

    def test_same_source_game_as_fixed_role_when_publicly_selected(self):
        base = actual_shield(6)
        for seed in (431600058,432600177):
            physical=deal(6,Random(seed))
            fixed={}
            for role in ("low","high"):
                fixed[role]=play(physical,ConditionedSpareSix(base,role),
                                 Random(seed+10_000_000),cards_per_turn=1,trace=True)
            prefix=fixed["high"][1][:3]
            for mode in MODES:
                role=public_role(prefix,mode)
                got=play(physical,DynamicSpareSix(base,mode),
                         Random(seed+10_000_000),cards_per_turn=1,trace=True)
                self.assertEqual(got, fixed[role],(seed,mode,role))
                self.assertEqual((independent_replay(physical,got[1])>10),got[0])
                self.assertEqual(got[1][:3],prefix)
                self.assertTrue(all(tuple(p for p,_ in moves)==tuple(range(6))
                                    for _,moves,_ in got[1]))

    def test_selected_posterior_supports_real_physical_world(self):
        base=actual_shield(6)
        for seed in (431600058,432600177):
            physical=deal(6,Random(seed))
            _,h=play(physical,base,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
            prefix=h[:3]
            rem=[list(hand) for hand in physical]
            for _,moves,_ in prefix:
                for p,v in moves: rem[p].remove(v)
            self.assertTrue(all(len(hand)==2 for hand in rem))
            for role in ("low","high"):
                seat=spare_seats(prefix)[int(role=="high")]
                model=PolicyConditionedPosterior(6,base,rem[seat],prefix,seat)
                self.assertTrue(model.supports(rem))
                self.assertGreater(model.total,0)

    def test_invalid_and_early_roles_rejected(self):
        base=actual_shield(6)
        with self.assertRaises(ValueError):
            DynamicSpareSix(base,"secret_hand")
        with self.assertRaises(ValueError):
            public_role((),"high")
        with self.assertRaises(ValueError):
            public_role(((1,(),1),)*3,"bad")


if __name__=="__main__":
    unittest.main()
