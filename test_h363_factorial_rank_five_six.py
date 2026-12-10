"""Independent original 30-card skeptical audit of the H363 2x2 factorial."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, prod
from random import Random
import unittest

from game import deal, play
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from h358_real_six_rank_four import H358Opening
from h360_five_rank_full_cover_six import H360Opening
from h362_rank_five_noninterference import cycle_only_bridge
from h363_factorial_rank_five_six import (
    MODES, STARTS, H363Opening, H363CoherentSix,
    first_card, h363_plan, exact_p, estimate, cohort,
)


class H363FactorialSkeptic(unittest.TestCase):
    def test_exhaustive_private_hand_legality_and_exact_endpoint_identity(self):
        physical_mass = [0]*6
        changes = Counter()
        for hand in combinations_with_replacement(range(1, 11), 5):
            counts = Counter(hand)
            if max(counts.values()) > 3:
                continue
            mass = prod(comb(3, counts[v]) for v in range(1, 11))
            for seat in range(6):
                x = {mode: first_card(hand, seat, mode) for mode in MODES}
                self.assertTrue(all(choice in hand for choice in x.values()))
                self.assertEqual(x["00"], H358Opening("idle_cycle5")(
                    hand, 1, (), seat, Random(0)))
                self.assertEqual(x["01"], cycle_only_bridge(hand, seat))
                self.assertEqual(x["11"], H360Opening("chain")(
                    hand, 1, (), seat, Random(0)))
                low = [choice if choice <= 4 else 0 for choice in x.values()]
                self.assertEqual(len(set(low)), 1)
                for mode in ("10","11"):
                    if x[mode] == 5:
                        self.assertTrue(counts[5] >= 2 or seat == 5)
                if x["00"] != x["10"]:
                    changes["guard_at_old_cycle"] += mass
                if x["01"] != x["11"]:
                    changes["guard_at_new_cycle"] += mass
                if x["00"] != x["01"]:
                    changes["cycle_without_guard"] += mass
                if x["10"] != x["11"]:
                    changes["cycle_with_guard"] += mass
                physical_mass[seat] += mass
        self.assertEqual(physical_mass, [comb(30,5)]*6)
        self.assertGreater(changes["guard_at_old_cycle"], 0)
        self.assertGreater(changes["guard_at_new_cycle"], 0)
        self.assertGreater(changes["cycle_without_guard"], 0)
        self.assertGreater(changes["cycle_with_guard"], 0)

    def test_legal_deals_no_hidden_information_and_guard_prevents_triple(self):
        for seed in range(100):
            physical = deal(6, Random(18800000+seed))
            first = []
            for mode in MODES:
                policy = H363Opening(mode)
                won, trace = play(physical, policy, Random(seed+1000),
                                  cards_per_turn=1, trace=True)
                self.assertEqual(independent_replay(physical, trace)>10,won)
                if not won:
                    self.assertEqual(len(trace),5)
                row=trace[0][1]
                for seat, rank in row:
                    self.assertEqual(rank, first_card(physical[seat],seat,mode))
                first.append(tuple(rank if rank<=4 else 0 for _,rank in row))
                if mode[0]=="1":
                    self.assertLessEqual(sum(v==5 for _,v in row),2)
            self.assertEqual(len(set(first)),1)

    def test_true_original_public_pair_posterior_support(self):
        # Small samples, all four arms; no unconditioned residual card trick.
        for mode in MODES:
            found=0
            for seed in (18810000,18810001,18810002,18810003,18810004):
                physical=deal(6,Random(seed))
                won,trace=play(physical,H363Opening(mode),trace=True)
                if len(trace)<=3:
                    continue
                public=tuple(trace[:3])
                real=[list(h) for h in physical]
                for _before,moves,_after in public:
                    for seat,v in moves:
                        real[seat].remove(v)
                for seat,hand in enumerate(real):
                    self.assertTrue(prior_play_compatible(
                        H363Opening(mode),tuple(sorted(hand)),public,seat))
                table,mass,info=h363_plan(public,mode)
                self.assertTrue(0<=info[1]<=info[2]<=mass)
                if table:
                    for seat,hand in enumerate(real):
                        own=tuple(sorted(hand))
                        self.assertIn(own,table[seat])
                        self.assertIn(table[seat][own],own)
                found+=1
                if found>=2:
                    break
            self.assertGreater(found,0)

    def test_registered_small_physical_source_cohorts(self):
        # Fresh development seeds; tiny smoke check, not a strategy claim.
        for start in STARTS:
            report=cohort(start,2,audit=2)
            self.assertEqual(report["games"],2)
            self.assertTrue(report["all_physical_replayed"])
            self.assertEqual(set(report["factorial"]),
                             {"guard_main","cycle_main","interaction"})
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+1,2)

    def test_paired_probability_and_effect_variance(self):
        self.assertEqual(exact_p(0,0),1.0)
        self.assertEqual(exact_p(4,0),0.125)
        self.assertEqual(exact_p(2,2),1.0)
        self.assertEqual(estimate(3,5,4)["mean"],0.75)
        self.assertGreater(estimate(3,5,4)["standard_error"],0)


if __name__=="__main__":
    unittest.main()
