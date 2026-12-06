"""H152 independent source engine and private-information skeptics."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only
from h152_obsolete_only_fanout import ObsoleteOnlyFanout, arms, MODES


class H152Skeptic(unittest.TestCase):
    def test_monopoly_certificate_and_obsolete_tax(self):
        for n in (4,5,6):
            for mode in MODES:
                policy = ObsoleteOnlyFanout(n,mode)
                # Four cards held: target rank privately monopolized. The
                # normal rule must play it whenever it already would.
                hand = (1,1,1,4,5)
                assert policy(hand,1,(),n-1,Random(1)) == 1
                # No obsolete card means no intervention, even if a different
                # still-needed rank is present.
                current = (3,5,6)
                old = policy(current,3,(),n-1,Random(1))
                self.assertIn(old,current)
                self.assertNotEqual(old,1)

    def test_full_original_engine_replay_and_unequal_hands(self):
        for n in (4,5,6):
            for seed in range(12):
                hands = deal(n, Random(928000000 + n*10000 + seed))
                self.assertEqual(tuple(map(len,hands)),
                                 (8,8,7,7) if n==4 else (30//n,)*n)
                for name,policy in arms(n).items():
                    target,history,residual = opening_only(hands,n,policy)
                    feasible = omniscient_two_rounds(target,residual)
                    won,trace = play(hands,policy,Random(7),
                                     trace=True,cards_per_turn=1)
                    self.assertEqual(history,trace[:len(history)])
                    self.assertEqual(independent_replay(hands,trace)>10,won)
                    self.assertTrue(not won or feasible)
                    self.assertLessEqual(len(history),CUT[n])
                    for round_index, (_old,moves,_after) in enumerate(trace):
                        self.assertEqual(
                          tuple(p for p,_v in moves),
                          tuple(p for p,h in enumerate(hands)
                                if len(h)>round_index))
                    for r in range(len(history)):
                        old = history[:r]
                        before = history[r][0]
                        for p,h in enumerate(hands):
                            if len(h)<=r:
                                continue
                            # Recreate exact residual hand from PUBLIC prior
                            # attributable moves plus acting private initial hand.
                            left = list(h)
                            for _a, played,_b in old:
                                for seat,value in played:
                                    if seat==p:
                                        left.remove(value)
                            chosen = policy(tuple(left),before,old,p,Random(9))
                            self.assertIn(chosen,left)
                            self.assertEqual(chosen,policy(
                                tuple(reversed(left)),before,old,p,Random(99)))

    def test_invalid_variants_and_modes(self):
        for n,m in ((3,"obsolete_pair"),(7,"obsolete_pair"),
                    (5,"obsolete_foo")):
            with self.assertRaises(ValueError):
                ObsoleteOnlyFanout(n,m)
        with self.assertRaises(ValueError):
            arms(3)


if __name__ == "__main__":
    unittest.main()
