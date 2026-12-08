"""H252: skeptical altered original posterior, physically neutral r1, seed guards."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h252_noisy_coherent_six import H252Opening,H252CoherentSix,cohort,STARTS,paired_p
from standard_champions import champion_standard

class H252Tests(unittest.TestCase):
    def test_discordant_exact(self):
        self.assertEqual(paired_p(0,0),1)
        self.assertEqual(paired_p(4,4),1)
        self.assertLess(paired_p(12,0),0.01)
    def test_original_one_card_bayesian_coherence(self):
        for seed in (1761600000,1761600001,1761600002,1762600000,1762600001,1762600002):
            hands=deal(6,Random(seed))
            old,h0=play(hands,champion_standard(6),Random(seed+10000000),
                        trace=True,cards_per_turn=1)
            new,h1=play(hands,H252CoherentSix(),Random(seed+10000000),
                        trace=True,cards_per_turn=1)
            self.assertEqual(bool(independent_replay(hands,h0)>10),old)
            self.assertEqual(bool(independent_replay(hands,h1)>10),new)
            self.assertEqual(h0[:1],h1[:1])
            if len(h0)>1 and len(h1)>1:
                self.assertEqual(h0[1][0],h1[1][0])
                self.assertEqual(h0[1][2],h1[1][2])
    def test_capped_altered_posterior_never_invokes_old_h122(self):
        # Only the altered H252 likelihood is valid at round three.
        # Force an over-cap plan, then ensure the fallback does not
        # reconstruct H122's incompatible H116-conditioned posterior.
        from unittest.mock import patch
        hand=(7, 10)
        prefix=((1, tuple((p,1) for p in range(6)),1),)*3
        sentinel=lambda hand,target,history,seat,rng: hand[0]
        with patch("h252_noisy_coherent_six.exact_public_team_plan_six",
                   return_value=((),0,(0,0,0,0))), \
             patch("standard_champions.pre_h126_six",
                   return_value=sentinel), \
             patch("h252_noisy_coherent_six.pre_h191_standard",
                   side_effect=AssertionError("H116 posterior leaked")):
            self.assertEqual(H252CoherentSix()(hand,7,prefix,4,Random(0)),7)

    def test_invalid_seed(self):
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+4,2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0],201)

if __name__=="__main__":
    unittest.main()
