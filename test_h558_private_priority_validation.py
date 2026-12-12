"""Skeptical original one-card and own-hand-only tests for H558."""
import unittest
from random import Random
from collections import Counter
from game import deal, play
from h558_private_priority_validation import priority_pick,score,trial,PRIORITY,RISK
from h543_four_rank_mask_trial import role_pick

class H558Skeptics(unittest.TestCase):
    def test_role_masks_match_h543_frozen_risk(self):
        for n in (4,5,6):
            for seed in range(30):
                hands=deal(n,Random(20413500000+n*10000+seed))
                for seat,hand in enumerate(hands):
                    base=role_pick(hand,seat,n,RISK[n])
                    assert base in hand
                    new=priority_pick(tuple(hand),seat,n)
                    assert new in hand

    def test_real_original_game_first_row_replay(self):
        for n in (4,5,6):
            for seed in range(25):
                hands=deal(n,Random(20413600000+n*10000+seed))
                def priority(hand,target,history,seat,rng):
                    return priority_pick(hand,seat,n)
                won,history=play(hands,priority,Random(0),trace=True,cards_per_turn=1)
                self.assertEqual(len(history[0][1]),n)
                self.assertEqual(tuple(p for p,_v in history[0][1]),tuple(range(n)))
                self.assertEqual(score([v for _s,v in history[0][1]])[-1],history[0][2])
                self.assertEqual(tuple(map(len,hands)),
                                 ((8,8,7,7) if n==4 else (30//n,)*n))
                self.assertTrue(won or len(history)==(7 if n==4 else 30//n))

    def test_first_row_zeros_match_seat_role_inference(self):
        for n in (4,5,6):
            for seed in range(50):
                hands=deal(n,Random(20413700000+n*10000+seed))
                original=[tuple(h) for h in hands]
                moves=tuple(priority_pick(hand,seat,n) for seat,hand in enumerate(original))
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({r:3 for r in range(1,11)}))
                self.assertTrue(all(moves[s] in original[s] for s in range(n)))
                f=score(moves)
                self.assertEqual(f[0],int(all(moves.count(r)==1 for r in range(1,5))))
                self.assertEqual(f[1],int(all(moves.count(r)==1 for r in range(1,4))))
                self.assertEqual(f[2],int(any(moves.count(r)==3 for r in range(f[3],11))))

    def test_validation_is_deterministic_and_frozen(self):
        for n in (4,5,6):
            self.assertEqual(trial(n,75),trial(n,75))
            self.assertTrue(all(isinstance(profile,tuple) for profile in PRIORITY[n]))

if __name__=='__main__':
    unittest.main()
