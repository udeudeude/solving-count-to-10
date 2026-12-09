"""H331 independent actual original-engine, posterior and charter checks."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from h331_second_round_phase_six import (
    H331Opening, H331CoherentSix, cohort, STARTS,
    h331_plan, exact_paired_p)
from h326_middle_round_pair_cert import H326Opening
from h317_six_rank_firewall import H317Opening
from h323_middle_round_codesign import H323Opening
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay


class H331SkepticalTests(unittest.TestCase):
    def test_first_round_and_legal_original_deal_six(self):
        for seed in range(3920060000, 3920060050):
            physical = deal(6, Random(seed))
            self.assertEqual(tuple(map(len, physical)), (5,)*6)
            self.assertEqual(
                Counter(v for hand in physical for v in hand),
                Counter({v:3 for v in range(1,11)}))
            won, trace = play(physical, H331Opening(),
                              Random(seed+10000000),
                              cards_per_turn=1, trace=True)
            self.assertEqual(won, independent_replay(physical,trace)>10)
            old = play(physical, H317Opening("duplicate_cyclic"),
                       Random(seed+10000000),
                       cards_per_turn=1, trace=True)[1]
            self.assertEqual(trace[0],old[0])
            self.assertGreaterEqual(len(trace),2)

    def test_second_round_charter_is_live_and_collision_free(self):
        changed, zero, two = 0, 0, 0
        for seed in range(3920060100, 3920060650):
            physical = deal(6, Random(seed))
            new = play(physical, H331Opening(), Random(seed+10000000),
                       trace=True, cards_per_turn=1)[1]
            old = play(physical, H323Opening("certificate"),
                       Random(seed+10000000), trace=True,
                       cards_per_turn=1)[1]
            self.assertEqual(new[0],old[0])
            target=new[0][2]
            if target>10:
                continue
            spent=Counter(v for _seat,v in new[0][1])
            exposure=spent[target]
            self.assertIn(exposure,(0,2,3))
            if exposure not in (0,2):
                continue
            zero+=int(exposure==0)
            two+=int(exposure==2)
            actual=sum(v==target for _seat,v in new[1][1])
            self.assertLessEqual(actual,1)
            if exposure==2:
                self.assertEqual(actual,1)
            changed+=int(new[1]!=old[1])
        self.assertGreater(zero,0)
        self.assertGreater(two,0)
        self.assertGreater(changed,0)

    def test_reconstructed_true_private_pairs_and_trace(self):
        checked = 0
        for seed in range(3920060000,3920060025):
            physical=deal(6,Random(seed))
            won, trace=play(physical,H331CoherentSix(),
                            Random(seed+10000000),trace=True,
                            cards_per_turn=1)
            self.assertEqual(won,independent_replay(physical,trace)>10)
            if len(trace)<=3:
                continue
            public=tuple(trace[:3])
            tables,mass,stats=h331_plan(public)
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
                    H331Opening(),own,public,seat))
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
