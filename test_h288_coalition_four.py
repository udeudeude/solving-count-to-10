"""Independent H288 FOUR skepticism: exact-original posterior, no hidden hand
information, full original one-card replay and protected H262 opening."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h262_public_ten_mutex import H262CoherentFour,h262_plan,TERMINAL
from h288_coalition_four import H288CoalitionFour,h288_plan,SEEDS,GAMES

class H288Skeptical(unittest.TestCase):
    def test_frozen_distinct_seeds_and_original_rule_sizes(self):
        self.assertEqual(GAMES,600)
        self.assertEqual(len(SEEDS),2)
        self.assertGreater(SEEDS[1]-SEEDS[0],GAMES)
        for n,sizes in ((4,(8,8,7,7)),(5,(6,6,6,6,6)),(6,(5,5,5,5,5,5))):
            for k in range(12):
                hands=deal(n,Random(2034887000+n*100+k))
                self.assertEqual(tuple(map(len,hands)),sizes)
                self.assertEqual([sum(v==r for h in hands for v in h)
                                  for r in range(1,11)],[3]*10)

    def test_public_own_hand_and_unchanged_six_round_opening(self):
        champion=H262CoherentFour()
        challenger=H288CoalitionFour()
        for k in range(28):
            seed=2034886000+k
            hands=deal(4,Random(seed))
            w0,t0=play(hands,champion,Random(seed+10000000),trace=True,cards_per_turn=1)
            w1,t1=play(hands,challenger,Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(t0[:TERMINAL],t1[:TERMINAL])
            self.assertEqual(independent_replay(hands,t0)>10,w0)
            self.assertEqual(independent_replay(hands,t1)>10,w1)
            for trace in (t0,t1):
                for ix,(_target,moves,_after) in enumerate(trace):
                    expected=tuple(s for s,h in enumerate(hands) if len(h)>ix)
                    self.assertEqual(tuple(s for s,_v in moves),expected)

    def test_original_posterior_exact_mass_and_score_weak_dominance(self):
        eligible=improved=joint=0
        for k in range(80):
            seed=2034885000+k
            hands=deal(4,Random(seed))
            _won,trace=play(hands,H262CoherentFour(),Random(seed+10000000),
                            trace=True,cards_per_turn=1)
            if len(trace)<=TERMINAL:
                continue
            public=tuple(trace[:TERMINAL])
            old,old_stats=h262_plan(public)
            new,new_stats=h288_plan(public)
            self.assertEqual(old_stats[0],new_stats[0])
            self.assertEqual(old_stats[1],new_stats[1])
            self.assertEqual(old_stats[2],new_stats[3])
            self.assertGreaterEqual(new_stats[2],old_stats[2])
            self.assertGreaterEqual(new_stats[4],0)
            rem=[list(h) for h in hands]
            for _target,moves,_after in public:
                for s,v in moves:rem[s].remove(v)
            for s in (0,1):
                own=tuple(sorted(rem[s]))
                self.assertIn(own,old[s])
                self.assertIn(own,new[s])
                self.assertIn(new[s][own],own)
            eligible+=1
            improved+=int(new_stats[2]>old_stats[2])
            joint+=new_stats[4]
        self.assertGreater(eligible,0)
        print("H288_POSTERIOR eligible",eligible,"strict",improved,"coalition waves",joint)

    def test_two_type_joint_changes_are_public_codebooks(self):
        # The H288 public optimizer must return the same terminal table on
        # every replay of a given public transcript; no actual private hands
        # are passed into h288_plan.
        for k in range(12):
            hands=deal(4,Random(2034884000+k))
            _won,trace=play(hands,H262CoherentFour(),Random(0),
                             trace=True,cards_per_turn=1)
            if len(trace)<=TERMINAL:continue
            prefix=tuple(trace[:TERMINAL])
            a,ia=h288_plan(prefix)
            h288_plan.cache_clear()
            b,ib=h288_plan(prefix)
            self.assertEqual(a,b)
            self.assertEqual(ia,ib)

if __name__=="__main__":
    unittest.main()
