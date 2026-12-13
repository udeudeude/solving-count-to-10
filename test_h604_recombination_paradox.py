"""H604 independent synthetic product-support and original physical skeptical tests."""
import unittest
from fractions import Fraction
from itertools import product
from collections import Counter
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h604_recombination_paradox import ballot_geometry, original_case, CAPS


def brute_independent_probability(options, good):
    """Independent construction: enumerate every tuple of W successful teachers."""
    winners=list(map(tuple,good))
    W=len(winners)
    count=0
    for teachers in product(winners,repeat=len(options)):
        recombinant=tuple(teachers[i][i] for i in range(len(options)))
        count += recombinant in winners
    return Fraction(count, W**len(options))


class H604Tests(unittest.TestCase):
    def test_strict_modal_team_fails_despite_every_teacher_success(self):
        options=((0,1),)*3
        winners=((1,0,0),(0,1,0),(0,0,1))
        g=ballot_geometry(options,winners)
        self.assertEqual(g['modes'],[[0],[0],[0]])
        self.assertEqual((g['modal_rows'],g['modal_wins'],g['modal_losses']),(1,0,1))
        self.assertTrue(g['all_modal_combinations_fail'])
        self.assertTrue(g['unique_mode'])
        self.assertEqual(Fraction(g['recombined_win_numerator'],
                                  g['recombined_win_denominator']),Fraction(4,9))
        self.assertEqual(brute_independent_probability(options,winners),Fraction(4,9))

    def test_xor_two_isolated_good_rows(self):
        opts=((0,1),(0,1))
        winners=((0,0),(1,1))
        x=ballot_geometry(opts,winners)
        self.assertFalse(x['globally_rectangular'])
        self.assertEqual((x['modal_rows'],x['modal_wins'],x['modal_losses']),(4,2,2))
        self.assertEqual(brute_independent_probability(opts,winners),Fraction(1,2))

    def test_complete_cartesian_face_stays_successful(self):
        opts=((1,2),(3,4),(7,8))
        winners=tuple(product((1,2),(3,),(7,8)))
        g=ballot_geometry(opts,winners)
        self.assertTrue(g['globally_rectangular'])
        self.assertEqual(g['recombined_win_probability'],1)
        self.assertEqual(g['modal_losses'],0)
        self.assertEqual(brute_independent_probability(opts,winners),1)

    def test_general_small_oracle_agreement(self):
        opts=((0,1),(0,1),(0,1))
        all_rows=list(product(*opts))
        for mask in range(1,1<<len(all_rows)):
            good=[row for i,row in enumerate(all_rows) if mask>>i & 1]
            g=ballot_geometry(opts,good)
            self.assertEqual(Fraction(g['recombined_win_numerator'],
                                      g['recombined_win_denominator']),
                             brute_independent_probability(opts,good))
            self.assertEqual(g['globally_rectangular'],
                             g['recombined_win_probability']==1)

    def test_canonical_one_card_all_primary_counts(self):
        for players,cap in CAPS.items():
            hands=deal(players,Random(60400+players))
            sizes=(8,8,7,7) if players==4 else (30//players,)*players
            self.assertEqual(tuple(map(len,hands)),sizes)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({rank:3 for rank in range(1,11)}))
            _win,history=play(hands,champion_standard(players),
                              Random(1060400+players),trace=True,cards_per_turn=1)
            self.assertLessEqual(len(history),cap)
            self.assertTrue(all(tuple(seat for seat,_v in moves)==tuple(range(players))
                                for _t,moves,_after in history))

    def test_three_genuine_original_positions(self):
        import json
        with open('H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json') as f:
            archive=json.load(f)
        for players,key,seed in [(4,'four',20589340035),
                                 (5,'five',20589350024),
                                 (6,'six',20589360008)]:
            case=next(c for c in archive['results'][key]['cases']
                      if c['seed']==seed)
            record=original_case(players,case)
            self.assertEqual(record['winners'],case['winning_joint_rows'])
            self.assertEqual(record['available_rows'],case['legal_joint_rows'])
            self.assertEqual(record['minimum_repair_distance'],case['min_distance'])
        # Two real independently verified winning plans cannot be independently
        # recombined safely at original FIVE seed 20589350024.
        five_case=next(c for c in archive['results']['five']['cases'] if c['seed']==20589350024)
        five_record=original_case(5,five_case)
        self.assertLess(five_record['recombined_win_probability'],1)


if __name__=='__main__':
    unittest.main()
