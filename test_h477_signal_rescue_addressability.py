"""Skeptical H477 no-leak and exact unilateral-rescue / signal eligibility tests."""
import unittest
from random import Random

from game import play
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import dealer, replay, finish
from h477_signal_rescue_addressability import (
    STARTS, PHASE, rem, observational_sieve, record_for)


class H477AddressabilityTests(unittest.TestCase):
    def test_phases_allow_causal_response(self):
        self.assertEqual(PHASE,{4:6,5:4,6:3})
        for n in (4,5,6):
            assert PHASE[n]-2 in (4,2,1)
            self.assertEqual(tuple(len(h)-(PHASE[n]) for h in
                             dealer(n,98465+n)),
                             (2,2,1,1) if n==4 else (2,)*n)

    def test_one_flip_reconstructor_compared_with_literal_counterfactual(self):
        for n in (4,5,6):
            for k in range(9):
                seed=20977000000+n*1000+k
                original=dealer(n,seed)
                won,trace=play(original,champion_standard(n),Random(seed+10000000),
                               cards_per_turn=1,trace=True)
                self.assertEqual(replay(original,trace,n),won)
                fact=observational_sieve(n,original,trace,won)
                if not fact["one_flip"]:
                    continue
                self.assertFalse(won)
                t=trace[PHASE[n]][0]
                own=rem(original,trace[:PHASE[n]])
                actual=tuple(v for _s,v in trace[PHASE[n]][1])
                independent_recipients=set()
                for s,h in enumerate(own):
                    for v in sorted(set(h)):
                        if v==actual[s]:continue
                        altered=list(actual)
                        altered[s]=v
                        if finish(n,t,own,altered):
                            independent_recipients.add(s)
                self.assertEqual(set(fact["recipients"]),independent_recipients)
                self.assertTrue(all(any(s!=r for r in fact["recipients"])
                                    for s in fact["other_sender_seats"]))
                self.assertTrue(set(fact["signature_sender_seats"])<=
                                set(fact["other_sender_seats"]))

    def test_small_original_development_observation_is_physical(self):
        for n in (4,5,6):
            row=record_for(n,STARTS[n][0],2)
            self.assertTrue(row["original_physical_replay"])
            self.assertEqual(row["games"],2)
            self.assertEqual(len(bytes.fromhex(row["one_flip_loss_flags_hex"])),2)
            self.assertLessEqual(row["counts"].get("eligible_other_sender",0),
                                 row["counts"].get("one_seat_rescuable_losses",0))
            self.assertLessEqual(
                row["counts"].get("incumbent_two_obsolete_signature",0),
                row["counts"].get("eligible_other_sender",0))


if __name__=="__main__":
    unittest.main()
