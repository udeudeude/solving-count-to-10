"""Independent mathematical counterexample and full physical STANDARD checks."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from h588_self_occlusion_guard import (
    self_occluded_gap, alternative, public_spent,
    first_change_certificate, H588Guard)
from standard_champions import champion_standard


class H588SkepticalTests(unittest.TestCase):
    @staticmethod
    def witness():
        # First row collides 4/4 and 8/8, so target stays 1;
        # second row uniquely counts 1, 2, 3 and leaves target 4.
        public = ((1, ((0, 8), (1, 4), (2, 4), (3, 8)), 1),
                  (1, ((0, 1), (1, 2), (2, 3), (3, 5)), 4))
        first = [8, 1, 4, 8, 10, 6, 7, 9]
        initials = ((4, 2), (4, 3), (8, 5))
        stock = Counter({r: 3 for r in range(1, 11)})
        stock.subtract(first)
        for pair in initials:
            stock.subtract(pair)
        assert min(stock.values()) >= 0
        pool = [r for r in range(1, 11) for _ in range(stock[r])]
        assert len(pool) == 16
        hands = [first, list(initials[0]) + pool[:6],
                 list(initials[1]) + pool[6:11],
                 list(initials[2]) + pool[11:]]
        assert tuple(map(len, hands)) == (8, 8, 7, 7)
        assert Counter(v for h in hands for v in h) == Counter({r:3 for r in range(1,11)})
        return hands, public

    def test_physical_witness(self):
        hands, public = self.witness()
        left = [list(x) for x in hands]
        for t, moves, after in public:
            self.assertEqual(t, 1)
            for s, r in moves:
                left[s].remove(r)
        self.assertEqual(left[0], [4, 8, 10, 6, 7, 9])
        gap = self_occluded_gap(left[0], 4, public, 8)
        self.assertEqual(gap, (4,))
        self.assertEqual(public_spent(public)[8], 2)
        self.assertEqual(alternative(left[0],4,public,8,gap,"bridge"), 4)
        self.assertEqual(alternative(left[0],4,public,8,gap,"shelter"), 4)
        # Exhaust every simultaneous reply combination of other seats.
        # None can supply needed 4; using final 8 destroys its rank.
        for a,b,c in product(*[set(h) for h in left[1:]]):
            self.assertNotIn(4, (a,b,c))
            shown = public_spent(public)
            shown.update((8,a,b,c))
            self.assertEqual(shown[8], 3)
            self.assertNotIn(4, (8,a,b,c))
        old = public + ((4, ((0,8),(1,left[1][0]),(2,left[2][0]),(3,left[3][0])), 4),)
        new = public + ((4, ((0,4),(1,left[1][0]),(2,left[2][0]),(3,left[3][0])), 6),)
        i, changed = first_change_certificate(hands,old,new)
        self.assertEqual(i, 2)
        self.assertEqual(changed, [(0,8,4,(4,))])

    def test_negative_controls_and_turn_order(self):
        hands, public = self.witness()
        own = [4,8,10,6,7,9]
        self.assertEqual(self_occluded_gap(own,4,public,4), ())
        self.assertEqual(self_occluded_gap(own,4,public,10), ())
        self.assertEqual(self_occluded_gap(own,9,public,8), ())
        self.assertEqual(self_occluded_gap([8,10,6,7,9],4,public,8), ())
        self.assertEqual(self_occluded_gap(own,4,public,8), (4,))

    def test_strict_original_four_rescue_against_highest_control(self):
        # Frozen original deck, actual seven-round physical game.
        # This proves that the local certificate is nonvacuous, not that
        # the qualified H384 champion can be improved on this seed.
        from game import highest
        from final_round_reservation import independent_replay
        seed = 20588641724
        hands = deal(4, Random(seed))
        old_win, old = play(hands, highest, Random(seed+10000000),
                            cards_per_turn=1, trace=True)
        guard = H588Guard(4,"shelter")
        guard.incumbent = highest
        new_win, new = play(hands, guard, Random(seed+10000000),
                            cards_per_turn=1, trace=True)
        self.assertFalse(old_win)
        self.assertTrue(new_win)
        self.assertEqual(len(new), 7)
        self.assertEqual(first_change_certificate(hands,old,new),
                         (1, [(0,10,1,(9,))]))
        self.assertEqual((independent_replay(hands, old)>10), old_win)
        self.assertEqual((independent_replay(hands, new)>10), new_win)

    def test_original_four_five_six_engine_and_legal_candidate(self):
        for players in (4,5,6):
            hands = deal(players, Random(20588810000 + players))
            self.assertEqual(tuple(map(len,hands)),
                (8,8,7,7) if players==4 else (30//players,)*players)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({r:3 for r in range(1,11)}))
            reference, trace = play(hands, champion_standard(players),
                                    Random(61), cards_per_turn=1, trace=True)
            candidate, test = play(hands, H588Guard(players,"bridge"),
                                    Random(61), cards_per_turn=1, trace=True)
            i, changed = first_change_certificate(hands, trace, test)
            if i is not None:
                self.assertTrue(changed)
                self.assertFalse(reference)
            self.assertTrue(candidate in (True,False))
            self.assertLessEqual(len(test), {4:7,5:6,6:5}[players])
            self.assertTrue(all(tuple(s for s,_ in moves)==tuple(range(players))
                                for _,moves,_ in test))


if __name__ == "__main__":
    unittest.main()
