"""H170 skeptical tests, including independent original-engine replay."""
import unittest
from random import Random

from game import deal
from h134_prefix_ceiling_standard import CUT
from h150_fanout_prefix_ceiling import opening_only
from h170_opening_repair_radius import (
    available_at_round, first_round_pair_repair, modified_prefix,
    opening_is_possible, single_repair, source_replay)
from standard_champions import champion_standard


class H170Tests(unittest.TestCase):
    def test_exact_original_openings_and_unequal_hands(self):
        for p in (4, 5, 6):
            policy = champion_standard(p)
            for seed in range(4):
                hands = deal(p, Random(970000000 + p*1000 + seed))
                self.assertEqual(
                    tuple(map(len, hands)),
                    (8,8,7,7) if p == 4 else (30//p,)*p)
                baseline = modified_prefix(hands, p, policy)
                self.assertEqual(baseline, opening_only(hands,p,policy))
                self.assertLessEqual(len(baseline[1]), CUT[p])
                source_replay(hands,p,policy,(),baseline)

    def test_all_surgeries_are_card_physical_and_replayable(self):
        for p in (4, 5, 6):
            policy = champion_standard(p)
            hands = deal(p, Random(970100000 + p))
            baseline = modified_prefix(hands,p,policy)
            if baseline[1]:
                r, menus = next(available_at_round(hands,baseline[1]))
                s = 0
                before = dict(baseline[1][0][1])[s]
                after = next(x for x in menus[s] if x != before)
                changed = modified_prefix(hands,p,policy,((r,s,after),))
                self.assertEqual(dict(changed[1][0][1])[s],after)
                source_replay(hands,p,policy,((r,s,after),),changed)
                with self.assertRaises(ValueError):
                    modified_prefix(hands,p,policy,((r,s,99),))
                with self.assertRaises(ValueError):
                    modified_prefix(hands,p,policy,
                                    ((r,s,after),(r,s,after)))

    def test_exhaustive_radius_witnesses_and_oracle_legality(self):
        for p in (4,5,6):
            policy = champion_standard(p)
            for i in range(8):
                hands = deal(p,Random(970200000+p*1000+i))
                baseline = modified_prefix(hands,p,policy)
                if opening_is_possible(baseline):
                    continue
                single, trials, alt = single_repair(
                    hands,p,policy,baseline)
                self.assertGreaterEqual(trials,0)
                if single:
                    r,s,_old,new = single
                    self.assertTrue(opening_is_possible(alt))
                    source_replay(hands,p,policy,((r,s,new),),alt)
                else:
                    pair, evaluations, alt_pair = first_round_pair_repair(
                        hands,p,policy,baseline)
                    self.assertGreaterEqual(evaluations,0)
                    if pair:
                        a,_old_a,x,b,_old_b,y=pair
                        self.assertNotEqual(a,b)
                        self.assertTrue(opening_is_possible(alt_pair))
                        source_replay(hands,p,policy,
                                      ((0,a,x),(0,b,y)),alt_pair)
    def test_rejects_bad_shape(self):
        with self.assertRaises(ValueError):
            modified_prefix([[]]*3,3,lambda *_: 1)
        with self.assertRaises(ValueError):
            modified_prefix([[]]*4,4,lambda *_: 1,((0,0,1),(0,0,2)))


if __name__ == "__main__":
    unittest.main()
