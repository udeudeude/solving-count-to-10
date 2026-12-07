"""H218 independent original FIVE champion controls; no holdout peeking."""
import unittest
from random import Random
from game import deal,play
from h188_count_five import H188CountFive
from h216_five_portfolio import H216FivePortfolio
from h218_five_confirmation import SEEDS,COUNT,cohort
from final_round_reservation import independent_replay
from standard_champions import champion_standard


class H218Skeptic(unittest.TestCase):
    def test_frozen_policies_and_no_test_holdout_peeking(self):
        self.assertEqual(SEEDS,(1361500000,1362500000))
        self.assertEqual(COUNT,4000)
        # The historic challenger/control remain frozen; the current
        # champion legitimately changes after both H218 blocks pass.
        self.assertEqual(type(champion_standard(5)).__name__,"H216FivePortfolio")
        self.assertRaises(ValueError,cohort,1363500000,2)
        self.assertRaises(ValueError,cohort,SEEDS[0],4001)
        self.assertEqual(H188CountFive().mode,"count_rotate_certificate")
        self.assertEqual(H188CountFive().cap,5000)
        self.assertEqual(H188CountFive().passes,2)

    def test_original_deal_untouched_opening_and_all_active_seats(self):
        for players in (4,5,6):
            for k in range(4):
                seed=1363500000+players*100+k
                hands=deal(players,Random(seed))
                self.assertEqual(tuple(map(len,hands)),
                    {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[players])
                strategies = ([H188CountFive(),H216FivePortfolio()]
                              if players==5 else [champion_standard(players)])
                tracks=[]
                for strategy in strategies:
                    won,trace=play(hands,strategy,Random(seed+10000000),
                                   cards_per_turn=1,trace=True)
                    self.assertEqual(independent_replay(hands,trace)>10,won)
                    for round_number,(_before,moves,_after) in enumerate(trace):
                        self.assertEqual(tuple(p for p,_v in moves),tuple(
                            p for p,h in enumerate(hands) if len(h)>round_number))
                    tracks.append(trace)
                if players==5:
                    self.assertEqual(tracks[0][:4],tracks[1][:4])


if __name__=="__main__":
    unittest.main()
