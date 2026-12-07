"""H210 independent original-engine, posterior and no-hidden-input checks."""
import unittest
from random import Random

from game import deal,play
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from h150_fanout_prefix_ceiling import opening_only
from h209_active_parity_signal_standard import H209Signal,MODES
from h210_coherent_parity_six import H210CoherentParitySix,cohort,SEEDS


class H210Skeptic(unittest.TestCase):
    def test_same_public_opening_and_all_one_card_seats(self):
        for mode in MODES:
            for seed in range(5):
                cards=deal(6,Random(1477000000+seed))
                naive=H209Signal(6,mode)
                coherent=H210CoherentParitySix(mode)
                w0,h0=play(cards,naive,Random(seed),trace=True,cards_per_turn=1)
                w1,h1=play(cards,coherent,Random(seed),trace=True,cards_per_turn=1)
                self.assertEqual(h0[:3],h1[:3])
                self.assertEqual(independent_replay(cards,h1)>10,w1)
                for _t,moves,_a in h1:
                    self.assertEqual(tuple(s for s,_v in moves),tuple(range(6)))

    def test_true_private_pair_in_own_full_opening_posterior(self):
        count=0
        for mode in MODES:
            for seed in range(10):
                cards=deal(6,Random(1477200000+seed))
                target,history,residual=opening_only(cards,6,H209Signal(6,mode))
                if len(history)!=3 or target>10:
                    continue
                count+=1
                for seat,pair in enumerate(residual):
                    self.assertTrue(prior_play_compatible(
                        H209Signal(6,mode),tuple(sorted(pair)),history,seat))
                tables,mass,stats=exact_public_team_plan_six(
                    history,10000,2,"best","h210_parity_"+mode,
                    "initial","portfolio")
                if tables:
                    self.assertGreater(mass,0)
                    self.assertGreaterEqual(stats[2],stats[1])
                    for seat,pair in enumerate(residual):
                        self.assertIn(tuple(sorted(pair)),tables[seat])
        self.assertGreater(count,3)

    def test_frozen_small_paired_run_and_bad_inputs(self):
        self.assertRaises(ValueError,H210CoherentParitySix,"not_mode")
        self.assertRaises(ValueError,H210CoherentParitySix,"odd_holder",100)
        a=cohort(SEEDS[0],2,audit=2)
        self.assertEqual(len(a["coherent_odd_holder"]),2)
        self.assertEqual(len(a["coherent_even_holder"]),2)


if __name__=="__main__":
    unittest.main()
