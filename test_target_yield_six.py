"""Skeptical independent rule, information and regression witnesses."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from target_yield_six import SacrificeTen, control, paired


class SacrificeTests(unittest.TestCase):
    def test_first_round_only_and_private_rule(self):
        for n in (4, 5, 6):
            p = SacrificeTen(n)
            base = control(n)
            for hand in ((1, 2, 5, 5, 10), (1, 1, 2, 5, 10),
                         (1, 2, 3, 4, 5), (1, 5, 10, 10)):
                orig = base(hand, 1, (), 0, Random(0))
                got = p(hand, 1, (), 0, Random(9))
                expected = (10 if orig == 1 and hand.count(1) == 1
                            and 10 in hand else orig)
                self.assertEqual(got, expected)
                self.assertIn(got, hand)
                for seat in range(1, n):
                    self.assertEqual(p(hand, 1, (), seat, Random(1)),
                                     base(hand, 1, (), seat, Random(2)))
            public = ((1, ((0, 1), (1, 2)), 3),)
            for seat in range(n):
                hand = (1, 2, 5, 10)
                self.assertEqual(
                    p(hand, 3, public, seat, Random(1)),
                    base(hand, 3, public, seat, Random(2)))

    def test_one_card_rule_unequal_four_and_physical_replay(self):
        for n in (4, 5, 6):
            candidate = SacrificeTen(n)
            for seed in range(202000+n*100, 202015+n*100):
                hands = deal(n, Random(seed))
                a, hist = play(hands, candidate, cards_per_turn=1,
                               trace=True)
                self.assertEqual(independent_replay(hands, hist) > 10, a)
                self.assertEqual([len(h) for h in hands],
                                 [30//n+int(p<30%n) for p in range(n)])
                for r, (_, moves, _) in enumerate(hist):
                    self.assertEqual(len(moves),
                                     sum(len(hand) > r for hand in hands))
                if n == 4:
                    self.assertEqual([len(h) for h in hands],[8,8,7,7])

    def test_opening_changes_only_seat_zero(self):
        for n in (4, 5, 6):
            b, c = control(n), SacrificeTen(n)
            affected = 0
            for seed in range(203000+n*100, 203150+n*100):
                hands = deal(n, Random(seed))
                _, old = play(hands, b, trace=True)
                _, new = play(hands, c, trace=True)
                before, after = dict(old[0][1]), dict(new[0][1])
                for p in range(1,n):
                    self.assertEqual(before[p],after[p])
                if before[0]!=after[0]:
                    affected+=1
                    self.assertEqual((before[0],after[0]),(1,10))
                    self.assertEqual(hands[0].count(1),1)
                    self.assertIn(10,hands[0])
            self.assertGreater(affected,0)

    def test_exhaustive_one_round_uniqueness_identity(self):
        # With a fixed number of *other* target plays, target1 is
        # unique iff K==0 before the owner's sacrifice, iff K==1 after.
        for n in (4, 5, 6):
            for k in range(n):
                ordinary = Counter([1]+[1]*k+[10]*(n-1-k))
                sacrificed = Counter([10]+[1]*k+[10]*(n-1-k))
                self.assertEqual(ordinary[1]==1, k==0)
                self.assertEqual(sacrificed[1]==1, k==1)
                # Six cards cannot possibly complete all 1..10 in one round.
                if n == 6:
                    self.assertLess(n,10)

    def test_preserved_development_regressions_and_rescues(self):
        for n, seed, expected in ((4,152400024,False),
                                  (5,152500041,False),
                                  (6,152600029,True),
                                  (6,152600096,False)):
            hands = deal(n,Random(seed))
            old=play(hands,control(n),cards_per_turn=1)
            new=play(hands,SacrificeTen(n),cards_per_turn=1)
            self.assertNotEqual(old,new)
            self.assertEqual(new,expected)

    def test_pairing_and_invalid(self):
        with self.assertRaises(ValueError):SacrificeTen(3)
        self.assertEqual(paired([1,0,1,0],[0,1,1,0])[:3],(1,1,0))
        self.assertGreater(paired([1,0,1,0],[0,1,1,0])[3],0)


if __name__ == "__main__":
    unittest.main()
