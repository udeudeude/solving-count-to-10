"""Independent H348 skeptical chart, theorem, and original-game checks."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h345_first_rank_occupancy_optimum import evaluate
from h348_single_nominee_safe_chart_six import (
    NOMINEES, MODES, STARTS, GAMES, H348Opening, H348CoherentSix,
    safe_values, first_card, h348_plan, cohort,
)
from exact_belief import prior_play_compatible


class H348SourceSkeptic(unittest.TestCase):
    def test_six_protected_ranks_with_single_nominee_cannot_cover_every_hand(self):
        # Combinatorial covering obstruction: 1+5*2 <= 11 permits
        # over six seats. Some seat has <=1 permission among ranks1..6,
        # leaving >=5 forbidden ranks. Those five distinct cards form a
        # feasible original private hand with no legal certified action.
        chart=((0,), (1,4), (2,5), (3,0), (4,1), (5,2))
        self.assertEqual(sum(map(len, chart)),11)
        owned=[sum(seat in row for row in chart) for seat in range(6)]
        self.assertLessEqual(min(owned),1)
        bad_seat=owned.index(min(owned))
        forbidden=tuple(v for v,row in enumerate(chart,1)
                        if bad_seat not in row)
        self.assertGreaterEqual(len(forbidden),5)
        witness=forbidden[:5]
        self.assertEqual(len(witness),len(set(witness)))
        self.assertTrue(all(witness.count(v)==1 for v in witness))
        self.assertFalse(any(
            witness.count(v)>=2 or bad_seat in chart[v-1]
            for v in witness
        ))

    def test_constructive_five_rank_chart_covers_every_legal_private_hand(self):
        self.assertEqual(len(NOMINEES),5)
        for seat in range(6):
            self.assertTrue(any(seat in nom for nom in NOMINEES))
            count=0
            for hand in combinations_with_replacement(range(1,11),5):
                if any(hand.count(v)>3 for v in range(1,11)):
                    continue
                allowed=safe_values(hand,seat)
                self.assertTrue(allowed,(seat,hand))
                for mode in MODES:
                    chosen=first_card(hand,seat,mode)
                    self.assertIn(chosen,allowed)
                    self.assertIn(chosen,hand)
                    # H345 exact own-multiplicity rule:
                    copies=hand.count(1)
                    should_claim=(copies>=2 or (copies==1 and seat==0))
                    self.assertEqual(chosen==1,should_claim)
                count+=1
            self.assertGreater(count,1500)

    def test_exact_one_two_nominee_tradeoff_is_not_an_approval_to_spend_twice(self):
        caps=(5,)*6
        doubles=(1,)*6
        one=evaluate(caps,(1,0,0,0,0,0),doubles)
        two=evaluate(caps,(1,0,0,1,0,0),doubles)
        self.assertEqual(one[0],2560)
        self.assertEqual(two[0],2560)
        self.assertEqual(one[1],250)
        self.assertEqual(two[1],1000)

    def test_original_games_protect_first_five_ranks_and_honor_all_seats(self):
        for mode in MODES:
            reached=0
            for offset in range(20):
                seed=13843000000+offset
                actual=deal(6,Random(seed))
                won,transcript=play(actual,H348CoherentSix(mode),
                                  Random(seed+10_000_000),
                                  cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(actual,transcript)>10,won)
                self.assertLessEqual(len(transcript),5)
                self.assertTrue(all(tuple(p for p,_ in actions)==tuple(range(6))
                                    for _,actions,_ in transcript))
                self.assertTrue(all(Counter(v for _,v in transcript[0][1])[rank]<=2
                                    for rank in range(1,6)))
                if len(transcript)>3:
                    reached+=1
                    prefix=transcript[:3]
                    tables,mass,info=h348_plan(prefix,mode)
                    if not tables:continue
                    residual=[list(h) for h in actual]
                    for _before,plays,_after in prefix:
                        for seat,rank in plays:
                            residual[seat].remove(rank)
                    for seat,hand in enumerate(residual):
                        pair=tuple(sorted(hand))
                        self.assertTrue(prior_play_compatible(
                            H348Opening(mode),pair,prefix,seat))
                        self.assertIn(pair,tables[seat])
                        self.assertEqual(dict(transcript[3][1])[seat],
                                         tables[seat][pair])
            self.assertGreater(reached,0)

    def test_frozen_cohort_guard_and_physical_small_verification(self):
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+1,2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0],GAMES+1)
        with self.assertRaises(ValueError):
            h348_plan((),MODES[0])
        tiny=cohort(STARTS[0],2,audit=2)
        self.assertEqual(tiny["games"],2)
        self.assertTrue(tiny["full_independent_replay"])


if __name__=="__main__":
    unittest.main()
