"""H286 skeptics: exhaustive noncommunicating mark codebooks, actual 30-card worlds,
original one-card engine and independent rank-1/2 first-round counting."""
import unittest
from collections import Counter
from itertools import combinations,product
from game import play
from final_round_reservation import independent_replay
from h286_rainbow_no_talk import original_world,exhaustive,replay_first_round,SIZES


class H286IndependentSkeptics(unittest.TestCase):
    def test_all_indistinguishable_legal_original_worlds(self):
        for n in (4,5,6):
            worlds={S:original_world(n,S) for S in combinations(range(n),3)}
            self.assertEqual(len(worlds),{4:4,5:10,6:20}[n])
            for S,deal in worlds.items():
                self.assertEqual(tuple(map(len,deal)),SIZES[n])
                self.assertEqual(Counter(x for h in deal for x in h),
                                 Counter({r:3 for r in range(1,11)}))
                for seat in range(n):
                    if seat in S:
                        for T,other in worlds.items():
                            if seat in T:
                                self.assertEqual(deal[seat],other[seat],
                                  "a holder would distinguish two supposedly hidden worlds")
                    else:
                        self.assertNotIn(1,deal[seat])
                        self.assertNotIn(2,deal[seat])
                    self.assertEqual(deal[seat].count(1),int(seat in S))
                    self.assertEqual(deal[seat].count(2),int(seat in S))

    def test_exhaustive_all_seat_markings_and_exact_maximum(self):
        for n,max_success in ((4,2),(5,4),(6,8)):
            subsets=list(combinations(range(n),3))
            independent=Counter()
            for marks in product((0,1,2), repeat=n):
                count=0
                for S in subsets:
                    # Independent score computation: exactly 1 one-player,
                    # exactly 1 two-player and 1 nonplayer in the holder triple.
                    types=Counter(marks[s] for s in S)
                    count+=int(types==Counter({0:1,1:1,2:1}))
                independent[count]+=1
            output=exhaustive(n)
            self.assertEqual(output["policies"],3**n)
            self.assertEqual(output["score_histogram"],dict(sorted(independent.items())))
            self.assertEqual(max(independent),max_success)
            self.assertEqual(output["best_worlds"],max_success)
            self.assertEqual(sum(independent.values()),3**n)

    def test_original_engine_exact_same_rank_two_prefix(self):
        tests=0
        for n in (4,5,6):
            for S in combinations(range(n),3):
                # Exhaust complete codebook for this family, not sampled deals.
                for marks in product((0,1,2), repeat=n):
                    physical=original_world(n,S)
                    success,first=replay_first_round(n,marks,S)
                    true=int(Counter(marks[s] for s in S)
                             == Counter({0:1,1:1,2:1}))
                    self.assertEqual(success,true)
                    self.assertEqual(first[2]>=3,bool(true))
                    self.assertEqual(first[0],1)
                    self.assertEqual(len(first[1]),n)
                    tests+=1
        print("H286_ORIGINAL_ENGINE_COHERENT_CASES",tests)
        self.assertEqual(tests,4*3**4+10*3**5+20*3**6)


if __name__=="__main__":
    unittest.main()
