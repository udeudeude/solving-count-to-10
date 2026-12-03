"""Independent verification for legal six-player two-specialist experiment."""
import unittest
from collections import Counter
from random import Random

from evolved_codebook import BookSix
from exact_expectation import ExactExpectationDecision, exact_action_scores
from final_round_reservation import independent_replay
from game import deal, play
from multi_exact_six import IndependentSpecialistsSix, paired, cohort


class MultiExactSixTests(unittest.TestCase):
    def test_one_specialist_is_exact_incumbent(self):
        base = BookSix()
        candidate = IndependentSpecialistsSix(base, 1)
        control = ExactExpectationDecision(base, "target")
        for seed in range(84999000, 84999075):
            hands = deal(6, Random(seed))
            self.assertEqual(play(hands, candidate), play(hands, control))

    def test_opening_unchanged_and_second_seat_only(self):
        base = BookSix()
        policy = IndependentSpecialistsSix(base, 2, 1)
        for seed in range(84999100, 84999110):
            hands = deal(6, Random(seed))
            _, hist = play(hands, base, trace=True)
            for player in range(6):
                if len(hist) >= 4:
                    hand = list(hands[player])
                    for _, moves, _ in hist[:3]:
                        for p, v in moves:
                            if p == player:
                                hand.remove(v)
                    t = hist[2][2]
                    if len(set(hand)) == 2:
                        if player not in ((t-1)%6, t%6):
                            self.assertEqual(
                                base(tuple(hand), t, hist[:3], player, Random(0)),
                                policy(tuple(hand), t, hist[:3], player, Random(0)))
            for r, (before, moves, _) in enumerate(hist[:3]):
                for player in range(6):
                    hand = list(hands[player])
                    for _, prior, _ in hist[:r]:
                        for p, v in prior:
                            if p == player:
                                hand.remove(v)
                    self.assertEqual(
                        base(tuple(hand), before, hist[:r], player, Random(0)),
                        policy(tuple(hand), before, hist[:r], player, Random(0)))

    def test_each_local_choice_is_base_model_best_response(self):
        base = BookSix()
        policy = IndependentSpecialistsSix(base, 2, 1)
        checked = 0
        for seed in range(84999200, 84999265):
            hands = deal(6, Random(seed))
            _, hist = play(hands, base, trace=True)
            if len(hist) < 4:
                continue
            left = [list(h) for h in hands]
            for _, moves, _ in hist[:3]:
                for p, v in moves:
                    left[p].remove(v)
            t = hist[2][2]
            for p in ((t-1)%6,t%6):
                h = tuple(left[p])
                if h[0] == h[1]:
                    continue
                a,b,n = exact_action_scores(base,h,t,hist[:3],p)
                old = base(h,t,hist[:3],p,Random(1))
                new = policy(h,t,hist[:3],p,Random(1))
                scores = {h[0]:a,h[1]:b}
                self.assertGreaterEqual(scores[new], scores[old])
                checked += 1
        self.assertGreater(checked, 15)

    def test_whole_games_independently_replayed(self):
        base = BookSix()
        for seed in range(84999300,84999350):
            hands = deal(6,Random(seed))
            won,trace = play(hands,IndependentSpecialistsSix(base,2,1),
                             cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(hands,trace)>10, won)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))

    def test_public_private_boundary(self):
        # Identical *local* observation, different hypothetical opponent hands
        # never enter the policy's signature or posterior.
        base = BookSix()
        policy = IndependentSpecialistsSix(base,2,1)
        for seed in range(84999400,84999415):
            hands=deal(6,Random(seed))
            _,hist=play(hands,base,trace=True)
            if len(hist)<4:
                continue
            player=(hist[2][2]-1)%6
            hand=list(hands[player])
            for _, moves, _ in hist[:3]:
                for p,v in moves:
                    if p==player:hand.remove(v)
            local=(tuple(hand),hist[2][2],hist[:3],player)
            self.assertEqual(policy(*local,Random(4)),
                             policy(*local,Random(82911)))

    def test_small_paired_and_variance(self):
        result = cohort(84900000, 24, audit=24, controls=True)
        self.assertEqual(set(result),
                         {"single","two_adjacent","none","three_naive"})
        self.assertEqual(paired([1,0,1],[1,0,1]),(0,0,0.0,0.0))
        self.assertEqual(paired([1,1,0],[0,1,0])[:2],(1,0))
        self.assertAlmostEqual(paired([1,1,0],[0,1,0])[2],100/3)


if __name__ == "__main__":
    unittest.main()
