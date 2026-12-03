"""Skeptical public-only and exact-omniscient nomination audits."""
import unittest
from random import Random
from game import deal, play
from seat_control_oracle import OPENING_ROUNDS, opening_policy, minimum_control
from sparse_rescue_oracle import minimum_edits
from public_role_oracle import (
    MODES, public_nominations, success_masks, oracle_possible, cohort,
)


class PublicRoleOracleTests(unittest.TestCase):
    def test_public_nominations_do_not_inspect_actual_hands(self):
        for players in (4,5,6):
            for seed in (504,505,506):
                hands=deal(players,Random(seed))
                _,history=play(hands,opening_policy(players),trace=True)
                prefix=history[:OPENING_ROUNDS[players]]
                for mode in MODES:
                    a=public_nominations(players,prefix,mode)
                    b=public_nominations(players,tuple(prefix),mode)
                    self.assertEqual(a,b)
                    self.assertEqual(len(a),len(set(a)))
                    if players==4:
                        self.assertEqual(a,(0,1))
                    else:
                        self.assertEqual(set(a),set(range(players)))
                self.assertEqual(public_nominations(
                    players,prefix,"fixed"),
                    ((0,1) if players==4 else tuple(
                        (prefix[-1][2]-1+i)%players for i in range(players))))

    def test_exact_mask_results_match_two_independent_oracles(self):
        for players in (4,5,6):
            base=opening_policy(players)
            for seed in range(93400000,93400010):
                hands=deal(players,Random(seed))
                _,history=play(hands,base,trace=True)
                r=OPENING_ROUNDS[players]
                if len(history)<=r:
                    continue
                masks=success_masks(hands,base,history,players)
                full=minimum_control(hands,base,history[:r],players)<=(
                    2 if players==4 else players)
                sparse=minimum_edits(hands,base,history[:r],players)<=(
                    2 if players==4 else players)
                self.assertEqual(bool(masks),full)
                self.assertEqual(bool(masks),sparse)
                fixed=public_nominations(players,history[:r],"fixed")
                k={4:2,5:4,6:3}[players]
                self.assertEqual(bool(oracle_possible(masks,fixed[:k])),
                                 minimum_control(hands,base,history[:r],
                                                 players)<=k)
                for mode in MODES:
                    picks=public_nominations(players,history[:r],mode)
                    self.assertLessEqual(oracle_possible(masks,picks[:k]),
                                         int(bool(masks)))

    def test_small_paired_cohorts(self):
        for players in (4,5,6):
            results=cohort(players,93500000+players*100,16,audit=3)
            self.assertTrue(all(len(results[name])==16 for name in
                                ("fixed","full",*MODES)))
            self.assertTrue(all(x<=y for x,y in zip(
                results["fixed"],results["full"])))


if __name__=="__main__":
    unittest.main()
