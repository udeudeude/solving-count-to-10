"""Independent H317 SIX no-talk original-engine skeptic and exact rank-one geometry."""
import unittest
from collections import Counter
from itertools import combinations
from random import Random

from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from game import deal, play
from h317_six_collision_firewall import (
    MODES, STARTS, GAMES, NOMINATED, CAP, H317Opening,
    H317CoherentSix, h317_plan, first_diagnostics,
    exact_paired_p, cohort,
)


class H317IndependentTests(unittest.TestCase):
    def test_exact_pointwise_claim_ceiling_and_source_slot_mass(self):
        self.assertEqual(NOMINATED, (0,3))
        self.assertEqual((GAMES,CAP),(300,10000))
        self.assertEqual(MODES,("duplicate_cyclic","low"))
        self.assertEqual(STARTS,(2917170600,2918170600))
        successes=0
        for slots in combinations(range(30),3):
            copies=[sum(int(s%6==seat) for s in slots) for seat in range(6)]
            claiming=sum(copies[seat]>=2 or
                         (copies[seat]==1 and seat in NOMINATED)
                         for seat in range(6))
            self.assertLessEqual(claiming,2)
            successes += (claiming==1)
        self.assertEqual(successes,2560)
        self.assertEqual(exact_paired_p(0,0),1)
        self.assertEqual(exact_paired_p(3,0),0.25)

    def test_real_physical_30_card_deals_and_no_opponent_hand_parameter(self):
        for mode in MODES:
            policy=H317Opening(mode)
            with self.assertRaises(ValueError):
                H317Opening("posthoc")
            with self.assertRaises(ValueError):
                H317CoherentSix("posthoc")
            for j in range(25):
                seed=2916170000+j
                hands=deal(6,Random(seed))
                self.assertEqual(tuple(map(len,hands)),(5,)*6)
                counts=Counter(v for h in hands for v in h)
                self.assertEqual(counts,Counter({v:3 for v in range(1,11)}))
                moves=[]
                for seat,hand in enumerate(hands):
                    value=policy(tuple(hand),1,(),seat,Random(0))
                    self.assertIn(value,hand)
                    moves.append((seat,value))
                    if hand.count(1)>=2 or (hand.count(1)==1 and
                                             seat in NOMINATED):
                        self.assertEqual(value,1)
                    if hand.count(1)==1 and seat not in NOMINATED:
                        self.assertNotEqual(value,1)
                self.assertFalse(first_diagnostics(((1,tuple(moves),1),))
                                 ["rank1_all_lost"])
                won,hist=play(hands,policy,Random(seed+10000000),
                              trace=True,cards_per_turn=1)
                self.assertEqual(hist[0][1],tuple(moves))
                self.assertEqual(independent_replay(hands,hist)>10,won)
                self.assertFalse(first_diagnostics(hist)["rank1_all_lost"])
                self.assertTrue(all(Counter(v for _,v in hist[0][1])[r]<=2 for r in range(1,7)))

    def test_changed_opening_selfconsistent_original_posterior(self):
        eligible=0
        for mode in MODES:
            for seed in range(2916170010,2916170030):
                hands=deal(6,Random(seed))
                won,trace=play(hands,H317CoherentSix(mode),
                               Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                if len(trace)<=3:
                    continue
                public=trace[:3]
                self.assertFalse(first_diagnostics(public)["rank1_all_lost"])
                tables,mass,stats=h317_plan(public,mode)
                if not tables:
                    self.assertEqual(mass,0)
                    continue
                eligible+=1
                self.assertLessEqual(stats[1],stats[2])
                remain=[list(h) for h in hands]
                for _,moves,_ in public:
                    for seat,card in moves:
                        remain[seat].remove(card)
                for seat,hand in enumerate(remain):
                    pair=tuple(sorted(hand))
                    self.assertEqual(len(pair),2)
                    self.assertTrue(prior_play_compatible(
                        H317Opening(mode),pair,public,seat))
                    self.assertIn(pair,tables[seat])
                    self.assertIn(tables[seat][pair],pair)
        self.assertGreater(eligible,0)

    def test_short_original_paired_cohort(self):
        for mode in MODES:
            out=cohort(STARTS[0],mode,6,audit=6)
            self.assertTrue(out["rank_one_triple_firewall_exact_pointwise"])
            self.assertTrue(out["every_original_game_independently_replayed"])
            self.assertEqual(out["counts"]["H317_rank1_all_lost"],0)
            self.assertTrue(out["protected_ranks_1_to_6_pointwise"])
            self.assertFalse(out["untouched_holdouts_used"])
            with self.assertRaises(ValueError):
                cohort(STARTS[0]+1,mode,2,audit=0)


if __name__ == "__main__":
    unittest.main()
