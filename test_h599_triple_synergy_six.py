"""H599 skeptical exact third-order posterior and original physical game tests."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from exact_public_team_six import exact_public_team_plan_six
from h196_bidirectional_six import H196BidirectionalSix
from h599_triple_synergy_six import H599TripleSix, triple_polish_exact, paired


class TripleSynergyTests(unittest.TestCase):
    def test_strict_irreducible_third_order_and(self):
        # One legal binary private type per seat. Every individual or paired
        # flip has zero payoff; ONLY changing all three types wins.
        opts = tuple((((1, 2), 0),) for _ in range(3))
        worlds = [((0, 0, 0), 7)]
        winner = lambda moves: int(moves == (2, 2, 2))
        tables = [[0], [0], [0]]
        self.assertEqual(winner((1, 1, 1)), 0)
        for mask in range(8):
            if mask.bit_count() <= 2:
                self.assertEqual(winner(tuple(2 if (mask >> s) & 1 else 1
                                              for s in range(3))), 0)
        changed, score, n = triple_polish_exact(
            opts, worlds, winner, tables, max_swaps=2)
        self.assertEqual(changed, [[1], [1], [1]])
        self.assertEqual((score, n), (7, 1))
        self.assertEqual(tables, [[0], [0], [0]])  # no mutation of reference

    def test_multiple_worlds_exact_gain_vs_independent_brute(self):
        opts = ((( (1, 2), 0), ((2, 3), 0)),
                (((1, 3), 0), ((3, 4), 0)),
                (((2, 4), 0), ((3, 4), 0)),
                (((1, 4), 0), ((1, 2), 0)))
        worlds = [((0,0,0,0), 3), ((1,0,1,0), 2),
                  ((0,1,0,1), 4), ((1,1,1,1), 1)]
        winner = lambda moves: int(
            len(set(moves)) >= 3 and sum(moves) % 3 != 0)
        baseline = [[0]*len(row) for row in opts]
        def brute(tables):
            return sum(weight * winner(tuple(
                opts[s][idx[s]][0][tables[s][idx[s]]]
                for s in range(4))) for idx, weight in worlds)
        original = brute(baseline)
        changed, score, count = triple_polish_exact(
            opts, worlds, winner, baseline, max_swaps=2)
        self.assertEqual(brute(changed), score)
        self.assertGreaterEqual(score, original)
        self.assertLessEqual(count, 2)
        self.assertTrue(all(x in (0, 1) for row in changed for x in row))

    def test_lower_order_effects_even_in_nontriple_worlds(self):
        # A triple candidate cooccurs in the first world. The second
        # weighted world has only TWO movable types, but changing the same
        # two public private-type instructions loses there. Omitting that
        # second world's single/pair effects yields a false triple rescue.
        opts = ((((1,2),0),), (((1,2),0),),
                (((1,2),0), ((3,3),0)))
        worlds = [((0,0,0),2), ((0,0,1),3)]
        winner = lambda moves: int(moves in ((2,2,2),(1,1,3)))
        before = [[0], [0], [0,0]]
        after, score, accepted = triple_polish_exact(
            opts, worlds, winner, before)
        self.assertEqual(score, 3)
        self.assertEqual(accepted, 0)
        self.assertEqual(after, before)

    def test_duplicate_cards_and_bad_shape(self):
        opts = ((((2, 2), 0),), (((1, 3), 0),),
                (((4, 5), 0),))
        self.assertEqual(triple_polish_exact(
            opts, [((0,0,0), 5)], lambda moves: int(sum(moves) == 10),
            [[0],[0],[0]])[2], 0)
        with self.assertRaises(ValueError):
            triple_polish_exact(opts, [], lambda x: 0, [[0], [0]])
        with self.assertRaises(ValueError):
            exact_public_team_plan_six((), triple_polish=True)

    def test_all_primary_original_one_card_rules(self):
        for players, sizes, cap in (
            (4, (8,8,7,7), 7),
            (5, (6,6,6,6,6), 6),
            (6, (5,5,5,5,5,5), 5)):
            for seed in (59901, 59902):
                original = deal(players, Random(seed))
                self.assertEqual(tuple(map(len, original)), sizes)
                self.assertEqual(Counter(v for h in original for v in h),
                                 Counter({i:3 for i in range(1,11)}))
                won, trace = play(original, lambda h,t,history,s,r: max(h),
                                  Random(seed+10000000),
                                  trace=True, cards_per_turn=1)
                self.assertTrue(len(trace) <= cap)
                if not won: self.assertEqual(len(trace), cap)
                self.assertEqual(independent_replay(original, trace)>10, won)
                for i, (_, row, _after) in enumerate(trace):
                    self.assertEqual(tuple(s for s, v in row),
                                     tuple(range(players)))
                    self.assertEqual(len(row), players)
                if players == 4 and not won:
                    self.assertEqual(sum(sizes)-4*len(trace), 2)

    def test_actual_six_own_type_is_public_supported(self):
        for seed in (20589960000, 20589960001):
            original = deal(6, Random(seed))
            b, old = play(original, H196BidirectionalSix(),
                          Random(seed+10000000), trace=True)
            a, new = play(original, H599TripleSix(),
                          Random(seed+10000000), trace=True)
            self.assertEqual(old[:3], new[:3])
            self.assertEqual(independent_replay(original, old)>10, b)
            self.assertEqual(independent_replay(original, new)>10, a)
            if len(old) > 3:
                public = old[:3]
                t0,m0,s0 = exact_public_team_plan_six(
                    public,10000,2,"best","h116","initial","portfolio")
                t1,m1,s1 = exact_public_team_plan_six(
                    public,10000,2,"best","h116","initial",
                    "portfolio",True,True)
                self.assertEqual(m0,m1)
                self.assertGreaterEqual(s1[2],s0[2])
                if t1:
                    residual=[list(h) for h in original]
                    for _t,moves,_after in public:
                        for seat,v in moves: residual[seat].remove(v)
                    for seat in range(6):
                        self.assertIn(tuple(sorted(residual[seat])),t1[seat])

    def test_exact_binomial_pairing(self):
        self.assertEqual(paired([1,0,1], [0,0,1])["rescues"], 1)
        self.assertEqual(paired([1,0,1], [0,0,1])["regressions"], 0)


if __name__ == "__main__":
    unittest.main()
