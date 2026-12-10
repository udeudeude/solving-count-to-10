"""Skeptical independent FIVE original-deck H364 coupled pair-flip audit."""
from collections import Counter
from random import Random
import unittest
from game import deal, play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from h186_count_certificate_standard import CountCertificateCharter
from h216_five_portfolio import H216FivePortfolio, h216_five_plan
from h364_five_two_flip_portfolio import (
    H364FivePairFlip, h364_five_plan, h364_cohort, STARTS_H364,
    h364_exact_p,
)


class H364FiveSkeptic(unittest.TestCase):
    def test_original_one_card_five_rules_and_replay(self):
        for seed in range(15):
            physical=deal(5, Random(191750000+seed))
            self.assertEqual(tuple(map(len,physical)),(6,6,6,6,6))
            self.assertEqual(Counter(v for h in physical for v in h),
                             Counter({v:3 for v in range(1,11)}))
            for policy in (H216FivePortfolio(), H364FivePairFlip()):
                won,hist=play(physical,policy,Random(707+seed),
                              trace=True,cards_per_turn=1)
                self.assertEqual((independent_replay(physical,hist)>10),won)
                self.assertLessEqual(len(hist),6)
                if not won:
                    self.assertEqual(len(hist),6)
                for _before,moves,_after in hist:
                    self.assertEqual(tuple(seat for seat,_ in moves),
                                     tuple(range(5)))

    def test_prefix_identical_on_new_original_private_deals(self):
        for seed in range(16):
            physical=deal(5,Random(191760000+seed))
            a,old=play(physical,H216FivePortfolio(),trace=True)
            b,new=play(physical,H364FivePairFlip(),trace=True)
            self.assertEqual(old[:4],new[:4])
            self.assertEqual((independent_replay(physical,new)>10),b)

    def test_true_original_posterior_support_and_strict_dominance(self):
        actual=0
        for seed in range(12):
            physical=deal(5,Random(191770000+seed))
            _,history=play(physical,H216FivePortfolio(),trace=True)
            if len(history)<5:
                continue
            public=tuple(history[:4])
            old,ma,info=h216_five_plan(public)
            new,mb,newinfo=h364_five_plan(public)
            self.assertEqual(ma,mb)
            self.assertEqual(info[0],newinfo[0])
            self.assertGreaterEqual(newinfo[2],info[2])
            self.assertLessEqual(newinfo[2],mb)
            self.assertEqual(newinfo[5]>0, newinfo[2]>info[2])
            self.assertLessEqual(newinfo[5],2)
            self.assertEqual(len(newinfo),8)
            real=[list(h) for h in physical]
            for _before,moves,_after in public:
                for seat,value in moves:
                    real[seat].remove(value)
            reference=CountCertificateCharter(5,"count_rotate_certificate")
            for seat,hand in enumerate(real):
                own=tuple(sorted(hand))
                self.assertEqual(len(own),2)
                self.assertTrue(prior_play_compatible(reference,own,public,seat))
                if new:
                    self.assertIn(own,new[seat])
                    self.assertIn(new[seat][own],own)
            actual+=1
        self.assertGreater(actual,0)

    def test_action_cannot_consult_any_other_live_private_hand(self):
        policy=H364FivePairFlip()
        for seat in range(5):
            own=(1,2,3,9,10,10)
            expected=policy(own,1,(),seat,Random(0))
            self.assertIn(expected,own)
            # No other players' cards are an argument. Random state should
            # not affect the agreed charter on identical public state.
            self.assertEqual(expected,policy(own,1,(),seat,Random(999)))

    def test_binomial_and_cohort_guardrails(self):
        self.assertEqual(h364_exact_p(0,0),1.)
        self.assertEqual(h364_exact_p(4,0),.125)
        self.assertEqual(h364_exact_p(2,2),1.)
        with self.assertRaises(ValueError):
            h364_cohort(19161000001,2,2)
        with self.assertRaises(ValueError):
            h364_cohort(STARTS_H364[0],301,0)

    def test_one_real_paired_smoke_per_block(self):
        for seed in STARTS_H364:
            result=h364_cohort(seed,2,audit=2)
            self.assertEqual(result["games"],2)
            self.assertTrue(result["all_physical_replayed"])
            self.assertGreaterEqual(result["stats"]["terminal_prefixes"],0)
            self.assertEqual(result["stats"]["H216_wins"]
                             +result["stats"].get("rescues",0)
                             -result["stats"].get("regressions",0),
                             result["stats"]["H364_wins"])


if __name__=="__main__":
    unittest.main()
