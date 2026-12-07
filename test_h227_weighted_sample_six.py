"""H227 independent skeptical checks: rules, original likelihood, public codebook."""
import unittest
from collections import Counter
from math import factorial
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h196_bidirectional_six import H196BidirectionalSix
from exact_public_team_six import exact_public_team_plan_six
from h227_weighted_sample_six import (
    PublicWeightedSix, H227SampleCapSix, fixed_public_seed,
    h227_plan, physical_seat_factor)


def public_at(seed):
    hands = deal(6, Random(seed))
    win, history = play(hands, H196BidirectionalSix(),
                        Random(seed+10000000), trace=True, cards_per_turn=1)
    assert len(history) >= 3
    return hands, history


class H227Skeptical(unittest.TestCase):
    def test_one_card_original_physical_engine_every_priority_count(self):
        for players, expected in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            seed = 1583600000+players
            physical = deal(players, Random(seed))
            self.assertEqual(tuple(map(len, physical)), expected)
            self.assertEqual(Counter(v for h in physical for v in h),
                             Counter({v:3 for v in range(1,11)}))
            won, history = play(physical, champion_standard(players),
                                Random(seed+10000000), cards_per_turn=1, trace=True)
            self.assertEqual(independent_replay(physical, history)>10, won)
            for rnd, (_target, moves, _after) in enumerate(history):
                self.assertEqual(tuple(p for p,_ in moves),
                    tuple(p for p,size in enumerate(expected) if size>rnd))

    def test_exact_original_likelihood_not_residual_redeal(self):
        self.assertEqual(physical_seat_factor((1,2,3), (4,5)),120)
        self.assertEqual(physical_seat_factor((1,1,2), (1,2)),10)
        # This public transcript is exact-eligible, not over cap.
        hands, trace = public_at(1571600003)
        public = trace[:3]
        model = PublicWeightedSix(public)
        self.assertFalse(model.extinct)
        self.assertGreater(model.worlds,0)
        self.assertLessEqual(model.worlds,10000)
        exact, mass, info = exact_public_team_plan_six(
            public,10000,2,"best","h116","initial","portfolio")
        self.assertTrue(exact)
        self.assertEqual(model.worlds,info[0])
        # One model counts per-seat 5!/denominator; the other 6**10/denom.
        self.assertEqual(model.weight*(6**10),mass*(factorial(5)**6))
        residual=[list(hand) for hand in hands]
        for _before,moves,_after in public:
            for seat,rank in moves:
                residual[seat].remove(rank)
        for seat,pair in enumerate(residual):
            self.assertIn(tuple(sorted(pair)),[o[0] for o in model.options[seat]])
        rng=Random(7801)
        for _ in range(25):
            selection=model.draw(rng)
            self.assertEqual(len(selection),6)
            counts=Counter(v for seat,idx in enumerate(selection)
                           for v in model.options[seat][idx][0])
            self.assertEqual(tuple(counts[v] for v in range(1,11)),
                             model.remaining)
        self.assertEqual(h227_plan(public)[0],())

    def test_only_cap_is_changed_and_public_plan_is_identical_for_all_seats(self):
        hands, trace=public_at(1571600049)  # H226 cap-and-viable witness
        public=trace[:3]
        model=PublicWeightedSix(public)
        self.assertGreater(model.worlds,10000)
        self.assertFalse(model.extinct)
        one, info=h227_plan(public)
        self.assertEqual(info[0],model.worlds)
        self.assertEqual((one,info),h227_plan(tuple(public)))
        self.assertEqual(fixed_public_seed(public),
                         fixed_public_seed(tuple(public)))
        residual=[list(hand) for hand in hands]
        for _before,moves,_after in public:
            for seat,rank in moves:residual[seat].remove(rank)
        chosen={}
        actor=H227SampleCapSix()
        for seat,hand in enumerate(residual):
            pair=tuple(sorted(hand))
            self.assertIn(pair,one[seat])
            self.assertIn(one[seat][pair],pair)
            chosen[seat]=actor(tuple(hand),public[-1][2],public,seat,Random(19))
            self.assertEqual(chosen[seat],one[seat][pair])

        # Different true private hands but identical public history never
        # alter the common tables for other seats.
        for seat in range(6):
            for pair,expected in one[seat].items():
                got=actor(pair,public[-1][2],public,seat,Random(999))
                self.assertEqual(got,expected)

    def test_reject_bad_public_history(self):
        fabricated=tuple((1,tuple((s,10) for s in range(6)),1)
                         for _ in range(3))
        with self.assertRaises(ValueError):
            PublicWeightedSix(fabricated)
        bad=list(fabricated)
        bad[0]=(1,((0,10),(1,10),(2,10),(3,10),(3,10),(5,10)),1)
        with self.assertRaises(ValueError):
            PublicWeightedSix(tuple(bad))


if __name__=="__main__":
    unittest.main()
