"""Rigorous tests for legal, public-only absence inference."""
import unittest
from random import Random
from game import deal, play
from public_inference import PublicInference, audit_absences

class NegativeInformationTests(unittest.TestCase):
    def test_revealed_priority_implies_not_held(self):
        strategy = PublicInference(6,"skip","transparent")
        # Round zero, player 0 is assigned 1. Playing 7 means they lacked 1.
        history = ((1, ((0,7),(1,2),(2,3),(3,4),(4,5),(5,6)), 1),)
        absent, counts = strategy.observed_absences(history)
        self.assertIn(1, absent[0])
        self.assertEqual(counts,[1]*6)
        self.assertEqual(strategy.owner(1,1,absent,counts),1)

    def test_certificate_exception_never_claims_unjustified_absence(self):
        strategy=PublicInference(6,"skip","owner_certificate",3)
        history = ((1, ((0,7),(1,2),(2,3),(3,4),(4,5),(5,6)), 1),)
        absent,_=strategy.observed_absences(history)
        self.assertEqual(absent[0],{1})
        self.assertEqual(absent[1],set())

    def test_auditor_uses_actual_private_hands_only_after_game(self):
        for n in (4,5,6):
            for policy in (PublicInference(n,"cycle","transparent"),
                           PublicInference(n,"skip","transparent"),
                           PublicInference(n,"capacity","transparent"),
                           PublicInference(n,"cycle","owner_certificate",3),
                           PublicInference(n,"skip","owner_certificate",3),
                           PublicInference(n,"capacity","owner_certificate",3)):
                for seed in range(22):
                    hands=deal(n,Random(900000+seed))
                    win,hist=play(hands,policy,trace=True)
                    audit_absences(hands,policy,hist)
                    self.assertEqual(win,hist[-1][2]>10)
                    self.assertEqual(len(hands),n)
                    for before,moves,after in hist:
                        self.assertEqual(len({p for p,_ in moves}),len(moves))
                        self.assertLessEqual(len(moves),n)

if __name__=="__main__": unittest.main()
