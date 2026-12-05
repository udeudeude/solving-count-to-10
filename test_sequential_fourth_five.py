"""Independent source-engine and labeled-card FIVE specialist tests."""
import unittest
from random import Random
from game import deal,play
from fourth_five import fourth_seat
from fifth_five import fifth_seat
from final_round_reservation import independent_replay
from policy_conditioned_posterior import actual_shield, ConditionedFifth, PolicyConditionedPosterior
from sequential_fourth_five import CachedFifth, SequentialFourthFive
from test_policy_conditioned_posterior import penultimate,literal_brute

class SequentialFifthTests(unittest.TestCase):
    def test_distinct_public_seats(self):
        for t in range(1,11):
            self.assertNotEqual(fourth_seat(t),fifth_seat(t))

    def test_frozen_first_specialist_identical(self):
        shield=actual_shield(5)
        for seed in (431500014,432500733):
            hands=deal(5,Random(seed))
            old=play(hands,ConditionedFifth(shield),Random(seed+10_000_000),
                     trace=True,cards_per_turn=1)
            new=play(hands,CachedFifth(shield),Random(seed+10_000_000),
                     trace=True,cards_per_turn=1)
            self.assertEqual(old,new)

    def test_public_history_and_original_engine(self):
        shield=actual_shield(5)
        for seed in (431500014,432500733,411500947):
            hands=deal(5,Random(seed))
            won,h=play(hands,SequentialFourthFive(shield),
                       Random(seed+10_000_000),trace=True,cards_per_turn=1)
            _,ref=play(hands,CachedFifth(shield),
                       Random(seed+10_000_000),trace=True,cards_per_turn=1)
            self.assertEqual(h[:4],ref[:4])
            self.assertEqual(won,independent_replay(hands,h)>10)
            self.assertTrue(all(len(moves)==5 for _,moves,_ in h))

    def test_modified_team_labeled_enumeration(self):
        shield=actual_shield(5)
        episode=next(penultimate(seed,5,shield)
                     for seed in range(431500000,431500200)
                     if penultimate(seed,5,shield) is not None)
        _,remaining,h=episode
        t=h[-1][2]
        me=fourth_seat(t)
        hand=tuple(remaining[me])
        reference=CachedFifth(shield)
        post=PolicyConditionedPosterior(5,reference,hand,h,me)
        self.assertTrue(post.supports(remaining))
        self.assertEqual(post.scores(),literal_brute(
            5,reference,me,hand,h,post.counts))
        if hand[0]!=hand[1]:
            a,b,_=post.scores()
            old=reference(hand,t,h,me,Random(0))
            new=SequentialFourthFive(shield)(hand,t,h,me,Random(0))
            scores={hand[0]:a,hand[1]:b}
            self.assertGreaterEqual(scores[new],scores[old])

if __name__=="__main__":
    unittest.main()
