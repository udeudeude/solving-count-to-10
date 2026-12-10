"""H191 skeptical checks for double promotion and frozen historical controls.

Critical: H186 CountCertificateCharter must NOT reference moving champion;
otherwise once H189/H188 are promoted construction recursively refers to itself.
"""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard,pre_h191_standard,pre_h218_five,pre_h222_four,pre_h395_four,CHAMPION_EVIDENCE
from h154_reserve_four import H154ReserveFour
from h156_reserve_five import H156ReserveFive
from h189_count_four import H189CountFour
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from h384_early_slot_coherent_four import H384CoherentFour
from h188_count_five import H188CountFive
from h216_five_portfolio import H216FivePortfolio
from h186_count_certificate_standard import CountCertificateCharter


class H191Tests(unittest.TestCase):
    def test_types_are_correct_and_historical_baseline_frozen(self):
        self.assertIsInstance(champion_standard(4),H384CoherentFour)
        self.assertIsInstance(pre_h395_four(),H262CoherentFour)
        self.assertIsInstance(H220CoherentFour(),H220CoherentFour)  # frozen predecessor remains accessible
        self.assertIsInstance(pre_h222_four(),H189CountFour)
        self.assertIsInstance(champion_standard(5),H216FivePortfolio)
        self.assertIsInstance(pre_h218_five(),H188CountFive)
        self.assertIsInstance(pre_h191_standard(4),H154ReserveFour)
        self.assertIsInstance(pre_h191_standard(5),H156ReserveFive)
        self.assertIn("H384",CHAMPION_EVIDENCE[4][0])
        self.assertIn("H263",CHAMPION_EVIDENCE[4][0])
        self.assertIn("H216",CHAMPION_EVIDENCE[5][0])
        with self.assertRaises(ValueError):pre_h191_standard(3)

    def test_count_reference_never_recurses(self):
        for p,old_type in ((4,H154ReserveFour),(5,H156ReserveFive)):
            self.assertIsInstance(
                CountCertificateCharter(p,"count_rotate_certificate").reference,old_type)
            self.assertNotIsInstance(
                CountCertificateCharter(p,"count_rotate_certificate").reference,
                type(champion_standard(p)))

    def test_source_engine_on_same_original_deals(self):
        for p in (4,5,6):
            for seed in range(1019100000+1000*p,1019100006+1000*p):
                hands=deal(p,Random(seed))
                for policy in (champion_standard(p),pre_h191_standard(p)):
                    won,trace=play(hands,policy,Random(seed+10000000),
                                   cards_per_turn=1,trace=True)
                    self.assertEqual((independent_replay(hands,trace)>10),won)
                    self.assertTrue(all(tuple(x for x,_ in moves)==
                        tuple(q for q in range(p) if len(hands[q])>r)
                        for r,(_t,moves,_a) in enumerate(trace)))

    def test_historical_control_is_replayable_after_promotion(self):
        from h190_standard_holdout import cohort
        for p in (4,5):
            (rescues,regressions),out=cohort(p,1019200000+p*1000,2,audit=2)
            self.assertEqual(rescues-regressions,
                sum(out["challenger"])-sum(out["champion"]))


if __name__=='__main__':unittest.main()
