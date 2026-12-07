"""Independent FIVE H216 source/physical/expected-score skeptical tests."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h186_count_certificate_standard import CountCertificateCharter
from h188_count_five import H188CountFive,h188_count_five_plan
from h216_five_portfolio import (H216FivePortfolio,h216_five_plan,SEEDS,
                                 MODE,cohort)


class H216Skeptic(unittest.TestCase):
    def test_h188_posterior_identity_and_one_card_plays(self):
        for k in range(8):
            seed = 1343500000+k
            hands = deal(5,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(6,)*5)
            a,trace_a=play(hands,H188CountFive(),
                            Random(seed+10000000),trace=True,cards_per_turn=1)
            b,trace_b=play(hands,H216FivePortfolio(),
                            Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(trace_a[:4],trace_b[:4])
            self.assertEqual(independent_replay(hands,trace_a)>10,a)
            self.assertEqual(independent_replay(hands,trace_b)>10,b)
            if len(trace_a)<=4:
                continue
            old,old_mass,old_info=h188_count_five_plan(trace_a[:4],MODE,5000,2)
            tables,mass,stats=h216_five_plan(trace_a[:4])
            n,old_score,new_score,tag,changes=stats
            self.assertEqual(old_info[0],n)
            self.assertEqual(bool(old),bool(tables))
            if not tables:
                self.assertEqual(mass,0)
                self.assertEqual(trace_a,trace_b)
                continue
            self.assertEqual(mass,old_mass)
            self.assertEqual(old_info[2],old_score)
            self.assertTrue(0<=old_score<=new_score<=mass)
            self.assertGreaterEqual(changes,0)
            residual=[list(h) for h in hands]
            for _t,moves,_after in trace_a[:4]:
                self.assertEqual(tuple(p for p,_v in moves),(0,1,2,3,4))
                for seat,value in moves:
                    residual[seat].remove(value)
            self.assertEqual(tuple(map(len,residual)),(2,)*5)
            for seat in range(5):
                pair=tuple(sorted(residual[seat]))
                self.assertIn(pair,tables[seat])
                self.assertIn(pair,old[seat])
                self.assertIn(tables[seat][pair],pair)
                self.assertEqual(dict(trace_b[4][1])[seat],tables[seat][pair])

    def test_strict_input_and_prospective_seed_guard(self):
        with self.assertRaises(ValueError):
            h216_five_plan(())
        with self.assertRaises(ValueError):
            cohort(1343500000,3)
        self.assertEqual(SEEDS,(1341500000,1342500000))
        self.assertEqual(H216FivePortfolio()(
            (1,2,3),1,(),0,Random(0)),
            CountCertificateCharter(5,MODE)(
                (1,2,3),1,(),0,Random(0)))

    def test_all_primary_original_source_rules(self):
        for count in (4,5,6):
            for k in range(3):
                seed=1343600000+100*count+k
                hands=deal(count,Random(seed))
                self.assertEqual(tuple(map(len,hands)),
                    {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[count])
                policy=(H216FivePortfolio() if count==5
                        else CountCertificateCharter(count,MODE))
                won,history=play(hands,policy,Random(seed+10000000),
                                 cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,history)>10,won)
                for round_number,(_before,moves,_after) in enumerate(history):
                    self.assertEqual(tuple(p for p,_v in moves),tuple(
                        p for p,h in enumerate(hands) if len(h)>round_number))


if __name__=="__main__":
    unittest.main()
