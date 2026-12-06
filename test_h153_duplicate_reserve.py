"""H153 deterministic legal live policy, physical-reserve certificate."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from h153_duplicate_reserve import DuplicateReserveFanout,arms,MODES
from h134_prefix_ceiling_standard import CUT,omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only
from final_round_reservation import independent_replay


class H153Skeptic(unittest.TestCase):
    def test_private_reserve_is_a_real_one_round_certificate(self):
        for players in (4,5,6):
            for mode in MODES:
                p=DuplicateReserveFanout(players,mode)
                for seed in range(80):
                    hands=deal(players,Random(931000000+seed+players*1000))
                    target=1
                    # Check promise on any actual triggered first-round detour.
                    for seat,hand in enumerate(hands):
                        from h152_obsolete_only_fanout import base_opening
                        original=base_opening(players)(
                            tuple(hand),target,(),seat,Random(1))
                        chosen=p(tuple(hand),target,(),seat,Random(1))
                        if chosen==original:
                            continue
                        self.assertIn(chosen,hand)
                        if chosen>target:
                            self.assertGreaterEqual(Counter(hand)[chosen],2)
                            left=list(hand)
                            left.remove(chosen)
                            self.assertIn(chosen,left)
                self.assertEqual(p((1,1,1,4,4),1,(),players-1,Random(1)),
                                 1 if players==6 else p((1,1,1,4,4),1,(),players-1,Random(1)))

    def test_original_source_and_privacy(self):
        for n in (4,5,6):
            for seed in range(12):
                hands=deal(n,Random(930000000+n*10000+seed))
                self.assertEqual(tuple(map(len,hands)),
                    (8,8,7,7) if n==4 else (30//n,)*n)
                for name,policy in arms(n).items():
                    target,history,rem=opening_only(hands,n,policy)
                    viable=omniscient_two_rounds(target,rem)
                    win,trace=play(hands,policy,Random(3),
                                    trace=True,cards_per_turn=1)
                    self.assertEqual(history,trace[:len(history)])
                    self.assertEqual(independent_replay(hands,trace)>10,win)
                    self.assertTrue(not win or viable)
                    for r,(_t,moves,_a) in enumerate(trace):
                        self.assertEqual(tuple(p for p,_v in moves),
                            tuple(p for p,h in enumerate(hands) if len(h)>r))
                    for r,(_t,moves,_a) in enumerate(history):
                        prior=history[:r]
                        for seat,h in enumerate(hands):
                            if len(h)<=r:
                                continue
                            own=list(h)
                            for _bt,old_moves,_at in prior:
                                for p,v in old_moves:
                                    if p==seat:
                                        own.remove(v)
                            x=policy(tuple(own),_t,prior,seat,Random(5))
                            self.assertIn(x,own)
                            self.assertEqual(x,policy(
                                tuple(reversed(own)),_t,prior,seat,Random(999)))

    def test_invalid_modes(self):
        for n,m in ((3,"reserve_pair_near"),(7,"reserve_pair_near"),
                    (6,"reserve_magic")):
            with self.assertRaises(ValueError):
                DuplicateReserveFanout(n,m)
        with self.assertRaises(ValueError):
            arms(3)


if __name__=="__main__":
    unittest.main()
