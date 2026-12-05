"""H122: counterexample to old posterior and exact physical-weight tests."""
import unittest
from collections import Counter, defaultdict
from itertools import permutations
from math import factorial
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal,play
from h122_physical_posterior_six import CorrectedTeamSix,cohort
from standard_champions import champion_standard


class H122PhysicalPriorTests(unittest.TestCase):
    def test_exhaustive_labeled_toy_disproves_residual_uniform_weights(self):
        # Original labeled toy deck: two copies of 1, 2, 3; three seats,
        # two initially dealt cards each. Each seat publicly plays MIN.
        # Conditional on public plays (1,1,2), the THREE residual worlds
        # have true physical weights 64:64:32, NOT 2:2:2 as the old
        # "remaining cards uniformly dealt" weighting would imply.
        values=(1,1,2,2,3,3)
        worlds=Counter()
        for perm in permutations(range(6)):
            hands=[tuple(sorted((values[perm[2*p]],values[perm[2*p+1]])))
                   for p in range(3)]
            moves=tuple(h[0] for h in hands)
            if moves==(1,1,2):
                worlds[tuple(h[1] for h in hands)]+=1
        self.assertEqual(dict(worlds),{
            (2,3,3):64,(3,2,3):64,(3,3,2):32})
        # Original hand assignment multiplier is product_rank
        # k! / product_seat factorial(original multiplicity).
        for residual,expected in worlds.items():
            original=[(played,other) for played,other
                      in zip((1,1,2),residual)]
            numerator=factorial(2)**3
            denominator=1
            for hand in original:
                counts=Counter(hand)
                denominator*=factorial(counts[1])
                denominator*=factorial(counts[2])
                denominator*=factorial(counts[3])
            self.assertEqual(numerator//denominator*8,expected)

    def test_triple_copy_original_deal_and_unequal_conditional_weights(self):
        # A second independent counterexample with the game's actual THREE
        # copies per rank, not the two-copy miniature above. Each of three
        # seats starts with three cards and publicly reveals its minimum.
        # Under public moves (1,1,2), two residual worlds have identical
        # legacy hypergeometric weight 6 but true physical probabilities 2:1.
        values = (1,1,1,2,2,2,3,3,3)
        world_counts = Counter()
        for perm in permutations(range(9)):
            hands = [tuple(sorted(values[perm[3*s+j]] for j in range(3)))
                     for s in range(3)]
            if tuple(h[0] for h in hands) != (1,1,2):
                continue
            world_counts[tuple(h[1:] for h in hands)] += 1
        a = ((1,2),(2,3),(3,3))
        b = ((1,2),(3,3),(2,3))
        self.assertEqual(world_counts[a], 11664)
        self.assertEqual(world_counts[b], 5832)
        self.assertEqual(world_counts[a], 2*world_counts[b])
        def initial_multiplier(residual):
            original = [(played,)+tuple(hand) for played,hand
                        in zip((1,1,2), residual)]
            d = 1
            for hand in original:
                counts = Counter(hand)
                d *= factorial(counts[1])*factorial(counts[2])*factorial(counts[3])
            return factorial(3)**3//d
        self.assertEqual(initial_multiplier(a), 54)
        self.assertEqual(initial_multiplier(b), 27)
        self.assertEqual(world_counts[a], initial_multiplier(a)*factorial(3)**3)
        self.assertEqual(world_counts[b], initial_multiplier(b)*factorial(3)**3)

    def test_corrected_support_and_monotone_exact_mass(self):
        for seed in (945600022,946600006,973600024):
            physical=deal(6,Random(seed))
            old,trace=play(physical,champion_standard(6),
                           Random(seed+10_000_000),cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(physical,trace)>10,old)
            if len(trace)<4:continue
            prefix=tuple(trace[:3])
            tables,mass,detail=exact_public_team_plan_six(
                prefix,10000,2,"forward","h116","initial")
            if not tables:continue
            self.assertGreater(mass,0)
            self.assertGreaterEqual(detail[2],detail[1])
            rem=[list(h) for h in physical]
            for before,moves,after in prefix:
                for seat,v in moves:rem[seat].remove(v)
            for seat,pair in enumerate(rem):
                pair=tuple(sorted(pair))
                self.assertTrue(prior_play_compatible(
                    champion_standard(6),pair,prefix,seat))
                self.assertIn(pair,tables[seat])
                self.assertIn(tables[seat][pair],pair)

    def test_old_results_are_preserved_and_modes_separate(self):
        # Both default paths remain identical; H118/H120 are historical
        # observations, not silently retroactively rewritten.
        physical=deal(6,Random(945600022))
        _win,history=play(physical,champion_standard(6),
                          Random(945600022+10_000_000),
                          trace=True,cards_per_turn=1)
        prefix=history[:3]
        a=exact_public_team_plan_six(prefix,10000,2,"forward","old")
        b=exact_public_team_plan_six(prefix,10000,2,"forward","old","legacy")
        self.assertEqual(a,b)
        with self.assertRaises(ValueError):
            exact_public_team_plan_six(prefix,10000,2,"forward","old","false")

    def test_new_playable_policy_against_original_source(self):
        for seed in range(988600000,988600008):
            hands=deal(6,Random(seed))
            for policy in (champion_standard(6),CorrectedTeamSix(2000),
                           CorrectedTeamSix(2000,True)):
                won,trace=play(hands,policy,Random(seed+10_000_000),
                                trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,trace)>10,won)

    def test_runner_smoke_non_development_deals(self):
        data=cohort(989600200,2,audit=2)
        self.assertEqual(len(data),6)
        self.assertEqual([len(v) for v in data.values()],[2]*6)


if __name__=="__main__":
    unittest.main()
