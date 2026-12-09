"""Skeptical H310 private-hand, public-branch, and original-engine tests."""
import unittest
from collections import Counter
from random import Random

from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from game import deal, play
from h292_dual_opening import H292DualOpening
from h310_public_mosaic_six import (
    MODES, H310Opening, H310CoherentSix, h310_plan,
    choose_dual, public_stall)
from standard_champions import pre_h191_standard


class H310Skeptical(unittest.TestCase):
    def test_private_partitions_are_complements(self):
        for a in range(4):
            for b in range(4):
                if a+b>5: continue
                hand=(1,)*a+(2,)*b+(7,)*(5-a-b)
                self.assertNotEqual(choose_dual(hand,MODES[0]),
                                    choose_dual(hand,MODES[1]))

    def test_all_seats_use_only_own_first_cards(self):
        for seed in range(12):
            hands=deal(6,Random(2510000000+seed))
            for mode in MODES:
                for seat,hand in enumerate(hands):
                    private=tuple(hand)
                    base=(H292DualOpening(6) if choose_dual(private,mode)
                          else pre_h191_standard(6))
                    self.assertEqual(
                        H310Opening(mode)(private,1,(),seat,Random(0)),
                        base(private,1,(),seat,Random(0)))

    def test_public_branch_same_at_all_seats(self):
        stalled=((1,((0,1),(1,1),(2,5),(3,7),(4,8),(5,9)),1),)
        progressed=((1,((0,1),(1,2),(2,5),(3,7),(4,8),(5,9)),2),)
        self.assertTrue(public_stall(stalled))
        self.assertFalse(public_stall(progressed))
        self.assertFalse(public_stall(()))
        for mode in MODES:
            for seat in range(6):
                hand=(1,2,5,7)
                self.assertEqual(H310Opening(mode)(
                    hand,1,stalled,seat,Random(0)),
                    H310Opening(mode)(hand,1,stalled,seat,Random(123)))

    def test_public_stall_dispatches_certificate_not_unsupported_posterior(self):
        from h186_count_certificate_standard import CountCertificateCharter
        stalled=((1,((0,1),(1,1),(2,5),(3,7),(4,8),(5,9)),1),)
        for mode in MODES:
            for seat in range(6):
                own=(1,2,4,6)
                self.assertEqual(
                    H310Opening(mode)(own,1,stalled,seat,Random(0)),
                    CountCertificateCharter(6,"count_rotate_certificate")(
                        own,1,stalled,seat,Random(0)))

    def test_full_game_physical_and_true_posterior_compatibility(self):
        for mode in MODES:
            for seed in (2508100600,2508100601,2508100602):
                initial=deal(6,Random(seed))
                won,history=play(initial,H310CoherentSix(mode),
                                 Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(initial,history)>10,won)
                self.assertEqual(Counter(v for h in initial for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                for _,moves,_ in history:
                    self.assertEqual(tuple(p for p,v in moves),tuple(range(6)))
                if len(history)>3:
                    prefix=history[:3]
                    tables,mass,stats=h310_plan(prefix,mode)
                    self.assertLessEqual(stats[1],stats[2])
                    self.assertLessEqual(stats[2],mass)
                    remaining=[list(h) for h in initial]
                    for _,moves,_ in prefix:
                        for seat,v in moves:
                            remaining[seat].remove(v)
                    for seat,hand in enumerate(remaining):
                        private=tuple(sorted(hand))
                        self.assertTrue(prior_play_compatible(
                            H310Opening(mode),private,prefix,seat))
                        if tables:
                            self.assertIn(private,tables[seat])


if __name__=="__main__":
    unittest.main()
