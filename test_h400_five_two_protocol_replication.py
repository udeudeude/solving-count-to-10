"""H400 frozen source and all-count one-card engine skeptical invariants."""
import unittest
from random import Random
from collections import Counter
from game import deal,play
from final_round_reservation import independent_replay
from h216_five_portfolio import H216FivePortfolio
from h396_five_early_window import H396Five
from h398_five_shadow_insurance import H398ShadowFive
from h400_five_two_protocol_replication import STARTS,GAMES,cohort

class H400Tests(unittest.TestCase):
    def test_registration_and_no_overlap(self):
        self.assertEqual(GAMES,1500)
        self.assertEqual(STARTS,(20404000000,20404030000))
        self.assertGreater(STARTS[1]-STARTS[0],GAMES)
        for seed in (20403400000,20403410000,20403600000,20403610000):
            self.assertTrue(all(not s<=seed<s+GAMES for s in STARTS))
        with self.assertRaises(ValueError):cohort(STARTS[0]+1,2,0)
        with self.assertRaises(ValueError):cohort(STARTS[0],GAMES+1,0)

    def test_previous_observed_development_deal_replay(self):
        # Old, already observed H398 cohort, NEVER new H400 frozen seeds.
        seed=20403610007
        hands=deal(5,Random(seed))
        flags=[]
        traces=[]
        for policy in (H216FivePortfolio(),H396Five("bayes"),H398ShadowFive()):
            won,history=play(hands,policy,Random(seed+10000000),
                             cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(hands,history)>10,won)
            self.assertTrue(won or len(history)==6)
            flags.append(won)
            traces.append(history)
        self.assertEqual(traces[0][:3],traces[1][:3])
        self.assertEqual(traces[1][:4],traces[2][:4])
        self.assertEqual(flags,[False,True,True])

    def test_primary_standard_all_counts_seat_and_deck(self):
        for players,sizes in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            hands=deal(players,Random(20403990000+players))
            self.assertEqual(tuple(map(len,hands)),sizes)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
            won,h=play(hands,lambda hand,target,history,seat,rng:min(hand),
                       Random(20403990000),cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(hands,h)>10,won)
            self.assertTrue(won or len(h)==min(sizes))
            self.assertTrue(all(tuple(s for s,_ in moves)==tuple(range(players))
                                for _t,moves,_after in h))

if __name__=="__main__":unittest.main()
