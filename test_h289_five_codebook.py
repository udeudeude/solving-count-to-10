"""H289 FIVE independent original-deal/private-information skeptical checks."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h216_five_portfolio import H216FivePortfolio,h216_five_plan
from h289_five_codebook import H289FiveCodebook,h289_five_plan,SEEDS,GAMES

class H289Skeptical(unittest.TestCase):
    def test_frozen_seeds_and_original_five_rules(self):
        self.assertEqual(GAMES,400)
        self.assertGreater(SEEDS[1]-SEEDS[0],GAMES)
        for k in range(20):
            physical=deal(5,Random(2035890000+k))
            self.assertEqual(tuple(map(len,physical)),(6,)*5)
            self.assertEqual([sum(v==x for h in physical for v in h)
                              for x in range(1,11)],[3]*10)

    def test_unchanged_opening_and_physical_replay(self):
        base=H216FivePortfolio()
        new=H289FiveCodebook()
        for k in range(22):
            seed=2035892000+k
            hands=deal(5,Random(seed))
            a,at=play(hands,base,Random(seed+10000000),trace=True,cards_per_turn=1)
            b,bt=play(hands,new,Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(at[:4],bt[:4])
            self.assertEqual(independent_replay(hands,at)>10,a)
            self.assertEqual(independent_replay(hands,bt)>10,b)
            for t in (at,bt):
                for _target,moves,_after in t:
                    self.assertEqual(tuple(s for s,_ in moves),tuple(range(5)))

    def test_original_deck_posterior_mass_support_and_exact_score(self):
        valid=improved=0
        for k in range(50):
            seed=2035893000+k
            hands=deal(5,Random(seed))
            _won,trace=play(hands,H216FivePortfolio(),
                             Random(seed+10000000),trace=True,cards_per_turn=1)
            if len(trace)<=4:continue
            public=tuple(trace[:4])
            incumbent,old_mass,old_stats=h216_five_plan(public)
            candidate,new_mass,new_stats=h289_five_plan(public)
            self.assertEqual(old_mass,new_mass)
            self.assertEqual(old_stats[0],new_stats[0])
            if not incumbent:
                self.assertFalse(candidate)
                continue
            self.assertGreaterEqual(new_stats[2],old_stats[2])
            remain=[list(h) for h in hands]
            for _t,moves,_a in public:
                for seat,card in moves:
                    remain[seat].remove(card)
            for seat,hand in enumerate(remain):
                own=tuple(sorted(hand))
                self.assertIn(own,incumbent[seat])
                self.assertIn(own,candidate[seat])
                self.assertIn(candidate[seat][own],own)
            valid+=1
            improved+=int(new_stats[2]>old_stats[2])
        self.assertGreater(valid,0)
        print("H289_EXACT eligible",valid,"strict_posterior_gains",improved)

if __name__=="__main__":
    unittest.main()
