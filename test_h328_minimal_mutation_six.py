"""H328 independent actual original-engine, posterior and charter checks."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from h328_minimal_mutation_six import (
    H328Opening, H328CoherentSix, cohort, STARTS,
    h328_plan, exact_paired_p)
from h326_middle_round_pair_cert import H326Opening, check_certificate_trace
from h317_six_rank_firewall import H317Opening
from h323_middle_round_codesign import H323Opening
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay


class H328SkepticalTests(unittest.TestCase):
    def test_first_round_and_legal_original_deal_six(self):
        for seed in range(3820060000, 3820060050):
            physical = deal(6, Random(seed))
            self.assertEqual(tuple(map(len, physical)), (5,)*6)
            self.assertEqual(
                Counter(v for hand in physical for v in hand),
                Counter({v:3 for v in range(1,11)}))
            won, trace = play(physical, H328Opening(),
                              Random(seed+10000000),
                              cards_per_turn=1, trace=True)
            self.assertEqual(won, independent_replay(physical,trace)>10)
            old = play(physical, H317Opening("duplicate_cyclic"),
                       Random(seed+10000000),
                       cards_per_turn=1, trace=True)[1]
            self.assertEqual(trace[0],old[0])
            check_certificate_trace(trace)

    def test_minimal_mutation_implication_for_every_reachable_one_seat_prefix(self):
        observations = 0
        for seed in range(3820060100,3820060450):
            physical = deal(6,Random(seed))
            _, trace = play(physical, H328Opening(),
                            Random(seed+10000000),
                            cards_per_turn=1, trace=True)
            # Recompute own hand from actual public transcript; inspect only
            # local seat intended action and public original plays.
            left=[list(h) for h in physical]
            if len(trace) < 2:
                continue
            for seat, value in trace[0][1]:
                left[seat].remove(value)
            for round_index in range(1, min(3, len(trace))):
                before,moves,after=trace[round_index]
                prior=tuple(trace[:round_index])
                spent=Counter(v for _b, choices, _a in prior
                              for _seat,v in choices)
                for seat,hand in enumerate(left):
                    if spent[before]!=1 or hand.count(before)!=1:
                        continue
                    if seat == (before-1+round_index)%6:
                        continue
                    intended=H323Opening("certificate")(
                        tuple(hand),before,prior,seat,Random(0))
                    if intended!=before:
                        observations+=1
                        actual=H328Opening()(
                            tuple(hand),before,prior,seat,Random(0))
                        self.assertEqual(actual,intended)
                for seat,value in moves:
                    left[seat].remove(value)
        self.assertGreater(observations,0)

    def test_reconstructed_true_private_pairs_and_trace(self):
        checked = 0
        for seed in range(3820060000,3820060025):
            physical=deal(6,Random(seed))
            won, trace=play(physical,H328CoherentSix(),
                            Random(seed+10000000),trace=True,
                            cards_per_turn=1)
            self.assertEqual(won,independent_replay(physical,trace)>10)
            if len(trace)<=3:
                continue
            public=tuple(trace[:3])
            tables,mass,stats=h328_plan(public)
            if not tables:
                continue
            checked+=1
            self.assertTrue(0<=stats[1]<=stats[2]<=mass)
            left=[list(h) for h in physical]
            for _before, moves, _after in public:
                for seat,v in moves:left[seat].remove(v)
            for seat,hand in enumerate(left):
                own=tuple(sorted(hand))
                self.assertTrue(prior_play_compatible(
                    H328Opening(),own,public,seat))
                self.assertIn(own,tables[seat])
                self.assertIn(tables[seat][own],own)
        self.assertGreater(checked,0)

    def test_small_source_replay_and_frozen_seed_rejection(self):
        r=cohort(STARTS[0],4,audit=4)
        self.assertTrue(r["independent_original_physical_replay"])
        self.assertFalse(r["untouched_championship_holdouts_used"])
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+3,4)

    def test_paired_exact_sanity(self):
        self.assertEqual(exact_paired_p(0,0),1.0)
        self.assertEqual(exact_paired_p(5,0),0.0625)
        self.assertEqual(exact_paired_p(12,12),1.0)


if __name__ == "__main__":
    unittest.main()
