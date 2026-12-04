"""Independent physical audits for global target singleton recovery."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from singleton_recovery_standard import SingletonRecovery, strategies, cohort


class SingletonSkepticalTests(unittest.TestCase):
    def test_three_copies_yield_unique_target_holder(self):
        # Artificial but physically possible partial public history.
        shown = ((1, ((0, 1),(1,1),(2,5),(3,6)), 1),)
        class Stub:
            def __call__(self, hand, target, history, player, rng):
                return max(hand)
        p = SingletonRecovery(Stub())
        self.assertEqual(p((1, 8), 1, shown, 2, Random(1)), 1)
        self.assertEqual(p((8, 9), 1, shown, 3, Random(1)), 9)
        self.assertEqual(p((1, 8), 1, shown, 2, Random(1)), 1)

    def test_no_preemptive_play_without_explicit_wild_arm(self):
        class Stub:
            def __call__(self, hand, target, history, player, rng):
                return min(hand)
        shown = ((1, ((0, 2),(1,2),(2,4),(3,5)), 1),)
        safe = SingletonRecovery(Stub())
        risky = SingletonRecovery(Stub(), prefetch=1)
        hand = (2,8)
        self.assertEqual(safe(hand,1,shown,0,Random(0)),2)
        self.assertEqual(risky(hand,1,shown,0,Random(0)),2)
        # With the last future 2 but not the present target, both agree:
        # the risky move matters only when the baseline prefers something else.
        hand = (2,4)
        class High:
            def __call__(self, hand, target, history, player, rng):
                return max(hand)
        self.assertEqual(SingletonRecovery(High())(
            hand,1,shown,0,Random(0)),4)
        self.assertEqual(SingletonRecovery(High(),prefetch=1)(
            hand,1,shown,0,Random(0)),2)

    def test_no_hidden_hands_are_arguments(self):
        for n in (4,5,6):
            p = strategies(n)["singleton"]
            self.assertEqual(set(p.__call__.__code__.co_varnames[:6]),
                             {"self","hand","target","history","player","rng"})

    def test_replay_one_card_and_unequal_sizes(self):
        for n in (4,5,6):
            policies = strategies(n)
            for seed in range(351400000,351400080):
                hands = deal(n,Random(seed))
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                self.assertLessEqual(max(map(len,hands))-min(map(len,hands)),1)
                for name,policy in policies.items():
                    won,history = play(hands,policy,trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,history)>10,won)
                    remain=[list(h) for h in hands]
                    for r,(target,moves,_after) in enumerate(history):
                        if r:
                            already=Counter(v for _,prev,_ in history[:r]
                                            for _,v in prev)
                            if already[target] == 2:
                                owners=[i for i,h in enumerate(remain)
                                        if target in h]
                                self.assertEqual(len(owners),1)
                                if name!="base" and r>=policy.earliest_round:
                                    self.assertEqual(dict(moves)[owners[0]],
                                                     target)
                        self.assertEqual([p for p,_ in moves],
                                         [p for p,h in enumerate(remain) if h])
                        for seat,value in moves:
                            remain[seat].remove(value)

    def test_advanced_openings_are_preserved(self):
        for n in (5,6):
            p=strategies(n,advanced=True)
            for seed in range(351800000,351800004):
                h=deal(n,Random(seed))
                traces={name:play(h,policy,trace=True,cards_per_turn=1)[1]
                        for name,policy in p.items()}
                length=4 if n==5 else 3
                for name in ("singleton","prefetch1","prefetch2"):
                    self.assertEqual(traces["base"][:length],
                                     traces[name][:length])

    def test_deterministic_smoke(self):
        a=cohort(4,351900000,12,audit=5)
        b=cohort(4,351900000,12,audit=5)
        self.assertEqual(a,b)


if __name__=="__main__":
    unittest.main()
