"""Independent H438 synergy identity and original six-player physical tests."""
import unittest
from itertools import product
from random import Random

from h438_pair_synergy_six import pair_polish_exact, H438PairSynergySix, paired
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from exact_public_team_six import exact_public_team_plan_six


class H438Tests(unittest.TestCase):
    def test_complementarity_defeats_single_coordinate_stationarity(self):
        # A finite payoff with an AND interaction: individual flips do nothing,
        # but a joint flip creates a team victory.
        options = [(((1,9),0),), (((2,10),0),)]
        worlds = [((0,0),1)]
        payoff = lambda a: int(a == (9,10))
        before = [[0],[0]]
        self.assertEqual(payoff((1,2)),0)
        self.assertEqual(payoff((9,2)),0)
        self.assertEqual(payoff((1,10)),0)
        improved, score, swaps = pair_polish_exact(options,worlds,payoff,before,2)
        self.assertEqual((score,swaps),(1,1))
        self.assertEqual(improved,[[1],[1]])
        self.assertEqual(before,[[0],[0]])

    def test_exact_global_scores_and_greedy_best_pair(self):
        # Independent direct score enumeration of ALL cross-seat two-bit
        # choices, under a nonfactorizing hypothetical-world distribution.
        for seats in (4,5,6):
            for k in range(7):
                rng=Random(412063 + seats*100 + k)
                options=[[((1+s, 8+s%3),0),
                          ((2+s, 9+s%2),0)] for s in range(seats)]
                worlds=[(ix,rng.randint(1,7))
                        for ix in product((0,1),repeat=seats)]
                scores={a:rng.randint(0,1)
                        for a in product(*(sorted({x for pair,_ in opts
                                                   for x in pair})
                                           for opts in options))}
                payoff=lambda a:scores[a]
                original=[[rng.randint(0,1) for _ in range(2)]
                          for _ in range(seats)]
                def score(tables):
                    return sum(w*payoff(tuple(options[s][ix[s]][0][tables[s][ix[s]]]
                                               for s in range(seats)))
                               for ix,w in worlds)
                initial=score(original)
                max_pair=initial
                for s in range(seats):
                    for t in range(s+1,seats):
                        for a in (0,1):
                            for b in (0,1):
                                altered=[r[:] for r in original]
                                altered[s][a]^=1
                                altered[t][b]^=1
                                max_pair=max(max_pair,score(altered))
                result,new,flips=pair_polish_exact(
                    options,worlds,payoff,original,max_swaps=1)
                self.assertEqual(new,score(result))
                self.assertEqual(new,max_pair)
                self.assertEqual(flips,int(new>initial))

    def test_real_original_game_posterior_dominance_and_legality(self):
        for seed in (20406569990,20406569991,20406569992):
            original=deal(6,Random(seed))
            old,old_hist=play(original,champion_standard(6),
                              Random(seed+10000000),trace=True,cards_per_turn=1)
            new,new_hist=play(original,H438PairSynergySix(),
                              Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual((independent_replay(original,old_hist)>10),old)
            self.assertEqual((independent_replay(original,new_hist)>10),new)
            self.assertEqual(old_hist[:3],new_hist[:3])
            self.assertTrue(len(new_hist)<=5)
            if len(old_hist)>3:
                public=tuple(old_hist[:3])
                old_table, old_mass, old_stats=exact_public_team_plan_six(
                    public,10000,2,"best","h116","initial","portfolio")
                new_table, new_mass, new_stats=exact_public_team_plan_six(
                    public,10000,2,"best","h116","initial","portfolio",True)
                self.assertEqual(old_mass,new_mass)
                self.assertGreaterEqual(new_stats[2],old_stats[2])
                self.assertEqual(bool(old_table),bool(new_table))

    def test_paired_arithmetic(self):
        self.assertEqual(paired([0,1,1,0],[1,1,0,0])["rescues"],1)
        self.assertEqual(paired([0,1,1,0],[1,1,0,0])["regressions"],1)
        self.assertEqual(paired([0,0],[0,0])["exact_p_two_sided"],1.0)


if __name__ == "__main__":
    unittest.main()
