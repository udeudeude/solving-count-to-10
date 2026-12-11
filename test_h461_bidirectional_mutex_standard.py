"""Independent skeptical tests for H461 public nominee and own-hand guard."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h450_public_filler_bank import public_nominee
from h461_bidirectional_mutex_standard import (
    H461Mutex, STAGE, ROUNDS, STARTS, proposed, cohort)


def fake_prefix(players, shown_target=0):
    rows=[]
    for k in range(STAGE[players]):
        moves=[(s,2) for s in range(players)]
        if k < shown_target:
            moves[0]=(0,8)
        rows.append((1,tuple(moves),1))
    return tuple(rows)


class H461Tests(unittest.TestCase):
    def test_standard_physical_4_5_6_only(self):
        self.assertEqual(ROUNDS,{4:7,5:6,6:5})
        for n in (4,5,6):
            hands=deal(n,Random(461*10000+n))
            self.assertEqual(tuple(map(len,hands)),
                             (8,8,7,7) if n==4 else (30//n,)*n)
            self.assertEqual(Counter(x for h in hands for x in h),
                             Counter({r:3 for r in range(1,11)}))
        with self.assertRaises(ValueError):
            H461Mutex(3,"add")
        with self.assertRaises(ValueError):
            H461Mutex(6,"oracle")

    def test_same_public_election_and_private_changes(self):
        for n in (4,5,6):
            public=fake_prefix(n)
            chosen=public_nominee(public,8,n)
            self.assertEqual(proposed(n,"add",(2,8),8,public,chosen,2),8)
            self.assertEqual(proposed(n,"yield",(2,8),8,public,chosen,8),2)
            self.assertEqual(proposed(n,"both",(2,8),8,public,chosen,8),2)
            self.assertEqual(proposed(n,"both",(2,8),8,public,chosen,2),8)
            self.assertEqual(proposed(n,"certified_add",(2,8),8,public,chosen,2),2)
            if n>4:
                other=(chosen+1)%n
                self.assertEqual(proposed(n,"both",(2,8),8,public,other,8),8)
            else:
                self.assertEqual(proposed(n,"both",(2,8),8,public,2,8),8)
            self.assertEqual(proposed(n,"both",(8,8),8,public,chosen,8),8)
            self.assertEqual(proposed(n,"both",(8,9),8,public,chosen,8),8)
            self.assertEqual(proposed(n,"both",(2,8),8,public[:-1],chosen,2),2)

    def test_certification_uses_public_last_two_copies(self):
        for n in (4,5,6):
            public=fake_prefix(n,shown_target=2)
            nominee=public_nominee(public,8,n)
            # Exactly two publicly spent target-8 copies, one privately held.
            # No other player can possibly contribute an 8 now.
            self.assertEqual(proposed(n,"certified_add",(2,8),8,
                                      public,nominee,2),8)
            self.assertEqual(proposed(n,"yield",(2,8),8,
                                      public,nominee,8),8)

    def test_nominee_only_and_no_changed_opening(self):
        for n in (4,5,6):
            public=fake_prefix(n)
            nominee=public_nominee(public,8,n)
            ref=lambda hand,target,history,seat,rng: min(hand)
            agent=H461Mutex(n,"both",ref)
            self.assertEqual(agent((2,8),8,public,nominee,Random(1)),8)
            self.assertEqual(agent((2,8),8,public[:-1],nominee,Random(1)),2)
            self.assertEqual(agent((2,8),8,public,99,Random(1)),2)

    def test_original_game_and_full_independent_physical_replay(self):
        for n in (4,5,6):
            for mode in ("add","yield","both","certified_add"):
                original=deal(n,Random(461000+n))
                won,history=play(original,H461Mutex(n,mode),
                                 Random(461010+n),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(original,history)>10,won)
                self.assertLessEqual(len(history),ROUNDS[n])
                self.assertTrue(all(tuple(s for s,_ in row)==tuple(range(n))
                                    for _t,row,_after in history))
        for n in (4,5,6):
            # A real end-to-end frozen tiny source job checks the cohort
            # comparison, complete replay and changed-row mechanism.
            sample=cohort(n,STARTS[n][0],games=2)
            self.assertEqual(sample["games"],2)
            self.assertEqual(len(sample["flags_hex"]["champion"]),4)


if __name__=="__main__":
    unittest.main()
